from pathlib import Path


def ensure_dir(path: Path) -> Path:
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def pbr_relative_dir(rel_dir: Path) -> Path:
    rel_dir = Path(rel_dir)
    if rel_dir.parts and rel_dir.parts[0].lower() == "textures":
        return Path("textures") / "PBR" / Path(*rel_dir.parts[1:])
    return Path("textures") / "PBR" / rel_dir


def complex_relative_dir(rel_dir: Path) -> Path:
    """Return the output directory for Complex Parallax textures.

    PBR inputs commonly live under textures/PBR. When converting back to
    Complex Parallax, remove that PBR container so output lands directly under
    textures while preserving all subfolders beneath it.
    """
    rel_dir = Path(rel_dir)
    parts = list(rel_dir.parts)

    if parts and parts[0].lower() == "textures":
        parts = parts[1:]

    if parts and parts[0].lower() == "pbr":
        parts = parts[1:]

    return Path("textures") / Path(*parts)


def texture_rel_dir(diffuse_path: Path, src_root: Path) -> Path:
    return Path(diffuse_path).parent.relative_to(src_root)
