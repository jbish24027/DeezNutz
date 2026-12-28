from pathlib import Path
import shutil
import cv2
import numpy as np
from PIL import Image

from .runtime import TEXCONV_EXE, MAGICK_EXE
from .process import run_command
from .diffuse_ops import add_or_preserve_complex_normal_alpha

SUPPORTED_TEXTURE_EXTS = {".dds", ".png", ".tga", ".tif", ".tiff", ".jpg", ".jpeg", ".exr"}

# Engine-wide output texture format policy.
# These helpers make the rules explicit so every tool can use the same behavior.
COMPLEX_DIFFUSE_RGB_FORMAT = "B8G8R8X8_UNORM"  # RGB-only, non-sRGB when source has no meaningful alpha
COMPLEX_DIFFUSE_RGBA_FORMAT = "B8G8R8A8_UNORM"  # 8-bit BGRA, non-sRGB, preserves meaningful source alpha
PBR_DIFFUSE_FORMAT = "BC7_UNORM"            # written as *_SRGB by png_to_dds(..., srgb=True)
PBR_NORMAL_FORMAT = "BC7_UNORM"             # RGB normal, no alpha, not BC1
COMPLEX_NORMAL_FORMAT = "BC7_UNORM"         # preserves alpha for specular/roughness workflows
RMAOS_RGB_FORMAT = "BC1_UNORM"             # compressed, linear RGB; opaque input, no alpha channel
RMAOS_RGBA_FORMAT = "BC1_UNORM"            # legacy alias; RMAOS alpha is forbidden



def ensure_dir(path: Path) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)


def is_texture(path: Path) -> bool:
    return Path(path).suffix.lower() in SUPPORTED_TEXTURE_EXTS


def texconv_to_png(src: Path, tmp_dir: Path) -> Path | None:
    src = Path(src)
    tmp_dir = Path(tmp_dir)
    ensure_dir(tmp_dir)
    before = set(tmp_dir.glob("*.png"))
    result = run_command([TEXCONV_EXE, "-ft", "png", "-o", tmp_dir, "-y", src])
    if result.returncode != 0:
        return None
    expected = tmp_dir / f"{src.stem}.png"
    if expected.exists():
        return expected
    after = set(tmp_dir.glob(f"{src.stem}*.png"))
    new_files = list(after - before)
    if new_files:
        return new_files[0]
    return next(tmp_dir.glob(f"{src.stem}*.png"), None)


def magick_to_png(src: Path, tmp_dir: Path) -> Path | None:
    src = Path(src)
    tmp_dir = Path(tmp_dir)
    ensure_dir(tmp_dir)
    out = tmp_dir / f"{src.stem}.png"
    result = run_command([MAGICK_EXE, src, out])
    if result.returncode == 0 and out.exists():
        return out
    return None


def image_to_png(src: Path, tmp_dir: Path) -> Path | None:
    src = Path(src)
    if not src.exists():
        print(f"Missing texture: {src}")
        return None
    suffix = src.suffix.lower()
    if suffix == ".exr":
        return magick_to_png(src, tmp_dir)
    if suffix == ".dds":
        return texconv_to_png(src, tmp_dir)
    # Use ImageMagick for TIFF/TGA/JPG/PNG too because it is consistent and handles odd bit depths better.
    return magick_to_png(src, tmp_dir)


def read_image(src: Path, tmp_dir: Path, flags=cv2.IMREAD_UNCHANGED):
    png = image_to_png(src, tmp_dir)
    if png is None:
        return None, None
    img = cv2.imread(str(png), flags)
    if img is None:
        print(f"Could not read converted image: {png}")
    return img, png


def read_gray(src: Path, tmp_dir: Path):
    img, png = read_image(src, tmp_dir, cv2.IMREAD_GRAYSCALE)
    return img, png


def write_png(path: Path, img) -> Path:
    path = Path(path)
    ensure_dir(path.parent)
    ok = cv2.imwrite(str(path), img)
    if not ok:
        raise RuntimeError(f"Could not write PNG: {path}")
    return path


