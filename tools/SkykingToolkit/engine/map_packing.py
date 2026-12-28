from __future__ import annotations

import cv2
import numpy as np

from .master_config import get_bool, get_float, get_int


def luminance_bgr(img):
    if img.ndim == 2:
        return img.astype(np.float32)
    rgb = img[:, :, :3].astype(np.float32)
    # OpenCV uses BGR order.
    return 0.0722 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.2126 * rgb[..., 2]


def blur_3x3(img):
    kernel = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]], dtype=np.float32)
    kernel /= kernel.sum()
    padded = np.pad(img, ((1, 1), (1, 1)), mode="edge")
    out = np.zeros_like(img)
    for y in range(3):
        for x in range(3):
            out += kernel[y, x] * padded[y:y + img.shape[0], x:x + img.shape[1]]
    return out


def apply_metalness_intensity(metal, output_profile: str = "pbr"):
    """Boost authored metalness only where metal pixels exist.

    Black/background pixels remain black. Pixels above the configured threshold
    are scaled so the strongest metal approaches the target for the requested
    output profile, then blended by Strength. Complex Parallax and PBR use
    separate targets while black/non-metal pixels remain black.
    """
    arr = np.clip(metal.astype(np.float32), 0.0, 255.0)
    threshold = float(get_int("METALNESS", "Threshold", 8))
    if output_profile.lower() == "complex":
        target = float(get_int("METALNESS", "ComplexTargetBrightness", 65))
    else:
        # Fall back to the old TargetBrightness option for compatibility with
        # configurations created before separate PBR/Complex targets existed.
        target = float(get_int(
            "METALNESS",
            "PBRTargetBrightness",
            get_int("METALNESS", "TargetBrightness", 245),
        ))
    strength = np.clip(get_float("METALNESS", "Strength", 1.0), 0.0, 1.0)
    mask = arr > threshold
    if not np.any(mask) or strength <= 0.0:
        return arr.astype(np.uint8)
    current_max = float(arr[mask].max())
    if current_max <= 0.0:
        return arr.astype(np.uint8)
    scale = target / current_max
    boosted = arr.copy()
    boosted[mask] = np.clip(arr[mask] * scale, 0.0, 255.0)
    out = arr.copy()
    out[mask] = arr[mask] * (1.0 - strength) + boosted[mask] * strength
    out[~mask] = 0.0
    return np.clip(out, 0, 255).astype(np.uint8)


def boost_metal_to_white(metal):
    """Backward-compatible alias for configured PBR metalness intensity."""
    return apply_metalness_intensity(metal, output_profile="pbr")


def generate_ao_from_diffuse_legacy_style(diffuse):
    """Legacy AO detail with a configurable gray shadow floor.

    The linear remap lifts dark areas without clipping away their gradients.
    """
    diffuse_rgb = diffuse[:, :, :3] if diffuse.ndim == 3 else cv2.cvtColor(diffuse, cv2.COLOR_GRAY2BGR)
    luma = diffuse_rgb.mean(axis=2).astype(np.float32) / 255.0
    original_ao = np.clip(luma * get_float("AO_GENERATOR", "DiffuseMultiplier", 3.3), 0.0, 1.0)
    min_brightness = float(np.clip(get_float("AO_GENERATOR", "MinBrightness", 0.45), 0.0, 1.0))
    return min_brightness + (1.0 - min_brightness) * original_ao


def _robust_normalize(img, low_percentile: float, high_percentile: float):
    """Normalize an image with percentile limits so outliers do not dominate."""
    low = float(np.percentile(img, low_percentile))
    high = float(np.percentile(img, high_percentile))
    if high <= low + 1e-6:
        return np.full_like(img, 0.5, dtype=np.float32)
    return np.clip((img - low) / (high - low), 0.0, 1.0).astype(np.float32)


