---
name: tri-morph-multiplier-lever
description: "FRTRI003 .tri layout solved, and the per-morph multiplier float is a 4-byte surgical strength lever"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 6dd34dd2-a4d9-48b7-8c2e-9d18ad31e372
  modified: 2026-08-28T15:15:36.196Z
---

Skyrim expression `.tri` files (magic `FRTRI003`) can be retuned surgically. Each morph
carries **one float multiplier**, and the real vertex delta is `int16_value * multiplier`.
The int16 range is already saturated in every morph (max component is always 32766-32767,
so multiplier == maxDelta/32767), which means **the multiplier is the only in-file amplitude
control** and scaling it is lossless — no requantisation.

Exact layout (verified byte-exact on 178+ files; my first two attempts got it wrong):

    [0]    magic "FRTRI003" (8 bytes)
    [8]    14 x uint32 = numVerts, numTris, numQuads, u3, u4, numUV, flags,
           numMorphs, numModifiers, numModVerts, then 4 zeros   -> header is 64 bytes
    [64]   vertices          numVerts * 3 * float32   (12 B/vert)
           triangle VERTEX indices  numTris * 3 * uint32   (12 B/tri)
           UVs               numUV * 2 * float32      (8 B/uv)
           triangle UV indices      numTris * 3 * uint32   (12 B/tri)   <-- the easy one to miss
           morph table
    per morph: uint32 nameLength (INCLUDES the trailing NUL), name bytes,
               float32 multiplier, then numVerts * 3 * int16 deltas

    size = 64 + 12*V + 24*T + 8*U + sum(4 + len(name) + 1 + 4 + 6*V)

Two traps that broke my early parses: triangles cost **24** bytes not 12 (two separate
index blocks, and `numUV` can differ from `numVerts` — EFA's head is 918 UV vs 996 verts),
and the name length counts the NUL.

**Morphs are NAMED, and the engine looks them up by name, not index.** Order differs wildly
between files that all work in game (`Aah` is index 16 in vanilla/EFA but index 0 in UBE),
so a replacement `.tri` only needs matching names, not matching order.

Proof the multiplier lever works in game: the shipped mod `Ultimate Body Enhancer - No
Combat Expressions` is nothing but this — geometry byte-identical to base UBE, with
`CombatAnger` multiplier set to exactly 0.0 and `CombatShout` to exactly 0.35x.

Round-trip is byte-exact, so an edit is genuinely 4 bytes per morph with everything else
copied verbatim. Always verify afterwards that every changed byte falls inside a multiplier
float. Scratch parsers live under the session scratchpad; see [[ube-expression-strength-fix]]
for the applied case.

Caveat: scaling a zero is still zero. Morphs with no delta data cannot be revived this way —
they need real geometry work.