def has_meaningful_alpha(img) -> bool:
    """Return True only when an image has an alpha channel that is not flat white.

    A flat 255 alpha channel is common after conversion and should not cause
    the engine to preserve/write alpha.
    """
    return (
        img is not None
        and getattr(img, "ndim", 0) == 3
        and img.shape[2] >= 4
        and bool(np.any(img[:, :, 3] < 255))
    )


def strip_alpha_if_flat_white(img):
    """Drop alpha when it is a meaningless all-white channel; preserve real alpha."""
    if img is not None and getattr(img, "ndim", 0) == 3 and img.shape[2] >= 4 and not has_meaningful_alpha(img):
        return img[:, :, :3]
    return img


def force_no_alpha(img):
    """Return an RGB/BGR image with no alpha channel."""
    if img is None:
        return None
    if getattr(img, "ndim", 0) == 2:
        return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    if img.ndim == 3 and img.shape[2] >= 4:
        return img[:, :, :3]
    return img


def should_use_sepalpha(out: Path, srgb: bool, has_alpha: bool) -> bool:
    """
    Use texconv -sepalpha only when the texture actually contains a meaningful
    alpha channel.

    Diffuse textures (srgb=True) may contain transparency.
    Generated _m textures always use alpha.
    Generated _rmaos textures never use alpha.
    """

    stem = Path(out).stem.lower()

    if srgb:
        return has_alpha

    if stem.endswith("_m"):
        return True

    if stem.endswith("_rmaos"):
        return False

    return False

def png_to_dds(png: Path, out: Path, fmt: str, srgb: bool = False) -> bool:
    png = Path(png)
    out = Path(out)
    ensure_dir(out.parent)

    if not png.exists():
        print(f"Missing PNG, cannot convert: {png}")
        return False

    dds_format = fmt
    if srgb and not dds_format.upper().endswith("_SRGB"):
        dds_format = dds_format + "_SRGB"

    # Enforce the engine-wide RMAOS contract even when a caller supplies RGBA.
    # BC1 is compressed and linear. Drop input alpha so texconv encodes
    # opaque RGB data rather than BC1 punch-through transparency.
    if out.stem.lower().endswith("_rmaos"):
        fmt = RMAOS_RGB_FORMAT
        dds_format = fmt
        img = cv2.imread(str(png), cv2.IMREAD_UNCHANGED)
        if img is None:
            print(f"Could not read RMAOS input: {png}")
            return False
        if img.ndim == 3 and img.shape[2] == 4:
            clean_png = png.parent / (png.stem + "_rgb_only.png")
            if not cv2.imwrite(str(clean_png), img[:, :, :3]):
                return False
            png = clean_png
    # Detect meaningful alpha for other texture types.
    img = cv2.imread(str(png), cv2.IMREAD_UNCHANGED)
    has_alpha = has_meaningful_alpha(img)

    cmd = [
        TEXCONV_EXE,
        "-ft",
        "dds",
        "-f",
        dds_format,
        "-o",
        out.parent,
        "-y",
    ]

    # PNG/JPEG/TGA diffuse and emissive inputs are already authored in sRGB.
    # Explicitly mark the input as sRGB so texconv does not interpret those
    # byte values as linear data and re-encode them, which causes a broad
    # washed-out/over-bright result. The _SRGB output format still provides
    # the correct runtime color-space metadata.
    if srgb:
        cmd.append("-srgbi")

    if should_use_sepalpha(out, srgb, has_alpha):
        cmd.append("-sepalpha")

    cmd.append(png)

    result = run_command(cmd)

    if result.returncode != 0:
        return False

    produced = out.parent / f"{png.stem}.dds"

    if not produced.exists():
        print(f"Expected DDS was not created: {produced}")
        return False

    if produced.resolve() == out.resolve():
        return True

    if out.exists():
        out.unlink()

    produced.replace(out)
    return True


