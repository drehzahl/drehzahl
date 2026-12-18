"""Rendert eine Vorschau (vorschau.png) der Hülle über dem Referenz-Case."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import generate as g

bottom, lid, ref = g.build()
lid_open = lid.translate((0, 0, 8))  # Deckel leicht angehoben (Explosionsansicht)
light = np.array([0.4, -0.7, 0.6]); light /= np.linalg.norm(light)


def add(ax, m, color, alpha=1.0):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]; f = np.asarray(mesh.tri_verts)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    shade = 0.35 + 0.65 * np.clip(n @ light, 0, 1)
    cols = np.clip(np.outer(shade, color), 0, 1)
    ax.add_collection3d(Poly3DCollection(tri, facecolors=np.c_[cols, np.full(len(cols), alpha)], linewidths=0))


views = [("Vorne", 20, -70), ("Hinten (Scharnier)", 20, 110), ("Unten (USB-C)", -60, -60), ("Explosion", 25, -40)]
fig = plt.figure(figsize=(14, 10))
for i, (title, elev, azim) in enumerate(views):
    ax = fig.add_subplot(2, 2, i + 1, projection="3d")
    if i == 3:
        add(ax, ref, (0.95, 0.95, 0.95))
        add(ax, bottom.translate((0, 0, -10)), (0.2, 0.45, 0.8))
        add(ax, lid.translate((0, 0, 14)), (0.2, 0.45, 0.8))
    else:
        add(ax, bottom, (0.2, 0.45, 0.8)); add(ax, lid, (0.2, 0.45, 0.8))
    ax.set_box_aspect((1, 1, 1)); lim = 40
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(22 - lim, 22 + lim)
    ax.view_init(elev, azim); ax.set_axis_off(); ax.set_title(title)
plt.tight_layout(); plt.savefig("vorschau.png", dpi=110)
print("vorschau.png geschrieben")
