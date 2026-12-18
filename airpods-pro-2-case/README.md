# Schutzhülle für das AirPods Pro 2 Ladecase

Zweiteilige, 3D-druckbare Hülle für das **AirPods Pro 2** Ladecase (USB-C bzw. Lightning/MagSafe;
Außenmaße des Cases laut Apple: 45,2 × 60,6 × 21,7 mm).

![Vorschau](vorschau.png)

## Dateien

| Datei | Inhalt |
|---|---|
| `hülle_unterteil.stl` | Sleeve für das Case-Unterteil – mit Öffnung nach oben drucken |
| `hülle_deckel.stl` | Sleeve für den Deckel – liegt schon in Druckorientierung (Öffnung nach unten) |
| `referenz_case.stl` | Vereinfachtes Modell des Original-Cases zum Prüfen der Passform |
| `generate.py` | Parametrischer Generator (alle Maße oben im Skript) |
| `render_preview.py` | Einfache Vorschau mit matplotlib |

## Merkmale

- Wandstärke 1,6 mm, 0,2 mm Spiel pro Seite
- Ausschnitte: USB-C und Lautsprecher (unten), Trageband-Öse (rechts), Status-LED (vorne)
- Aussparung am Scharnier hinten, damit sich der Deckel frei öffnen lässt
- Öse für Karabiner/Schlüsselring links (stützfrei druckbar dank 45°-Schräge)
- Kabelloses Laden (Qi/MagSafe) funktioniert durch 1,6 mm Kunststoff

## Druckempfehlung

- **Material:** TPU (95A) ideal – die Hülle wird einfach aufgezogen. Bei PLA/PETG `CLEAR` auf 0,25–0,3 erhöhen.
- Schichthöhe 0,2 mm, 3 Perimeter, keine Stützen nötig (der USB-C-Ausschnitt im Boden wird überbrückt bzw. ist offen).
- Beide Teile auf das Case schieben; die Teile werden *nicht* verklebt – Deckel-Sleeve gehört auf den Deckel, Unterteil-Sleeve auf den Korpus.
  Bei PLA ggf. mit einem Tropfen Sekundenkleber oder doppelseitigem Klebeband innen fixieren.

## Anpassen

```bash
pip install manifold3d trimesh numpy
python3 generate.py
```

Wichtige Parameter in `generate.py`: `WALL`, `CLEAR`, `SPLIT_Z` (Höhe der Deckelfuge),
`CARABINER`, `SPEAKER`, Position/Größe von USB-C, LED und Trageband-Öse.

> Die Form des Cases ist aus den offiziellen Außenmaßen angenähert (Radien geschätzt).
> Am besten zuerst einen Probedruck machen und bei Bedarf `CLEAR`, `R_FRONT` oder `R_TOP` nachjustieren.
