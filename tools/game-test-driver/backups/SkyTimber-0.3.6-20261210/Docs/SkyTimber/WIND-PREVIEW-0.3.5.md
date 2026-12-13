# SkyTimber 0.3.5 — Wind Preview

Optional storm damage is disabled by default. In SKSE Menu Framework, open SkyTimber → World events and enable Wind can break trees. The default minimum is 0.90, reference exposure is 30 seconds, and the pause after a direct wind break is 75 seconds. For a quicker test, lower the exposure to 10 seconds and use a known sustained strong wind outdoors.

Every nearby eligible tree has estimated structural HP. A thicker trunk has more HP, while a taller trunk of the same thickness has less wind resistance. The size estimate comes from object bounds. Axe hits reduce remaining HP, and charred trees detected through the existing Wildfire integration retain 45% of the otherwise calculated HP. A healthy 100 HP tree at exactly 0.90 needs approximately 30 seconds; lower HP needs less, with an absolute minimum of 10 seconds of accumulated load at the threshold. Stronger wind builds load faster. Below the threshold, load gradually fades. The weakest eligible tree that has reached its breaking load is picked, with a deterministic tie break.

Reads live Skyrim wind, including the wind written by Dynamic Wind Framework. Dynamic Wind is optional. Wind angle guides the existing broken-tree felling path. Its source is documented at https://github.com/RavenKZP/Dynamic-Wind/blob/bd2d18fd0a34e1c8b47621bb41389f4249d3d24d/include/WindManager.h#L37-L73.

SkyTimber samples loaded exterior trees within 1,500 units, up to 32 once per second during strong wind. Quest and persistent references are excluded from autonomous wind felling. The transient load is not saved. Pauses and loading clear wind exposure. Existing regrowth and cleanup apply. The pause governs direct wind breaks; existing tree collision rules still apply separately.

INI keys in [Tree]: WindFelling=0, WindThreshold=0.90, WindExposureSeconds=30, WindCooldownSeconds=75. You can preserve your existing INI; defaults apply to missing keys. This FOMOD includes the corrected Wrye Bash plugin and VR Interaction Hotfix 2. Retain the previous plugin type when upgrading and disable older standalone VR DLL hotfixes so they cannot override the preview DLL.

Native Skyrim/VR gameplay is not verified in this preview. Check for “Wind felling:” in SkyTimber.log to see the chosen tree, wind strength, remaining HP and direction.
