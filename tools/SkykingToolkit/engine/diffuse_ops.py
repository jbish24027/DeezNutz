from __future__ import annotations

import cv2
import numpy as np

from .master_config import get_bool, get_float, get_int


# Engine-wide diffuse helpers. They preserve alpha exactly and only modify RGB channels.
DEFAULT_AO_APPLY_STRENGTH = 1.0
DEFAULT_AO_STRIP_STRENGTH = 0.65
DEFAULT_AO_STRIP_BLUR_RADIUS = 11
DEFAULT_AO_STRIP_MIN_AO = 0.45
DEFAULT_AO_STRIP_MAX_BOOST = 1.55


def _resize_channel_like(channel, reference):
    h, w = reference.shape[:2]
    if channel.shape[:2] == (h, w):
        return channel
    return cv2.resize(channel, (w, h), interpolation=cv2.INTER_LINEAR)


def _as_bgr(img):
    if img is None:
        return None
    if img.ndim == 2:
        return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    return img[:, :, :3]


def _odd_kernel(radius: int) -> int:
    k = max(1, int(radius))
    return k if k % 2 == 1 else k + 1


def multiply_ao_onto_diffuse(diffuse, rmaos=None, ao=None, strength: float | None = None):
    """Create a Complex-style diffuse by multiplying AO onto PBR albedo.

    OpenCV stores color data as BGR(A). In the engine's RMAOS convention,
    AO is stored in array channel 0 so the written texture's blue channel is AO.
    The diffuse alpha channel, if present, is preserved unchanged.
    """
    if diffuse is None:
        return None
    if strength is None:
        strength = get_float("AO_APPLY", "Strength", DEFAULT_AO_APPLY_STRENGTH)

    out = diffuse.copy()
    if out.ndim == 2:
        out = cv2.cvtColor(out, cv2.COLOR_GRAY2BGR)

    ao_channel = ao
    if ao_channel is None and rmaos is not None:
        if rmaos.ndim == 2:
            ao_channel = rmaos
        elif rmaos.ndim == 3 and rmaos.shape[2] >= 1:
            ao_channel = rmaos[:, :, 0]

    if ao_channel is None:
        return out

    ao_channel = _resize_channel_like(ao_channel, out)
    ao_f = np.clip(ao_channel.astype(np.float32) / 255.0, 0.0, 1.0)

    # Strength blends the AO toward neutral white before multiplying.
    strength = float(np.clip(strength, 0.0, 1.0))
    ao_f = (1.0 - strength) + strength * ao_f

    rgb = out[:, :, :3].astype(np.float32)
    rgb *= ao_f[:, :, None]
    out[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return out


def _estimate_ao_from_normal(normal, blur_radius: int = DEFAULT_AO_STRIP_BLUR_RADIUS):
    """Estimate broad baked AO from a normal map.

    This is not meant to create final RMAOS AO. It is a conservative guide for
    diffuse de-shadowing. It uses local normal variation as a crevice/detail mask,
    then blurs the estimate so AO stripping removes broad shadowing without
    destroying high-frequency color detail.
    """
    n_bgr = _as_bgr(normal)
    if n_bgr is None:
        return None

    n = n_bgr.astype(np.float32) / 255.0
    n = n * 2.0 - 1.0

    # Local normal variation approximates crevice/occlusion presence.
    dx = np.gradient(n, axis=1)
    dy = np.gradient(n, axis=0)
    curvature = np.sqrt(np.sum(dx * dx + dy * dy, axis=2))
    if np.max(curvature) > 1e-6:
        curvature = curvature / (np.max(curvature) + 1e-6)

    # Convert variation to AO estimate: 1 is unoccluded, lower is occluded.
    ao = 1.0 - curvature

    k = _odd_kernel(blur_radius)
    if k > 1:
        ao = cv2.GaussianBlur(ao.astype(np.float32), (k, k), 0)

    ao = np.clip(ao, 0.0, 1.0)
    return (ao * 255.0).astype(np.uint8)


def _estimate_ao_from_diffuse(diffuse, blur_radius: int = DEFAULT_AO_STRIP_BLUR_RADIUS):
    """Fallback broad AO estimate from diffuse luminance.

    This is used only when no better geometric/source AO exists. It is blurred so
    dark material color is less likely to be mistaken for fine AO detail.
    """
    bgr = _as_bgr(diffuse)
    if bgr is None:
        return None
    lum = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    k = _odd_kernel(blur_radius)
    if k > 1:
        lum = cv2.GaussianBlur(lum, (k, k), 0)
    # Normalize gently; darker broad regions are treated as possible baked AO.
    pct_low = get_float("AO_STRIPPING", "DiffusePercentileLow", 5.0)
    pct_high = get_float("AO_STRIPPING", "DiffusePercentileHigh", 95.0)
    pct_low = float(np.clip(pct_low, 0.0, 100.0))
    pct_high = float(np.clip(pct_high, 0.0, 100.0))
    if pct_high <= pct_low:
        pct_low, pct_high = 5.0, 95.0
    lo, hi = np.percentile(lum, [pct_low, pct_high])
    if hi > lo:
        ao = (lum - lo) / (hi - lo)
    else:
        ao = lum
    ao = np.clip(ao, 0.0, 1.0)

    min_est = get_float("AO_STRIPPING", "DiffuseMinEstimate", 0.55)
    max_est = get_float("AO_STRIPPING", "DiffuseMaxEstimate", 1.0)
    if max_est < min_est:
        min_est, max_est = max_est, min_est
    ao = float(min_est) + (float(max_est) - float(min_est)) * ao
    return (np.clip(ao, 0.0, 1.0) * 255.0).astype(np.uint8)


def strip_baked_ao_from_diffuse(
    diffuse,
    normal=None,
    ao=None,
    strength: float | None = None,
    blur_radius: int | None = None,
    min_ao: float | None = None,
    max_boost: float | None = None,
):
    """Remove baked AO from a diffuse while preserving its authored color.

    The AO guide is now the same master generated-AO routine used when packing
    RMAOS.  That gives the engine one authoritative AO model and ensures the
    AO_STRIPPING settings have a direct, visible effect.

    The correction is the inverse of AO multiplication:
        albedo ~= diffuse / AO

    A single gain is applied equally to B, G, and R so hue/saturation are
    preserved. Meaningful source alpha is copied exactly. No global levels,
    normalization, gamma, brightness, contrast, or saturation operation occurs.
    """
    if diffuse is None:
        return None
    if not get_bool("AO_STRIPPING", "Enabled", True):
        return diffuse.copy()
    if strength is None:
        strength = get_float("AO_STRIPPING", "Strength", DEFAULT_AO_STRIP_STRENGTH)
    if blur_radius is None:
        blur_radius = get_int("AO_STRIPPING", "BlurRadius", DEFAULT_AO_STRIP_BLUR_RADIUS)
    if min_ao is None:
        min_ao = get_float("AO_STRIPPING", "MinAO", DEFAULT_AO_STRIP_MIN_AO)
    if max_boost is None:
        max_boost = get_float("AO_STRIPPING", "MaxBoost", DEFAULT_AO_STRIP_MAX_BOOST)

    source = diffuse.copy()
    if source.ndim == 2:
        source = cv2.cvtColor(source, cv2.COLOR_GRAY2BGR)

    source_alpha = None
    if source.ndim == 3 and source.shape[2] >= 4:
        source_alpha = source[:, :, 3].copy()
    source_bgr = source[:, :, :3].copy()

    ao_channel = ao
    if ao_channel is None:
        # Use the same AO generator that is already accepted for RMAOS output.
        # Local import avoids coupling the rest of diffuse_ops to packing code.
        from .map_packing import generate_ao_from_diffuse_legacy_style
        ao_generated = generate_ao_from_diffuse_legacy_style(source_bgr)
        ao_channel = np.clip(ao_generated * 255.0, 0.0, 255.0).astype(np.uint8)

    if ao_channel is None:
        return source

    ao_channel = _resize_channel_like(ao_channel, source_bgr)
    k = _odd_kernel(blur_radius)
    if k > 1:
        ao_channel = cv2.GaussianBlur(ao_channel, (k, k), 0)

    min_ao = float(np.clip(min_ao, 1.0 / 255.0, 1.0))
    ao_f = np.clip(ao_channel.astype(np.float32) / 255.0, min_ao, 1.0)

    # Reverse AO multiplication. Strength blends between untouched source and
    # full correction; MaxBoost prevents extreme values in very dark regions.
    full_gain = np.clip(1.0 / ao_f, 1.0, max(float(max_boost), 1.0))
    strength = float(np.clip(strength, 0.0, 1.0))
    gain = 1.0 + (full_gain - 1.0) * strength

    corrected = source_bgr.astype(np.float32) * gain[:, :, None]
    corrected_bgr = np.clip(corrected, 0.0, 255.0).astype(np.uint8)

    # Diagnostic line appears once per texture in the existing log stream and
    # confirms both config use and the actual AO correction range.
    print(
        f"  AO strip: strength={strength:.3f}, blur={blur_radius}, "
        f"AO={ao_f.min():.3f}-{ao_f.max():.3f}, gain={gain.min():.3f}-{gain.max():.3f}",
        flush=True,
    )

    if source_alpha is not None:
        return np.dstack((corrected_bgr, source_alpha))
    return corrected_bgr

def remove_alpha(img):
    """Return image without alpha while preserving BGR/RGB channels."""
    if img is None:
        return None
    if img.ndim == 3 and img.shape[2] >= 4:
        return img[:, :, :3].copy()
    return img


def generate_complex_normal_alpha_from_pbr_roughness(rmaos):
    """Shared Complex-normal-alpha rule for authored PBR roughness.

    Invert physical RMAOS red, then shape the *Complex normal alpha* to
    its configured mean and contrast. Does not modify Complex _m or RMAOS.
    """
    if rmaos is None or getattr(rmaos, "ndim", 0) != 3 or rmaos.shape[2] < 3:
        return None
    # OpenCV loads RGB images in BGR order.
    roughness = rmaos[:, :, 2].astype(np.float32)
    gloss = 255.0 - roughness
    target = float(np.clip(get_float("COMPLEX_NORMAL_ALPHA", "PbrTargetAverage", 65.0), 0.0, 255.0))
    contrast = max(0.0, get_float("COMPLEX_NORMAL_ALPHA", "PbrContrast", 0.5))
    # Adjust around the actual mean: no threshold/levels clipping of detail.
    adjusted = target + (gloss - float(gloss.mean())) * contrast
    return np.clip(np.rint(adjusted), 0, 255).astype(np.uint8)


def generate_complex_normal_alpha_from_diffuse(
    diffuse,
    levels_black: int | None = None,
    levels_white: int | None = None,
    target_average: float | None = None,
):
    """Generate a dark specular-style alpha channel for Complex normals.

    Recipe supplied by the project author:
      1. copy the diffuse into normal alpha,
      2. convert to grayscale,
      3. adjust levels to roughly 100-200,
      4. lower brightness so the average is around 30.

    The result should be mostly dark with brighter highlight/specular detail.
    """
    if diffuse is None:
        return None
    if levels_black is None:
        levels_black = get_int("COMPLEX_NORMAL_ALPHA", "LevelsBlack", 100)
    if levels_white is None:
        levels_white = get_int("COMPLEX_NORMAL_ALPHA", "LevelsWhite", 200)
    if target_average is None:
        target_average = get_float("COMPLEX_NORMAL_ALPHA", "TargetAverage", 30.0)

    bgr = _as_bgr(diffuse)
    if bgr is None:
        return None

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)

    lo = float(levels_black)
    hi = float(levels_white)
    if hi <= lo:
        hi = lo + 1.0

    # Levels: map [black, white] to [0, 255], clipping outside the range.
    alpha = (gray - lo) * (255.0 / (hi - lo))
    alpha = np.clip(alpha, 0.0, 255.0)

    # Brightness target: keep the alpha dark, only showing highlights.
    nonzero = alpha[alpha > 0]
    if nonzero.size:
        current_avg = float(nonzero.mean())
    else:
        current_avg = float(alpha.mean())

    if current_avg > 1e-6:
        alpha *= float(target_average) / current_avg

    return np.clip(alpha, 0.0, 255.0).astype(np.uint8)


