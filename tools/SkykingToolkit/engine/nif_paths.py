from __future__ import annotations

"""Copy mesh folders and update Skyrim NIF texture paths.

This module edits only the NIF header string table. Skyrim NIF blocks refer to
these strings by index, so changing a string's length does not change any mesh
block, shader flag, geometry, collision, or material data.
"""

from dataclasses import dataclass
from pathlib import Path
import shutil
import struct
import tempfile


class NifPathError(RuntimeError):
    pass


@dataclass
class NifPathResult:
    meshes_copied: int = 0
    nifs_scanned: int = 0
    nifs_modified: int = 0
    texture_paths_changed: int = 0
    nifs_unchanged: int = 0
    errors: int = 0


@dataclass
class _NifLayout:
    block_types: list[bytes]
    block_type_indices: list[int]
    block_sizes: list[int]
    block_sizes_offset: int
    blocks_start: int


def _u16(data: bytes, offset: int) -> tuple[int, int]:
    if offset + 2 > len(data):
        raise NifPathError("Unexpected end of NIF header")
    return struct.unpack_from("<H", data, offset)[0], offset + 2


def _u32(data: bytes, offset: int) -> tuple[int, int]:
    if offset + 4 > len(data):
        raise NifPathError("Unexpected end of NIF header")
    return struct.unpack_from("<I", data, offset)[0], offset + 4


def _sized_string(data: bytes, offset: int, max_length: int = 1_048_576) -> tuple[bytes, int]:
    length, offset = _u32(data, offset)
    if length > max_length or offset + length > len(data):
        raise NifPathError(f"Invalid NIF string length: {length}")
    return data[offset:offset + length], offset + length


def _short_string(data: bytes, offset: int, max_length: int = 255) -> tuple[bytes, int]:
    """Read the one-byte-length strings used by Bethesda export metadata."""
    if offset >= len(data):
        raise NifPathError("Unexpected end of NIF export header")
    length = data[offset]
    offset += 1
    if length > max_length or offset + length > len(data):
        raise NifPathError(f"Invalid NIF short string length: {length}")
    return data[offset:offset + length], offset + length


def _parse_string_table(data: bytes) -> tuple[int, int, list[bytes], int]:
    newline = data.find(b"\n")
    if newline < 0 or newline > 256:
        raise NifPathError("Not a supported NIF file")

    header = data[:newline + 1]
    if not (header.startswith(b"Gamebryo File Format") or header.startswith(b"NetImmerse File Format")):
        raise NifPathError("Not a Gamebryo/NetImmerse NIF")

    base = newline + 1
    version, pos = _u32(data, base)
    if version < 0x14010003:
        raise NifPathError("NIF version does not use a header string table")

    if pos >= len(data):
        raise NifPathError("Truncated NIF header")
    endian = data[pos]
    pos += 1
    if endian != 1:
        raise NifPathError("Only little-endian NIF files are supported")

    # Bethesda NIFs include User Version 2 (the BS stream version) after the
    # block count. Some exporters, including Outfit Studio, then write three
    # one-byte-length metadata strings (author, process script, export script).
    # Standard Gamebryo files may omit either section, so try the supported
    # layouts and accept only a fully validated header.
    layouts = (
        (True, True),   # Bethesda + exporter metadata (e.g. Outfit Studio)
        (True, False),  # Bethesda without exporter metadata
        (False, False), # Standard Gamebryo
    )
    for has_user_version_2, has_export_info in layouts:
        try:
            p = pos
            _, p = _u32(data, p)  # user version
            num_blocks, p = _u32(data, p)
            if not (0 < num_blocks <= 1_000_000):
                raise NifPathError("Invalid block count")
            if has_user_version_2:
                _, p = _u32(data, p)
            if has_export_info:
                for _ in range(3):
                    value, p = _short_string(data, p)
                    # Export metadata is textual. Permit a trailing NUL, which
                    # is emitted by Outfit Studio and some related tools.
                    _decode_nif_text(value.rstrip(b"\x00"))

            num_block_types, p = _u16(data, p)
            if not (0 < num_block_types <= 65_535):
                raise NifPathError("Invalid block type count")

            block_types = []
            for _ in range(num_block_types):
                value, p = _sized_string(data, p, 4096)
                value.decode("ascii")
                block_types.append(value)
            if not any(t.startswith((b"Ni", b"BS", b"bhk")) for t in block_types):
                raise NifPathError("Invalid block type table")

            type_index_bytes = num_blocks * 2
            size_bytes = num_blocks * 4
            if p + type_index_bytes + size_bytes > len(data):
                raise NifPathError("Truncated block tables")
            p += type_index_bytes + size_bytes

            num_strings, p = _u32(data, p)
            max_string_length_offset = p
            _, p = _u32(data, p)
            if num_strings > 2_000_000:
                raise NifPathError("Invalid string count")

            string_table_start = p
            strings = []
            for _ in range(num_strings):
                value, p = _sized_string(data, p)
                strings.append(value)

            return string_table_start, p, strings, max_string_length_offset
        except (NifPathError, UnicodeDecodeError, struct.error):
            continue

    raise NifPathError("Unsupported or malformed NIF header")