def copy_or_convert_to_dds(src: Path, out: Path, fmt: str, srgb: bool, tmp_dir: Path) -> bool:
    src = Path(src)
    out = Path(out)
    ensure_dir(out.parent)
    if src.suffix.lower() == ".dds":
        # Rebuild diffuse DDS files as BC7_UNORM_SRGB when requested.
        # Non-sRGB textures (normals, height, RMAOS, etc.) are copied directly.
        if srgb:
            png = image_to_png(src, tmp_dir)
            if png is None:
                return False
            return png_to_dds(png, out, fmt, srgb=True)

        shutil.copy2(src, out)
        return True
    png = image_to_png(src, tmp_dir)
    if png is None:
        return False
    return png_to_dds(png, out, fmt, srgb=srgb)


def resize_like(img, reference):
    h, w = reference.shape[:2]
    if img.shape[:2] == (h, w):
        return img
    return cv2.resize(img, (w, h), interpolation=cv2.INTER_LINEAR)


def to_gray_uint8(img):
    if img is None:
        return None
    if img.ndim == 2:
        gray = img
    else:
        gray = cv2.cvtColor(img[:, :, :3], cv2.COLOR_BGR2GRAY)
    if gray.dtype != np.uint8:
        gray = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    return gray


def convert_dds_direct(src: Path, out: Path, dds_format: str) -> bool:
    """Convert a source texture directly to DDS with texconv, avoiding PNG round-trip."""
    src = Path(src)
    out = Path(out)
    ensure_dir(out.parent)

    result = run_command([
        TEXCONV_EXE,
        "-ft", "dds",
        "-f", dds_format,
        "-o", out.parent,
        "-y",
        src,
    ])
    if result.returncode != 0:
        return False

    produced = out.parent / f"{src.stem}.dds"
    if not produced.exists():
        print(f"Expected DDS was not created: {produced}")
        return False

    if produced.resolve() != out.resolve():
        if out.exists():
            out.unlink()
        produced.replace(out)
    return True


def convert_pbr_diffuse(src: Path, out: Path) -> bool:
    """Convert diffuse directly to BC7_UNORM_SRGB with texconv."""
    src = Path(src)
    out = Path(out)
    ensure_dir(out.parent)

    result = run_command([
        TEXCONV_EXE,
        "-ft", "dds",
        "-f", "BC7_UNORM_SRGB",
        "-srgbi",
        "-o", out.parent,
        "-y",
        src,
    ])
    if result.returncode != 0:
        return False

    produced = out.parent / f"{src.stem}.dds"
    if not produced.exists():
        print(f"Expected DDS was not created: {produced}")
        return False

    if produced.resolve() != out.resolve():
        if out.exists():
            out.unlink()
        produced.replace(out)
    return True



def convert_complex_diffuse(src: Path, out: Path, tmp_dir: Path) -> bool:
    """Write a Complex Parallax diffuse using the engine's non-sRGB RGB policy.

    DDS inputs are rebuilt instead of copied so legacy sRGB/compressed inputs do not
    leak through into Complex Parallax output. Flat white alpha is discarded; real
    source alpha is preserved.
    """
    img, _ = read_image(src, tmp_dir, cv2.IMREAD_UNCHANGED)
    if img is None:
        return False
    img = strip_alpha_if_flat_white(img)
    tmp_png = Path(tmp_dir) / f"{Path(out).stem}_complex_diffuse.png"
    write_png(tmp_png, img)
    fmt = COMPLEX_DIFFUSE_RGBA_FORMAT if has_meaningful_alpha(img) else COMPLEX_DIFFUSE_RGB_FORMAT
    return png_to_dds(tmp_png, out, fmt, srgb=False)