def add_or_preserve_complex_normal_alpha(normal, diffuse=None):
    """Return a Complex normal with a meaningful alpha channel.

    If the input normal already has non-white alpha, preserve it. If alpha is
    missing or is a flat generated white channel, create the specular-style
    alpha from diffuse.
    """
    if normal is None:
        return None

    if normal.ndim == 2:
        normal_rgb = cv2.cvtColor(normal, cv2.COLOR_GRAY2BGR)
    else:
        normal_rgb = normal[:, :, :3].copy()

    existing_alpha = None
    if getattr(normal, "ndim", 0) == 3 and normal.shape[2] >= 4:
        a = normal[:, :, 3]
        if np.any(a < 255):
            existing_alpha = a.copy()

    alpha = existing_alpha
    if alpha is None:
        alpha = generate_complex_normal_alpha_from_diffuse(diffuse)

    if alpha is None:
        fallback_alpha = get_int("COMPLEX_NORMAL_ALPHA", "TargetAverage", 30)
        alpha = np.full(normal_rgb.shape[:2], fallback_alpha, dtype=np.uint8)
    elif alpha.shape[:2] != normal_rgb.shape[:2]:
        alpha = cv2.resize(alpha, (normal_rgb.shape[1], normal_rgb.shape[0]), interpolation=cv2.INTER_LINEAR)

    return np.dstack([normal_rgb, alpha.astype(np.uint8)])