def generate_roughness_from_diffuse(diffuse, metalness=None):
    """Generate PBR roughness from an already-cleaned albedo/diffuse image.

    The source image is converted directly to grayscale, optionally softened and
    lightly contrast-adjusted, then shifted to the configured brightness for
    metal and non-metal regions.  The toolkit intentionally keeps its existing
    Base convention: lower Base values produce a brighter RMAOS R channel, while
    higher Base values produce a darker one.

    When a metalness map is available, the configured METALNESS Threshold is
    used to reject low-level noise/compression artifacts before selecting the
    MetalBase.
    """
    diffuse_rgb = (
        diffuse[:, :, :3]
        if diffuse.ndim == 3
        else cv2.cvtColor(diffuse, cv2.COLOR_GRAY2BGR)
    )
    gray = luminance_bgr(diffuse_rgb).astype(np.float32)

    # Roughness detail should be the inverse of the cleaned albedo luminance.
    # Bright albedo detail becomes dark roughness detail and vice versa; the
    # configured Base/MetalBase/NonMetalBase then place each material region
    # at its desired average brightness.
    gray = 255.0 - gray

    blur_radius = max(get_float("ROUGHNESS", "BlurRadius", 1.0), 0.0)
    if blur_radius > 0.0:
        gray = cv2.GaussianBlur(
            gray,
            (0, 0),
            sigmaX=blur_radius,
            sigmaY=blur_radius,
            borderType=cv2.BORDER_REFLECT,
        )

    contrast = get_float("ROUGHNESS", "Contrast", 0.10)
    gray = 127.5 + ((gray - 127.5) * (1.0 + contrast))
    gray = np.clip(gray, 0.0, 255.0)

    default_base = np.clip(get_float("ROUGHNESS", "Base", 0.70), 0.0, 1.0)
    nonmetal_base = np.clip(
        get_float("ROUGHNESS", "NonMetalBase", default_base), 0.0, 1.0
    )
    metal_base = np.clip(
        get_float("ROUGHNESS", "MetalBase", 0.20), 0.0, 1.0
    )

    use_selector = (
        get_bool("ROUGHNESS", "UseMetalnessForBase", True)
        and metalness is not None
    )

    if use_selector:
        metal_mask = metalness
        if getattr(metal_mask, "ndim", 0) == 3:
            metal_mask = metal_mask[:, :, 0]
        if metal_mask.shape[:2] != gray.shape[:2]:
            metal_mask = cv2.resize(
                metal_mask,
                (gray.shape[1], gray.shape[0]),
                interpolation=cv2.INTER_NEAREST,
            )
        threshold = float(get_int("METALNESS", "Threshold", 8))
        is_metal = metal_mask.astype(np.float32) > threshold
    else:
        is_metal = np.zeros(gray.shape, dtype=bool)
        nonmetal_base = default_base

    out = gray.copy()

    def shift_region(mask, base_value):
        if not np.any(mask):
            return
        # Existing toolkit convention: lower Base => brighter output.
        target = (1.0 - float(base_value)) * 255.0
        current = float(out[mask].mean())
        out[mask] = np.clip(out[mask] + (target - current), 0.0, 255.0)

    shift_region(~is_metal, nonmetal_base)
    if use_selector:
        shift_region(is_metal, metal_base)

    return np.clip(out / 255.0, 0.0, 1.0).astype(np.float32)


def build_complex_m_from_legacy(diffuse, height, settings: dict, metalness=None, use_metalness_map: bool = True):
    """Build Complex Parallax _m from legacy diffuse/normal-derived height plus optional metalness."""
    h, w = diffuse.shape[:2]
    if height.shape[:2] != (h, w):
        height = cv2.resize(height, (w, h), interpolation=cv2.INTER_LINEAR)

    diffuse_rgb = diffuse[:, :, :3] if diffuse.ndim == 3 else cv2.cvtColor(diffuse, cv2.COLOR_GRAY2BGR)
    green = diffuse_rgb[:, :, 1].astype(np.float32)
    green_target = get_float("COMPLEX_M", "GlossTargetBrightness", 65)
    green = green + (green_target - green.mean())
    green = np.clip(green, 0, 255).astype(np.uint8)

    if use_metalness_map and metalness is not None:
        # Authored metalness must pass through unchanged. Resize only if needed,
        # and use nearest-neighbor so hard black/white masks stay intact.
        if metalness.shape[:2] != (h, w):
            metalness = cv2.resize(metalness, (w, h), interpolation=cv2.INTER_NEAREST)
        metal = apply_metalness_intensity(metalness, output_profile="complex")
    else:
        metal = np.zeros((h, w), dtype=np.uint8)

    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[:, :, 0] = metal
    out[:, :, 1] = green
    out[:, :, 2] = metal
    out[:, :, 3] = height
    return out


