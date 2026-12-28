"""render 3BA original vs UBE conversion, rig/proxy shapes hidden. usage: render_cmp.py out.png nif1 [nif2 ...]"""
import sys, os, re
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\cnf-convert")
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts")
import bslib as B
from smpkit import core as C
import render as R

PROXY = re.compile(r'^([A-Z]{3} [A-Z]|SoS |VirtualGround)')


def main(png, nifs):
    fig, axes = plt.subplots(len(nifs), 3, figsize=(9, 5 * len(nifs)), squeeze=False)
    for r, f in enumerate(nifs):
        nif, sh = C.load(f); C.to_world(sh)
        shapes = [(s.pos, np.array(s.tris)) for s in sh if len(s.tris) and not PROXY.match(s.name)]
        for ci, yaw in enumerate((0.0, np.pi / 2, np.pi)):
            R.draw(axes[r][ci], shapes, yaw)
        axes[r][0].set_title(f.split('scratchpad')[-1][-70:], fontsize=7, loc='left')
    fig.tight_layout(); fig.savefig(png, dpi=100)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