def _parse_layout(data: bytes) -> _NifLayout:
    """Parse the block tables and locate the NIF block-data region."""
    newline = data.find(b"\n")
    if newline < 0 or newline > 256:
        raise NifPathError("Not a supported NIF file")
    pos = newline + 1
    version, pos = _u32(data, pos)
    if pos >= len(data) or data[pos] != 1:
        raise NifPathError("Only little-endian NIF files are supported")
    pos += 1

    layouts = ((True, True), (True, False), (False, False))
    for has_user_version_2, has_export_info in layouts:
        try:
            p = pos
            _, p = _u32(data, p)
            num_blocks, p = _u32(data, p)
            if not (0 < num_blocks <= 1_000_000):
                raise NifPathError("Invalid block count")
            if has_user_version_2:
                _, p = _u32(data, p)
            if has_export_info:
                for _ in range(3):
                    value, p = _short_string(data, p)
                    _decode_nif_text(value.rstrip(b"\x00"))

            num_block_types, p = _u16(data, p)
            if not (0 < num_block_types <= 65_535):
                raise NifPathError("Invalid block type count")
            block_types: list[bytes] = []
            for _ in range(num_block_types):
                value, p = _sized_string(data, p, 4096)
                value.decode("ascii")
                block_types.append(value)
            if not any(t.startswith((b"Ni", b"BS", b"bhk")) for t in block_types):
                raise NifPathError("Invalid block type table")

            indices: list[int] = []
            for _ in range(num_blocks):
                index, p = _u16(data, p)
                if index >= num_block_types:
                    raise NifPathError("Invalid block type index")
                indices.append(index)

            block_sizes_offset = p
            sizes: list[int] = []
            for _ in range(num_blocks):
                size, p = _u32(data, p)
                sizes.append(size)

            num_strings, p = _u32(data, p)
            _, p = _u32(data, p)
            if num_strings > 2_000_000:
                raise NifPathError("Invalid string count")
            for _ in range(num_strings):
                _, p = _sized_string(data, p)

            num_groups, p = _u32(data, p)
            if num_groups > num_blocks:
                raise NifPathError("Invalid group count")
            for _ in range(num_groups):
                _, p = _u32(data, p)

            if p + sum(sizes) > len(data):
                raise NifPathError("Truncated NIF block data")
            return _NifLayout(block_types, indices, sizes, block_sizes_offset, p)
        except (NifPathError, UnicodeDecodeError, struct.error):
            continue
    raise NifPathError("Unsupported or malformed NIF header")


def _update_texture_set_block(block: bytes, direction: str) -> tuple[bytes, int]:
    """Rewrite paths in one BSShaderTextureSet block."""
    count, pos = _u32(block, 0)
    if count > 256:
        raise NifPathError("Invalid BSShaderTextureSet entry count")
    updated_values: list[bytes] = []
    changed = 0
    for _ in range(count):
        value, pos = _sized_string(block, pos)
        updated = _updated_texture_path(value, direction)
        changed += int(updated != value)
        updated_values.append(updated)
    if pos != len(block):
        # Preserve any future-format trailing fields rather than discarding them.
        trailing = block[pos:]
    else:
        trailing = b""
    if changed == 0:
        return block, 0
    rebuilt = bytearray(struct.pack("<I", count))
    for value in updated_values:
        rebuilt += struct.pack("<I", len(value))
        rebuilt += value
    rebuilt += trailing
    return bytes(rebuilt), changed


def _decode_nif_text(raw: bytes) -> tuple[str, str]:
    """Decode NIF strings without losing their original on-disk encoding."""
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        # Legacy Skyrim exporters often use Windows-1252. Preserve that
        # encoding when rewriting the string table rather than silently
        # converting the entire string to UTF-8.
        return raw.decode("cp1252"), "cp1252"


