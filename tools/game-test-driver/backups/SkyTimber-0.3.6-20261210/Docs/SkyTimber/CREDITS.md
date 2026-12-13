# SkyTimber — credits and distribution notes

Project code: GPL-3.0, as supplied in the repository LICENSE. Publish corresponding source with the binary. Keep third-party notices and any applicable exceptions.

| Component | Credit / source | License in the vendored source |
| --- | --- | --- |
| SKSE64 | [SKSE Team](https://skse.silverlock.org/) | Separate installation; no SKSE runtime is bundled |
| CommonLibSSE-NG | CommonLibSSE / NG contributors | MIT |
| nifly | [ousnius](https://github.com/ousnius/nifly) | GPL-3.0 |
| Precision API | [ersh](https://github.com/ersh1/Precision) | Keep LICENSE and EXCEPTIONS supplied with API |
| SKSE Menu Framework header | [SkyrimThiago / QTR-Modding](https://www.nexusmods.com/skyrimspecialedition/mods/120352) | LGPL-2.1 text supplied with header |
| SkyPrompt API | [Quantumyilmaz / QTR-Modding](https://github.com/QTR-Modding/SkyPromptAPI) | MIT |
| spdlog | Gabi Melman and contributors | MIT |
| rapidcsv | Kristofer Berggren and contributors | BSD-3-Clause |
| earcut.hpp | Mapbox and contributors | ISC |
| QuickHull | [Antti Kuukka](https://github.com/akuukka/quickhull) | Public domain, as declared in the upstream source and README; statically linked |
| MinHook / HDE | [Tsuda Kageyu and bundled decoder authors](https://github.com/TsudaKageyu/minhook) | BSD notices in external/minhook/LICENSE.txt; statically linked |

## Audio

Fall-start recording: **timber tree falling 1**, **matt_beer**. Original [Freesound sound 515313](https://freesound.org/people/matt_beer/sounds/515313/) identifies the recording and CC0 dedication. The user-supplied MP3 was identified as [Pixabay sound 40384](https://pixabay.com/sound-effects/nature-timber-tree-falling-1-40384/), uploaded by freesound_community and crediting matt_beer. The Pixabay listing specifies its [Content License](https://pixabay.com/service/license-summary/).

The mod uses a converted mono PCM WAV, not a re-upload of the original audio download as a separate sound pack. Source filename, hashes and conversion details are recorded in assets/fall-audio-provenance.json. Original Freesound WAV bytes were not downloaded or compared with the user-supplied MP3.

Starting with the 0.2.12 candidate, chopping, breaking, landing and the shorter fall-start cues are local edits of that same recording. Processing parameters and hashes are in assets/wood-audio-provenance.json; the original WAV and its receipt remain unchanged. Bethesda audio and original tree meshes are not included in the distribution.

The final 0.2.12 candidate replaces the temporary chopping edits with eight excerpts from **Chopping a tree with hatchet in a forest (close up)** by **CaganCelik (Freesound)**, distributed by [freesound_community on Pixabay](https://pixabay.com/sound-effects/film-special-effects-chopping-a-tree-with-hatchet-in-a-forest-close-up-68478/), and four **giant axe strike hitting solid wood** recordings by **Yodguard**: [1](https://pixabay.com/sound-effects/giant-axe-strike-hitting-solid-wood-1-450249/), [2](https://pixabay.com/sound-effects/giant-axe-strike-hitting-solid-wood-2-450250/), [3](https://pixabay.com/sound-effects/giant-axe-strike-hitting-solid-wood-3-450247/), [4](https://pixabay.com/sound-effects/giant-axe-strike-hitting-solid-wood-4-450248/). These listings identify the [Pixabay Content License](https://pixabay.com/service/license-summary/); Yodguard's four tracks are labelled AI generated. They are integrated gameplay effects, not a standalone sound library. Raw downloaded MP3s are excluded from archives. See assets/chop-audio-provenance.json for hashes, excerpts and processing. These audio assets retain their own licence rather than the source-code licence.

## Texture and UI

End-grain diffuse texture: created using the built-in image-generation tool, then converted to DDS. The flat normal map is generated technical data. See assets/PROVENANCE.json. Do not claim hand-painted authorship for this texture.

SkyTimber provides its own SkyPrompt theme configuration and English/Russian action strings. SkyPrompt, ImGui Icons, SKSE Menu Framework and their fonts/runtime files must be installed separately. Integrations with Grab And Throw and Woodcutting Tweaks do not redistribute those mods.

0.2.15 remasters these same licensed recordings locally with parallel compression and peak limiting. No new generated audio or third-party runtime is bundled. Object Impact Framework (arachnocid and contributors) remains an optional separate dependency; the bundled Hit JSON uses its documented PlaySound effects.

In 0.2.16 the twelve active axe effects all use distinct natural CaganCelik contacts. The earlier Yodguard AI heavy takes are no longer in the gameplay sound pool. Approved falling/landing/breaking effects remain local matt_beer edits.

Generated-reference startup visibility: thanks to RavenKZPTC (Wildfire author) for the BSFadeNode currentFade example, shared in the user-provided discussion.

0.2.20 retires SkyTimber's OIF sound rules and adds six fall-start edits of the same matt_beer recording. These preserve wood transients with downward expansion instead of upward compression of background rustling. Approved CaganCelik axe edits and the source recording are unchanged.

Brushwood: original procedural forked branch geometry generated by SkyTimberMeshTool (source included). References the base-game pine bark diffuse/normal textures, which are not redistributed.
