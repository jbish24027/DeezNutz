# SkyTimber co-save (0.2.25 candidate)

SKSE owns `<save>.skse` next to `<save>.ess`. SkyTimber writes records in its
existing serialization namespace `0x53544D42`. It does not open or overwrite
ESS/SKSE files itself. Back up both files. SKSE's file-writing mechanism is not
extended with a custom atomic transaction across the pair.

`CMIT` record v1: two 32-bit checksum values, harvest followed by forest.
`HRVT` record v1: little-endian SHL1 header, version, blocked flag, count, CRC32;
entries contain original reference/base IDs, initial allowance and issued count.
`FRST` envelope record v1: little-endian SFT1 header, payload version 7,
CRC32, game day and counts. Payload versions 1–6 remain readable.
It contains a bounded asset table and source trees with stumps and pieces.
Each piece has saved reference (cleanup hint), asset index, resource-slot hint,
wood/mask, cell/world, pose/velocities, bounds/mass fraction and six HP fractions.
The runtime residency flag is intentionally omitted. Floats use IEEE binary32.
Payload v2 appends two uint32 material boundaries to every piece after its HP
fractions. Units are 1/4096 firewood; floor(end/4096)-floor(begin/4096) must equal
the piece wood count. Cuts share one boundary, preserving exact total yield.
Legacy pieces migrate to [0, wood*4096], retaining their original allowances.
HRVT and CMIT are unchanged; raw payload checksums are checked before restore.

Payload v3 appends one binary32 stem-health fraction after each piece's v2
material boundaries. Range is [0,1]; legacy pieces start at 1. Pending physics
contacts and asynchronous fractures are not serialized. Capture retains at least
0.01 health until a split commits. Older plugin builds cannot read a v3 forest
payload: to downgrade, restore the matching ESS/SKSE pair made before upgrading.

Payload v4 adds a uint32 cold-charred flag (0 or 1) after each tree's rotation
before its piece count, and after each piece's v3 stem health. Legacy flags
default false. Invalid flags reject the snapshot. This stores appearance,
not Wildfire's private fuel/heat simulation. Older DLLs cannot read v4;
restore a pre-upgrade ESS/SKSE pair when downgrading.

Payload v5 appends three uint32 values after each piece's v4 charred flag:
prepaid delivery mode (0 none, 1 firewood, 2 Tree Log), wood/log items remaining,
and charcoal remaining. Mode 0 requires zero quantities. In v5 pending plans require
a charred piece with positive original material; counts are bounded by the
material allowance (firewood) or one log/two charcoal (Tree Log). A mode remains
active with zero quantities if saving occurs during completed native delivery;
retry removes that piece without issuing those rewards again.

One uint32 rounding phase (0..9) follows all trees at the end of the v5 payload.
It remains present with an empty forest and is covered by the existing CRC and
CMIT pair. Ten charred Tree Log collections yield 7 logs and 18 charcoal at the
six-firewood recipe value. Old saves initialize phase/plans to zero/none.
The source's complete original material is reserved once before issuing a plan;
remaining items are prepaid and never reserve another allowance. Each item type
is debited before inventory callbacks, then only confirmed undelivered quantities
are restored for retry. Runtime delivery/reentry flags are not serialized.
Old DLLs cannot read v5: downgrade with a matching ESS/SKSE pair from before
the update. This does not add atomicity across the engine's ESS and SKSE writes.

Payload v6 appends four uint32 values after each piece's v5 prepaid plan:
brushwood material begin/end boundaries (1/4096 units), a six-bit claimed sector
mask, and undelivered brushwood count. Sector shares use boundary differences;
cutting a piece cannot increase its total reward. Pending brushwood is debited
before inventory callbacks, with only confirmed undelivered items restored.
Bucking waits for pending delivery. Burned pieces have every sector claimed and
zero pending brushwood. Versions 1–5 migrate using the piece length and previous
removed-sector mask; charred pieces migrate with no brushwood available.
In v6 healthy pieces may also have prepaid timber plans, with zero charcoal.
The global Tree Log rounding phase remains the final uint32. Old DLLs cannot
read v6; downgrade using a pre-upgrade ESS/SKSE pair.

A saved source whose current base differs is quarantined by spending its own
remaining HRVT allowance and skipping its forest restore. Other valid sources
remain usable. CRC/CMIT failures retain the global collection block.

Assets contain bounds, static/dynamic type, slot hint and generated NIF bytes;
the snapshot contains no external filesystem paths. Native dynamic shapes are
never shared by reusing a cached path. Identical bytes may be stored once in
the co-save, while each restored dynamic instance receives its own fresh path.

Decode stages every record, checks versions, lengths, CRCs, object counts,
duplicates and numeric ranges, resolves form IDs, and checks CMIT before
publishing a restore queue. Incomplete/unsupported data blocks collection.
Native mesh validation precedes assigning a newly materialized model to a form.
Lazy restore uses the attached cell matching each object's saved world/position.

After `currentGameDay - felledGameDay >= 5`, pieces are removed. New snapshots
contain the stump and no unused dynamic assets. Existing older snapshots are
immutable. Detached, carried and re-cut pieces inherit the source tree age.
At ten elapsed game days, a resolved/authenticated original is restored at its
saved pose. Only confirmed restoration retires the journal and refreshes that
source's harvest budget. Unresolved/protected sources and hot Wildfire effects
defer restoration. Earlier saves retain their own forest and felling dates.

Legacy CUTS/TEST records remain for cleaning native references saved by the
engine. They are not the forest identity. Old temporary IDs are discarded after
cleanup. No runtime pointers or resource handles are serialized.

Candidate only: native save/load, cell lifecycle and failure paths remain
unverified in Skyrim. Missing co-save detection and finite model resources are
documented in REVIEW-0.2.2.ru.md.

Payload v7 appends a uint32 recipient FormID after each piece's four v6 brushwood fields. Zero means the player; a nonzero value binds prepaid wood/coal and pending brushwood to the harvesting NPC. SKSE remaps it on load. An unresolved nonzero recipient becomes an invalid sentinel, never a player reward. Legacy v1-v6 pieces default to the player. Versions before 0.2.25 cannot read v7: downgrade using a matching ESS/SKSE pair from before upgrading.

SkyTimberNPC uses its own namespace 0x534E5043. Marker cleanup record 0x4D524B52 v1 remains bounded to eight 24-byte hints. Cargo record 0x4352474F v1 is a uint32 count plus up to 256 (actor, base, item, count) entries, all uint32. Duplicate keys, wrong sizes, invalid IDs and counts over 1,000,000 are rejected. IDs resolve through SKSE. A storage transfer debits tracked cargo before native callbacks and refunds only quantities still in the worker. Running jobs and external settlement bindings are not serialized.