def _updated_texture_path(raw: bytes, direction: str) -> bytes:
    text, encoding = _decode_nif_text(raw)

    normalized = text.replace("/", "\\")
    lower = normalized.lower()
    if not lower.startswith("textures\\"):
        return raw
    # Limit changes to actual texture-looking strings.
    if not lower.endswith((".dds", ".tga", ".png", ".bmp", ".jpg", ".jpeg")):
        return raw

    if direction == "add_pbr":
        if lower.startswith("textures\\pbr\\"):
            updated = normalized
        else:
            updated = "textures\\pbr\\" + normalized[len("textures\\"):]
    elif direction == "remove_pbr":
        if lower.startswith("textures\\pbr\\"):
            updated = "textures\\" + normalized[len("textures\\pbr\\"):]
        else:
            updated = normalized
    elif direction == "copy_only":
        updated = normalized
    else:
        raise ValueError(f"Unknown NIF path direction: {direction}")

    return raw if updated == text else updated.encode(encoding)



def _decode_nif_texture_path(raw: bytes) -> str:
    """Decode and normalize one texture reference from a NIF shader set."""
    text, _encoding = _decode_nif_text(raw)
    text = text.replace("/", "\\").strip().lstrip("\\")
    lower = text.lower()
    if lower.startswith("textures\\pbr\\"):
        text = text[len("textures\\pbr\\"):]
    elif lower.startswith("textures\\"):
        text = text[len("textures\\"):]
    return text


def _read_texture_set_block(block: bytes) -> list[str]:
    """Read texture paths from one BSShaderTextureSet block without modifying it."""
    count, pos = _u32(block, 0)
    if count > 256:
        raise NifPathError("Invalid BSShaderTextureSet entry count")

    values: list[str] = []
    for _ in range(count):
        value, pos = _sized_string(block, pos)
        values.append(_decode_nif_texture_path(value))
    return values


