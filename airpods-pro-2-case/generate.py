"""Schutzhülle für das AirPods Pro 2 Ladecase (USB-C / MagSafe) – zweiteilig.

Erzeugt STL-Dateien:
  hülle_unterteil.stl  – Sleeve für das Case-Unterteil (Öffnung nach oben drucken)
  hülle_deckel.stl     – Sleeve für den Deckel (Öffnung nach unten, also gedreht drucken)
  referenz_case.stl    – vereinfachtes Referenzmodell des Original-Cases (zum Prüfen)

Koordinaten: X = Breite, Y = Tiefe (−Y = Vorderseite mit LED), Z = Höhe (Z=0 = Unterseite mit USB-C).
Alle Maße in mm.
"""
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, JoinType

Q = 96  # Segmente pro Kreis

# ---------------- Original-Case (Apple-Angabe: 45,2 × 60,6 × 21,7 mm) ----------------
W, D, H = 60.6, 21.7, 45.2
R_FRONT = 11.0      # Eckenradius in der Frontansicht (X/Z)
R_TOP = 9.5         # Eckenradius in der Draufsicht (X/Y)
SPLIT_Z = 31.0      # Höhe der Deckelfuge über der Unterseite

# ---------------- Hülle ----------------
WALL = 1.6          # Wandstärke
CLEAR = 0.20        # Spiel pro Seite (TPU: 0.1–0.2, PLA/PETG: 0.25–0.3)
SEAM_GAP = 0.6      # Spalt zwischen Ober- und Unterteil der Hülle
HINGE_W, HINGE_H = 34.0, 3.5   # Aussparung Scharnier hinten (Breite, ± Höhe um die Fuge)
USB_W, USB_H = 13.0, 7.5       # USB-C-Ausschnitt unten
SPEAKER = True                 # Lautsprecher-Schlitze unten
LANYARD_Z, LANYARD_W, LANYARD_H = 6.5, 9.0, 4.0  # Öse für Trageband, rechte Seite
LED_Z, LED_D = 22.0, 3.0       # Status-LED vorne
CARABINER = True               # Öse für Karabiner links am Unterteil


def rrect(w, h, r):
    r = min(r, w / 2 - 0.01, h / 2 - 0.01)
    return CrossSection.square((w - 2 * r, h - 2 * r), center=True).offset(r, JoinType.Round, quality=Q)


def case_shape(grow):
    """Approximation des Case-Körpers, um 'grow' nach allen Seiten vergrößert."""
    w, d, h = W + 2 * grow, D + 2 * grow, H + 2 * grow
    big = 200
    # Frontprofil (X/Z), extrudiert entlang Y
    front = Manifold.extrude(rrect(w, h, R_FRONT + grow), big).translate((0, 0, -big / 2))
    front = front.rotate((90, 0, 0)).translate((0, 0, H / 2))
    # Draufsicht (X/Y), extrudiert entlang Z
    top = Manifold.extrude(rrect(w, d, R_TOP + grow), big).translate((0, 0, H / 2 - big / 2))
    return front ^ top


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def build():
    outer = case_shape(CLEAR + WALL)
    inner = case_shape(CLEAR)
    shell = outer - inner

    big = 100
    cut = Manifold()
    # USB-C unten
    cut += Manifold.extrude(rrect(USB_W, USB_H, USB_H / 2), 20).translate((0, 0, -10))
    # Lautsprecher-Schlitze unten links/rechts vom USB-C
    if SPEAKER:
        for sx in (-15.0, 15.0):
            cut += Manifold.extrude(rrect(9.0, 2.6, 1.3), 20).translate((sx, 0, -10))
    # Trageband-Öse rechte Seite
    cut += Manifold.extrude(rrect(LANYARD_H, LANYARD_W, LANYARD_H / 2), 20) \
        .translate((0, 0, -10)).rotate((0, 90, 0)).translate((W / 2, 0, LANYARD_Z))
    # LED vorne
    cut += Manifold.cylinder(20, LED_D / 2, quality=Q).translate((0, 0, -10)) \
        .rotate((90, 0, 0)).translate((0, -D / 2, LED_Z))
    # Scharnier hinten
    cut += box(-HINGE_W / 2, HINGE_W / 2, 0, big, SPLIT_Z - HINGE_H, SPLIT_Z + HINGE_H)

    shell = shell - cut

    bottom = shell ^ box(-big, big, -big, big, -big, SPLIT_Z - SEAM_GAP / 2)
    lid = shell ^ box(-big, big, -big, big, SPLIT_Z + SEAM_GAP / 2, big)

    if CARABINER:
        # Öse für Karabiner/Schlüsselring an der linken Seite des Unterteils.
        # Profil in der X/Z-Ebene mit 45°-Schräge unten -> stützfrei druckbar.
        x_wall = -(W / 2 + CLEAR + WALL)
        zc, r_out, r_in, t = 17.0, 5.0, 2.6, 5.0
        xc = x_wall - 4.0
        prof = (CrossSection.circle(r_out, Q).translate((xc, zc))
                + CrossSection.square((1.0, 2 * r_out + 6.0)).translate((x_wall + 0.5, zc - r_out - 6.0))).hull()
        prof = prof - CrossSection.circle(r_in, Q).translate((xc, zc))
        lug = Manifold.extrude(prof, t).translate((0, 0, -t / 2)).rotate((90, 0, 0))
        bottom = bottom + (lug - case_shape(CLEAR))

    return bottom, lid, case_shape(0)


def to_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                           faces=np.asarray(mesh.tri_verts), process=True)


if __name__ == "__main__":
    bottom, lid, ref = build()
    # Druckorientierung: Unterteil auf der Bodenfläche, Deckel umgedreht auf seiner Oberseite
    b = to_trimesh(bottom)
    b.apply_translation((0, 0, -b.bounds[0][2]))
    l = to_trimesh(lid)
    l.apply_transform(trimesh.transformations.rotation_matrix(np.pi, (1, 0, 0)))
    l.apply_translation((0, 0, -l.bounds[0][2]))
    r = to_trimesh(ref)
    for name, m in (("hülle_unterteil.stl", b), ("hülle_deckel.stl", l), ("referenz_case.stl", r)):
        m.export(name)
        ext = m.bounds[1] - m.bounds[0]
        print(f"{name}: watertight={m.is_watertight}  {ext[0]:.1f} × {ext[1]:.1f} × {ext[2]:.1f} mm  "
              f"Volumen {m.volume / 1000:.1f} cm³")
