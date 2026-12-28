import sys, numpy as np
from PIL import Image
from pathlib import Path
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
target = np.array([150, 66, 32], float)  # copper/ginger mean
for p in sorted(src.glob('*.png')):
    a = np.asarray(Image.open(p).convert('RGBA')).astype(float)
    L = a[..., :3] @ [0.299, 0.587, 0.114]
    vis = a[..., 3] > 40
    m = L[vis].mean() if vis.any() else L.mean()
    rgb = np.clip((L / m)[..., None] * target, 0, 255)
    out = np.dstack([rgb, a[..., 3]]).astype(np.uint8)
    Image.fromarray(out, 'RGBA').save(dst / p.name)
    print(p.name, 'mean L', round(m, 1), 'out mean', rgb[vis].mean(0).round(1))
