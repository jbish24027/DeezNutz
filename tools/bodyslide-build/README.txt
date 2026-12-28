bodyslide-build (30 Oct 2026) - builds BodySlide sets WITHOUT the BodySlide window.
Preset = "- Zeroed Sliders -" (each slider at the set's own small/big defaults; _0 = small, _1 = big), BuildMorphs on.
bsbuild.py  : reads .osp/.osd/.nif, patches vertex positions inside NiSkinPartition, appends BODYTRI, writes .tri
nifbin.py   : minimal NIF (SSE, BS 100) block locator
tri.py      : .tri reader (for checks)
run_all.py  : builds every set of the two Reborn packs into bsb/out_3ba and out_himbo (edit JOBS for other packs)
verify_all.py: re-opens every output with PyNifly and checks shapes/triangles/bones/extra data/tri indices
inst_bsout.py: copies outputs into new MO2 mod folders for ONE profile (edit PROFILE in inst.py)
Checked against a mesh BodySlide built itself (Sons v2.0 Whiterun ArmorF): positions identical, .tri within 0.0001.
Normals/tangents are NOT recalculated (BodySlide recalculates on moved shapes; here moves are <= 1.4 units).
Not handled: UV sliders (uv="true", skipped - all at 0), zap sliders, non-local slider data, presets other than defaults.
