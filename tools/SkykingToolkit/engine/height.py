from __future__ import annotations

import cv2
import numpy as np

from .master_config import height_defaults, source_height_defaults


def raw_normal_to_height(normal):
    """Generate a floating-point height map from a normal map using FFT integration."""
    if normal is None:
        return None

    if normal.ndim == 2:
        normal = cv2.cvtColor(normal, cv2.COLOR_GRAY2BGR)

    img = normal.astype(np.float32) / 255.0
    if img.shape[2] == 4:
        img = img[:, :, :3]

    nx = img[:, :, 2] * 2.0 - 1.0
    ny = img[:, :, 1] * 2.0 - 1.0

    gx = -nx
    gy = -ny

    h, w = gx.shape
    fx = np.fft.fft2(gx)
    fy = np.fft.fft2(gy)

    wx = 2.0 * np.pi * np.fft.fftfreq(w).reshape(1, w)
    wy = 2.0 * np.pi * np.fft.fftfreq(h).reshape(h, 1)

    denom = wx ** 2 + wy ** 2
    denom[0, 0] = 1.0

    fz = (-1j * wx * fx - 1j * wy * fy) / denom
    fz[0, 0] = 0.0

    hmap = np.real(np.fft.ifft2(fz))
    hmap -= hmap.min()
    if hmap.max() > 0:
        hmap /= hmap.max()

    return hmap


def apply_height_settings(height, settings: dict | None = None):
    """Apply contrast, clamp, and blur settings to a height map."""
    if height is None:
        return None
    if settings is None:
        settings = height_defaults()

    h = height.astype(np.float32)
    if h.max() <= 1.0:
        h *= 255.0

    mean = h.mean()
    contrast = float(settings.get("contrast_factor", 0.5))
    h = 127.0 + (h - mean) * contrast

    clamp_low = int(settings.get("clamp_low", 60))
    clamp_high = int(settings.get("clamp_high", 200))
    if clamp_high <= clamp_low:
        clamp_low, clamp_high = 0, 255

    h = np.clip(h, clamp_low, clamp_high)

    blur = float(settings.get("blur_radius", 4))
    if blur > 0:
        sigma = (blur ** 1.6) * 0.9
        h = cv2.GaussianBlur(
            h,
            (0, 0),
            sigmaX=sigma,
            sigmaY=sigma,
            borderType=cv2.BORDER_REFLECT_101,
        )

    return np.ascontiguousarray(np.clip(h, 0, 255).astype(np.uint8))


def normal_to_height(normal, settings: dict | None = None):
    return apply_height_settings(raw_normal_to_height(normal), settings)


def normalize_height_source(img, contrast_factor: float | None = None, clamp_low: int | None = None, clamp_high: int | None = None):
    """Normalize a source height/displacement map for parallax output."""
    if img is None:
        return None
    if contrast_factor is None or clamp_low is None or clamp_high is None:
        cfg = source_height_defaults()
        contrast_factor = cfg["contrast_factor"] if contrast_factor is None else contrast_factor
        clamp_low = cfg["clamp_low"] if clamp_low is None else clamp_low
        clamp_high = cfg["clamp_high"] if clamp_high is None else clamp_high

    h = img.astype(np.float32)
    if len(h.shape) == 3:
        h = cv2.cvtColor(h[:, :, :3], cv2.COLOR_BGR2GRAY)
    h = cv2.normalize(h, None, 0, 255, cv2.NORM_MINMAX)
    h = 127 + (h - h.mean()) * contrast_factor
    return np.clip(h, clamp_low, clamp_high).astype(np.uint8)


def extract_height_from_complex_m(complex_m):
    """Extract height from Complex Parallax _m alpha when present."""
    if complex_m.ndim == 3 and complex_m.shape[2] >= 4:
        return complex_m[:, :, 3].astype(np.uint8)
    if complex_m.ndim == 2:
        return complex_m.astype(np.uint8)
    return cv2.cvtColor(complex_m[:, :, :3], cv2.COLOR_BGR2GRAY)