def nif_diffuse_normal_pairs(path: Path | str) -> list[tuple[str, str]]:
    """Return diffuse -> normal pairs explicitly authored in a Skyrim NIF.

    Skyrim BSShaderTextureSet slot 0 is the diffuse/albedo reference and slot 1
    is the normal/gloss reference. Paths are returned relative to ``textures``
    with any leading ``pbr`` folder removed so they match the JSON lookup keys.
    """
    path = Path(path)
    data = path.read_bytes()
    layout = _parse_layout(data)

    pairs: list[tuple[str, str]] = []
    offset = layout.blocks_start
    for type_index, size in zip(layout.block_type_indices, layout.block_sizes):
        block = data[offset:offset + size]
        offset += size
        if layout.block_types[type_index] != b"BSShaderTextureSet":
            continue
        values = _read_texture_set_block(block)
        if len(values) < 2:
            continue
        diffuse = values[0].strip()
        normal = values[1].strip()
        if not diffuse or not normal:
            continue
        if not diffuse.lower().endswith((".dds", ".png", ".tga", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")):
            continue
        if not normal.lower().endswith((".dds", ".png", ".tga", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")):
            continue
        pairs.append((diffuse, normal))
    return pairs


def scan_mod_nif_texture_relationships(mod_root: Path | str) -> tuple[dict[str, str], dict[str, int]]:
    """Build unambiguous diffuse -> normal mappings from meshes included in a mod.

    A mapping is emitted only when every included NIF that references a diffuse
    agrees on the same normal. Conflicting relationships are intentionally left
    unresolved so the JSON generator can continue to its existing TSV/manual
    fallback logic rather than guessing.
    """
    root = Path(mod_root).resolve()
    stats = {"nifs": 0, "pairs": 0, "mappings": 0, "conflicts": 0, "errors": 0}

    meshes_root = None
    try:
        for child in root.iterdir():
            if child.is_dir() and child.name.lower() == "meshes":
                meshes_root = child
                break
    except OSError:
        return {}, stats

    if meshes_root is None:
        return {}, stats

    # Vote once per NIF for each distinct material pairing. Repeated shader
    # blocks in one mesh must not outweigh agreement across independent meshes.
    votes: dict[str, dict[str, int]] = {}
    display_normals: dict[tuple[str, str], str] = {}
    for nif_path in meshes_root.rglob("*"):
        if not nif_path.is_file() or nif_path.suffix.lower() != ".nif":
            continue
        stats["nifs"] += 1
        try:
            pairs = nif_diffuse_normal_pairs(nif_path)
        except Exception:
            stats["errors"] += 1
            continue
        unique_pairs = set()
        for diffuse, normal in pairs:
            diffuse_key = diffuse.replace("/", "\\").lower()
            normal_key = normal.replace("/", "\\").lower()
            unique_pairs.add((diffuse_key, normal_key))
            display_normals[(diffuse_key, normal_key)] = normal.replace("/", "\\")
            stats["pairs"] += 1
        for diffuse_key, normal_key in unique_pairs:
            bucket = votes.setdefault(diffuse_key, {})
            bucket[normal_key] = bucket.get(normal_key, 0) + 1

    mapping: dict[str, str] = {}
    for diffuse_key, candidates in votes.items():
        ranked = sorted(candidates.items(), key=lambda item: (-item[1], item[0]))
        if len(ranked) == 1:
            chosen = ranked[0][0]
        else:
            stats["conflicts"] += 1
            winner, count = ranked[0]
            runner_up_count = ranked[1][1]
            # A single outlier shader in a mesh must not invalidate an otherwise
            # well-supported shared normal. Require agreement across >=3 NIFs
            # and at least 3:1 evidence. Never resolve ties by filename.
            if count >= 3 and count >= 3 * runner_up_count:
                chosen = winner
                print(f"NIF NORMAL CONFLICT (majority resolved): {diffuse_key}: "
                      f"{winner} ({count} meshes) vs {ranked[1][0]} "
                      f"({runner_up_count} meshes)", flush=True)
            else:
                print(f"NIF NORMAL CONFLICT (unresolved): {diffuse_key}: "
                      + ", ".join(f"{name} ({n} meshes)" for name, n in ranked), flush=True)
                continue
        mapping[diffuse_key] = display_normals[(diffuse_key, chosen)]

    stats["mappings"] = len(mapping)
    return mapping, stats

def update_nif_file(path: Path, direction: str) -> int:
    data = path.read_bytes()
    layout = _parse_layout(data)

    blocks: list[bytes] = []
    changed = 0
    offset = layout.blocks_start
    for type_index, size in zip(layout.block_type_indices, layout.block_sizes):
        block = data[offset:offset + size]
        offset += size
        if layout.block_types[type_index] == b"BSShaderTextureSet":
            block, block_changed = _update_texture_set_block(block, direction)
            changed += block_changed
        blocks.append(block)

    if changed == 0:
        return 0

    rebuilt = bytearray(data[:layout.blocks_start])
    for index, block in enumerate(blocks):
        struct.pack_into("<I", rebuilt, layout.block_sizes_offset + index * 4, len(block))
    for block in blocks:
        rebuilt += block
    rebuilt += data[offset:]

    # Validate the rebuilt tables and block boundaries before replacing the file.
    _parse_layout(bytes(rebuilt))

    with tempfile.NamedTemporaryFile("wb", delete=False, dir=str(path.parent), suffix=".nif.tmp") as handle:
        temp_path = Path(handle.name)
        handle.write(rebuilt)
    try:
        temp_path.replace(path)
    finally:
        temp_path.unlink(missing_ok=True)
    return changed


def process_nif_paths(source_root: Path | str, output_root: Path | str, direction: str) -> NifPathResult:
    source_root = Path(source_root).resolve()
    output_root = Path(output_root).resolve()
    source_meshes = source_root / "meshes"
    output_meshes = output_root / "meshes"
    result = NifPathResult()

    print("", flush=True)
    print("=== NIF Texture Path Update ===", flush=True)

    if not source_meshes.is_dir():
        print("No meshes folder found; NIF path update ignored.", flush=True)
        return result

    if source_meshes != output_meshes:
        shutil.copytree(source_meshes, output_meshes, dirs_exist_ok=True, copy_function=shutil.copy2)

    all_mesh_files = [p for p in output_meshes.rglob("*") if p.is_file()]
    result.meshes_copied = len(all_mesh_files)

    if direction == "copy_only":
        print(f"Meshes copied: {result.meshes_copied}", flush=True)
        print("Texture path changes are not required for this output mode.", flush=True)
        return result

    for nif_path in output_meshes.rglob("*.nif"):
        result.nifs_scanned += 1
        try:
            changed = update_nif_file(nif_path, direction)
            if changed:
                result.nifs_modified += 1
                result.texture_paths_changed += changed
            else:
                result.nifs_unchanged += 1
        except Exception as exc:
            result.errors += 1
            print(f"  NIF skipped: {nif_path.relative_to(output_root)} - {exc}", flush=True)

    print(f"Meshes copied: {result.meshes_copied}", flush=True)
    print(f"NIFs scanned: {result.nifs_scanned}", flush=True)
    print(f"NIFs modified: {result.nifs_modified}", flush=True)
    print(f"Texture references changed: {result.texture_paths_changed}", flush=True)
    print(f"NIFs unchanged: {result.nifs_unchanged}", flush=True)
    print(f"Errors: {result.errors}", flush=True)
    return result