def extract_metalness_from_rmaos(rmaos, target_size):
    """Extract physical G (metalness) from an OpenCV-loaded RMAOS image.

    OpenCV stores color images as BGR/BGRA, but the physical green channel is
    still array channel 1. Resize with nearest-neighbor so authored masks are
    not blurred, then apply the configured Complex output intensity exactly
    once. If no usable RMAOS is present, return black.
    """
    h, w = target_size
    if rmaos is None or getattr(rmaos, "ndim", 0) != 3 or rmaos.shape[2] < 2:
        return np.zeros((h, w), dtype=np.uint8)

    metal = rmaos[:, :, 1]
    if metal.shape[:2] != (h, w):
        metal = cv2.resize(metal, (w, h), interpolation=cv2.INTER_NEAREST)

    return apply_metalness_intensity(metal, output_profile="complex")


def build_complex_m_from_pbr(diffuse, height, rmaos=None):
    """Build Complex Parallax _m from an existing PBR texture set.

    RMAOS physical G is metalness and is always packed into both physical R
    and physical B of the Complex _m map. The duplicated assignment happens at
    the final packing step so later workflow changes cannot bypass it.
    """
    h, w = diffuse.shape[:2]
    if height.shape[:2] != (h, w):
        height = cv2.resize(height, (w, h), interpolation=cv2.INTER_LINEAR)

    # Complex _m physical G is a grayscale copy of the PBR diffuse, adjusted
    # to an average brightness of 75.  This is intentionally different from
    # the legacy conversion path, which keeps its own configurable behavior.
    green = luminance_bgr(diffuse).astype(np.float32)
    # PBR -> Complex functional rule: grayscale diffuse targets brightness 75.
    # This is intentionally hardcoded and does not modify Config.txt.
    green = green + (75.0 - float(green.mean()))
    green = np.clip(green, 0, 255).astype(np.uint8)

    # PBR -> Complex functional rule: physical RMAOS G is metalness and is
    # written to both _m R and B with its authored mask scaled to a maximum
    # brightness of 65. This bypasses global metalness tuning so legacy/PBR
    # generation behavior and Config.txt remain unchanged.
    if rmaos is None or getattr(rmaos, "ndim", 0) != 3 or rmaos.shape[2] < 2:
        metal = np.zeros((h, w), dtype=np.uint8)
    else:
        metal = rmaos[:, :, 1]
        if metal.shape[:2] != (h, w):
            metal = cv2.resize(metal, (w, h), interpolation=cv2.INTER_NEAREST)
        metal = metal.astype(np.float32)
        active = metal > 0.0
        if np.any(active):
            strongest = float(metal[active].max())
            if strongest > 0.0:
                metal[active] *= 65.0 / strongest
        metal[~active] = 0.0
        metal = np.clip(metal, 0, 255).astype(np.uint8)

    # OpenCV arrays are BGRA:
    #   array 0 -> physical Blue  (metalness)
    #   array 1 -> physical Green (glossiness)
    #   array 2 -> physical Red   (environment mask mirrors metalness)
    #   array 3 -> physical Alpha (height)
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[:, :, 0] = metal
    out[:, :, 1] = green
    out[:, :, 2] = metal
    out[:, :, 3] = height
    return out


