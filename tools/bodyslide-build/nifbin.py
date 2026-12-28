"""Minimal SSE NIF (20.2.0.7, BS 100) block locator + vertex patch. Only what a BodySlide-style rebuild needs."""
import struct, numpy as np

def parse_header(b):
    nl = b.index(b'\n') + 1
    o = nl
    ver, = struct.unpack_from('<I', b, o); o += 4
    endian = b[o]; o += 1
    uv, nblocks = struct.unpack_from('<II', b, o); o += 8
    bsver, = struct.unpack_from('<I', b, o); o += 4
    for _ in range(3):                       # author, process script, export script (ShortStrings)
        L = b[o]; o += 1 + L
    ntypes, = struct.unpack_from('<H', b, o); o += 2
    types = []
    for _ in range(ntypes):
        L, = struct.unpack_from('<I', b, o); o += 4
        types.append(b[o:o+L].decode('latin1')); o += L
    idx = struct.unpack_from('<%dH' % nblocks, b, o); o += 2 * nblocks
    sizes = struct.unpack_from('<%dI' % nblocks, b, o); o += 4 * nblocks
    nstr, maxl = struct.unpack_from('<II', b, o); o += 8
    strings = []
    for _ in range(nstr):
        L, = struct.unpack_from('<I', b, o); o += 4
        strings.append(b[o:o+L].decode('latin1')); o += L
    ngroups, = struct.unpack_from('<I', b, o); o += 4 + 4 * ngroups
    blocks = []
    for i in range(nblocks):
        blocks.append((types[idx[i]], o, sizes[i])); o += sizes[i]
    return dict(bsver=bsver, blocks=blocks, strings=strings, data_start=blocks[0][1] if blocks else o)

def _vdesc_info(desc):
    """SSE VertexDesc (uint64): size in dwords bits0-3, offsets 4-bit fields from bit 4, attribute flags from bit 44."""
    size = (desc & 0xF) * 4
    offs = [(desc >> (4 + 4 * i)) & 0xF for i in range(5)]   # vertex, uv, uv2, normal, tangent
    flags = (desc >> 44) & 0xFFF
    return size, offs, flags

def bstri_layout(b, off, size, bsver):
    """Return (name_idx, num_verts, vert_off, vsize, pos_off_in_vertex, skin_ref, desc) for a BSTriShape block at off."""
    o = off
    name, = struct.unpack_from('<i', b, o); o += 4
    nextra, = struct.unpack_from('<I', b, o); o += 4 + 4 * nextra
    o += 4                                   # controller ref
    o += 4                                   # flags (BS>=83 uint32)
    o += 12 + 36 + 4                         # translation, rotation matrix, scale
    o += 4                                   # collision ref
    o += 16                                  # bounding sphere
    skin, shader, alpha = struct.unpack_from('<iii', b, o); o += 12
    desc, = struct.unpack_from('<Q', b, o); o += 8
    ntri, = struct.unpack_from('<H', b, o); o += 2          # BS<130: uint16 triangles
    nvert, = struct.unpack_from('<H', b, o); o += 2
    dsize, = struct.unpack_from('<I', b, o); o += 4
    vsize, offs, flags = _vdesc_info(desc)
    return dict(name=name, nverts=nvert, ntris=ntri, vert_off=o, vsize=vsize, flags=flags, skin=skin, desc=desc, dsize=dsize)

def read_positions(b, lay):
    n, vs, o = lay['nverts'], lay['vsize'], lay['vert_off']
    a = np.frombuffer(b, dtype=np.uint8, count=n * vs, offset=o).reshape(n, vs)
    return a[:, :12].copy().view('<f4').reshape(n, 3).astype(float)

def write_positions(buf, lay, pos):
    n, vs, o = lay['nverts'], lay['vsize'], lay['vert_off']
    a = np.frombuffer(buf, dtype=np.uint8, count=n * vs, offset=o).reshape(n, vs)   # buf must be a bytearray
    a[:, :12] = np.asarray(pos, '<f4').reshape(n, 3).view(np.uint8).reshape(n, 12)


def skininst_refs(b, off):
    """NiSkinInstance / BSDismemberSkinInstance -> (data ref, skin partition ref)"""
    d, p, root = struct.unpack_from('<iii', b, off)
    return d, p

def skinpart_layout(b, off):
    """NiSkinPartition (BS 100): vertex data inside the partition block (this is where skinned SSE shapes keep verts)."""
    o = off
    nblk, = struct.unpack_from('<I', b, o); o += 4
    dsize, vsize = struct.unpack_from('<II', b, o); o += 8
    desc, = struct.unpack_from('<Q', b, o); o += 8
    n = dsize // vsize if vsize else 0
    return dict(nverts=n, vsize=vsize, vert_off=o, desc=desc, dsize=dsize)