def convert_pbr_normal(src: Path, out: Path, tmp_dir: Path) -> bool:
    """Write a PBR normal as BC7 with no alpha.

    DDS inputs are intentionally rebuilt through a temporary RGB PNG so any
    incoming Complex/legacy normal alpha channel is removed before texconv runs.
    This avoids BC5 channel surprises and avoids carrying alpha into PBR normals.
    """
    img, _ = read_image(src, tmp_dir, cv2.IMREAD_UNCHANGED)
    if img is None:
        return False
    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    elif img.ndim == 3 and img.shape[2] >= 4:
        img = img[:, :, :3]
    tmp_png = Path(tmp_dir) / f"{Path(out).stem}_pbr_normal_rgb.png"
    write_png(tmp_png, img)
    return png_to_dds(tmp_png, out, PBR_NORMAL_FORMAT, srgb=False)


def convert_complex_normal(src: Path, out: Path, tmp_dir: Path, diffuse=None, alpha=None) -> bool:
    """Write a Complex Parallax normal as BC7 with required alpha.

    Complex normals need alpha for specular-style material response. Preserve a
    meaningful source alpha when present; otherwise generate a dark specular
    alpha from the diffuse/albedo image.
    """
    img, _ = read_image(src, tmp_dir, cv2.IMREAD_UNCHANGED)
    if img is None:
        return False
    if alpha is not None:
        if img.ndim == 2:
            normal_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        else:
            normal_rgb = img[:, :, :3]
        if alpha.shape[:2] != normal_rgb.shape[:2]:
            alpha = cv2.resize(
                alpha,
                (normal_rgb.shape[1], normal_rgb.shape[0]),
                interpolation=cv2.INTER_LINEAR,
            )
        img = np.dstack((normal_rgb, np.clip(alpha, 0, 255).astype(np.uint8)))
    else:
        img = add_or_preserve_complex_normal_alpha(img, diffuse=diffuse)
    tmp_png = Path(tmp_dir) / f"{Path(out).stem}_complex_normal_rgba.png"
    write_png(tmp_png, img)
    return png_to_dds(tmp_png, out, COMPLEX_NORMAL_FORMAT, srgb=False)


def convert_rmaos(png: Path, out: Path, use_alpha: bool = False) -> bool:
    """Always write an alpha-free RMAOS; obsolete GUI alpha flags are ignored."""
    return png_to_dds(png, out, RMAOS_RGB_FORMAT, srgb=False)


def convert_image_to_dds(img, tmp_png: Path, out: Path, fmt: str, srgb: bool = False) -> bool:
    """Write an in-memory image to a temporary PNG, then convert to DDS."""
    write_png(tmp_png, img)
    return png_to_dds(tmp_png, out, fmt, srgb=srgb)


def convert_complex_diffuse_image(img, tmp_png: Path, out: Path) -> bool:
    """Write an already-processed Complex diffuse image using non-sRGB policy."""
    img = strip_alpha_if_flat_white(img)
    fmt = COMPLEX_DIFFUSE_RGBA_FORMAT if has_meaningful_alpha(img) else COMPLEX_DIFFUSE_RGB_FORMAT
    return convert_image_to_dds(img, tmp_png, out, fmt, srgb=False)


def convert_pbr_albedo_image(img, tmp_png: Path, out: Path) -> bool:
    """Write a processed PBR albedo without applying additional color changes.

    The image pixels are written to PNG exactly as supplied, then texconv encodes
    them as BC7 sRGB.  No brightness, levels, normalization, or gamma operation is
    performed here.  Meaningful source alpha is preserved; flat conversion-created
    white alpha is discarded.
    """
    img = strip_alpha_if_flat_white(img)
    return convert_image_to_dds(img, tmp_png, out, PBR_DIFFUSE_FORMAT, srgb=True)


def convert_pbr_normal_image(img, tmp_png: Path, out: Path) -> bool:
    """Write an already-processed PBR normal as BC7 without alpha."""
    img = force_no_alpha(img)
    return convert_image_to_dds(img, tmp_png, out, PBR_NORMAL_FORMAT, srgb=False)