def build_rmaos_from_legacy(diffuse, normal, use_rmaos_alpha: bool, metalness=None, use_metalness_map: bool = True, roughness_source=None):
    """Build PBR RMAOS from legacy diffuse/normal plus optional metalness."""
    h, w = diffuse.shape[:2]
    authored_metalness = metalness if use_metalness_map else None
    rough_input = roughness_source if roughness_source is not None else diffuse
    rough = generate_roughness_from_diffuse(rough_input, authored_metalness)

    if use_metalness_map and metalness is not None:
        if metalness.shape[:2] != (h, w):
            metalness = cv2.resize(metalness, (w, h), interpolation=cv2.INTER_NEAREST)
        metal = apply_metalness_intensity(metalness).astype(np.float32) / 255.0
    else:
        metal = np.zeros((h, w), dtype=np.float32)

    ao = generate_ao_from_diffuse_legacy_style(diffuse)

    channels = 3
    out = np.empty((h, w, channels), dtype=np.uint8)
    out[:, :, 0] = (ao * 255).astype(np.uint8)
    out[:, :, 1] = (metal * 255).astype(np.uint8)
    out[:, :, 2] = (rough * 255).astype(np.uint8)
    return out


def build_rmaos_from_complex(diffuse, normal, complex_m, use_rmaos_alpha: bool, roughness_source=None):
    """Build PBR RMAOS from an existing Complex Parallax texture set."""
    h, w = diffuse.shape[:2]
    if normal.shape[:2] != (h, w):
        normal = cv2.resize(normal, (w, h), interpolation=cv2.INTER_LINEAR)
    if complex_m.shape[:2] != (h, w):
        complex_m = cv2.resize(complex_m, (w, h), interpolation=cv2.INTER_LINEAR)

    authored_metalness = (
        complex_m[..., 0]
        if complex_m.ndim == 3 and complex_m.shape[2] >= 3
        else None
    )
    rough_input = roughness_source if roughness_source is not None else diffuse
    rough = generate_roughness_from_diffuse(rough_input, authored_metalness)

    if complex_m.ndim == 3 and complex_m.shape[2] >= 3:
        # Complex _m blue channel is metalness. Preserve authored values exactly.
        # OpenCV reads BGRA, so array channel 0 is the texture blue channel.
        metal = apply_metalness_intensity(complex_m[..., 0]).astype(np.float32) / 255.0
    else:
        metal = np.zeros((h, w), dtype=np.float32)

    ao = generate_ao_from_diffuse_legacy_style(diffuse)

    channels = 3
    out = np.zeros((h, w, channels), dtype=np.uint8)
    out[:, :, 0] = (ao * 255).astype(np.uint8)
    out[:, :, 1] = (metal * 255).astype(np.uint8)
    out[:, :, 2] = (rough * 255).astype(np.uint8)
    return out


def pack_source_rmaos(roughness, metalness=None, ao=None, specular=None, use_alpha: bool = False):
    """Pack Quixel/Substance roughness, metalness, AO, and optional specular into RMAOS.

    Engine channel convention uses OpenCV order for image arrays:
    channel 0 = AO (written as texture B), channel 1 = metalness (G),
    channel 2 = roughness (R). Alpha is emitted only when explicitly requested.
    """
    if roughness is None:
        return None
    h, w = roughness.shape[:2]

    if metalness is not None and metalness.shape[:2] != (h, w):
        metalness = cv2.resize(metalness, (w, h), interpolation=cv2.INTER_LINEAR)
    if ao is not None and ao.shape[:2] != (h, w):
        ao = cv2.resize(ao, (w, h), interpolation=cv2.INTER_LINEAR)
    if specular is not None and specular.shape[:2] != (h, w):
        specular = cv2.resize(specular, (w, h), interpolation=cv2.INTER_LINEAR)

    g = apply_metalness_intensity(metalness) if metalness is not None else np.zeros((h, w), np.uint8)
    b = ao if ao is not None else np.full((h, w), 255, np.uint8)

    channels = 3
    out = np.zeros((h, w, channels), np.uint8)
    out[..., 0] = b
    out[..., 1] = g
    out[..., 2] = roughness
    if use_alpha:
        out[..., 3] = specular if specular is not None else 255 - roughness
    return out
