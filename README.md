# DigiBoy-Pocket-CAD

<p align="center"><img src="assets/social_preview.png" alt="DigiBoy-Pocket-CAD banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/DigiBoy-Pocket-CAD/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/DigiBoy-Pocket-CAD/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Retro handheld-console style parametric camera enclosure** for **ESP32-S3 + OV5640 + dual 18650 battery board**, designed completely in Python (`digiboy_pocket_case.py`) with full `STEP` & `STL` exports.

<p align="center">
  <img src="preview_front.png" alt="Front view" width="30%" />
  <img src="preview_exploded.png" alt="Exploded view" width="34%" />
  <img src="preview_back.png" alt="Back view" width="30%" />
</p>

# DigiBoy "Pocket" case: CAD starter files

A handheld-console style case for the DigiBoy camera (ESP32-S3 + OV5640, 2 x 18650 battery board).
**Nothing here has been printed yet.** Every part size is an estimate until it is measured.

## What's in here
| File | What it is |
|---|---|
| `digiboy_pocket_case.py` | The editable model. All sizes sit in one list at the top. Each one marked `# MEASURE` must be replaced with the real part size. |
| `step/DigiBoy_pocket_assembly.step` | Everything together, plus see-through blue "stand-in" blocks showing where each electronic part sits. Open it in Fusion 360, Onshape, SolidWorks or FreeCAD. |
| `step/*.step` | Each printed part on its own, for editing. |
| `stl/*.stl` | Each printed part, ready for the slicer (only print after measuring!). |
| `preview_*.png` | Pictures of the model. |

## Printed parts
1. **front_shell**: screen window, bezel recess, D-pad and B (decoration), shutter button hole, start/select and speaker slots, screen pocket, dot-board posts, camera-board rails, 4 heat-set M3 posts.
2. **back_shell**: knob hole (right side), lens-pod slot and 2 screw holes (top), charge-port slot, on/off hole and tripod insert boss (bottom), "cartridge" battery door opening (back).
3. **lens_pod**: the red eyeball on top. The lens points out the BACK (away from you, while you look at the screen). It holds the camera module behind the lens hole and is fixed with 2 x M2 screws from inside.
4. **bezel_insert**: 0.8 mm plate around the screen. Swap it for colours and logos.
5. **name_letters**: the DIGIBOY name, raised 0.6 mm on the bezel. Print the bezel face-down, letters first, and change filament colour after 0.6 mm (or use a multi-colour printer).
6. **back_door**: battery "cartridge" door, 4 x M2 screws, label recess.
7. **knob_wheel**: ribbed wheel that pushes onto the knob shaft.
8. **power_plunger**: a small pin that lets you press the battery board's on/off button through the bottom wall.

## Hardware
- 4 x M3 heat-set inserts plus 4 x M3 x 40 mm screws (body). The length depends on the final depth.
- 4 x M2 heat-set inserts plus 4 x M2 x 5 mm screws (back door).
- 2 x M2 x 6 mm screws (lens pod).
- 1 x 1/4"-20 tripod insert (optional).

## How to change sizes
Option A: edit the numbers at the top of `digiboy_pocket_case.py` and run `pip install cadquery`, then `python digiboy_pocket_case.py`. Everything rebuilds, and a **FIT CHECK** prints any part that hits another part.
Option B: open the STEP files in Fusion 360 and edit them directly, using the blue stand-in blocks as a guide.

## Layout (estimates, outside size about 90 x 146 x 46 mm)
- Front zone: screen (top centre), camera board (top left, camera socket pointing UP), dot board (right), shutter button (front right), knob board (right side wall).
- Back zone: battery board with cells, centred behind everything. It is the main reason the case is 46 mm deep.
- The camera ribbon goes from the top of the camera board, up through the slot in the top wall, into the lens pod.

## Things that must stay reachable
- The battery board's charge USB-C port and its on/off button (bottom).
- The 5 V/GND solder joints, plus the camera board's USB-C and microSD card. These are reached by opening the case (4 screws).
- **Never plug the camera board into a computer while the battery board is switched on.**

## Print settings (from the original project's guidance)
PETG or PLA, 0.2 mm layers, 3 walls, 15-20 % infill. Print the shells face-down, outside surface on the bed.

## Licence note
The upstream Figicam firmware is AppleJuiceIzy's project. This case is an original design and does not use any upstream CAD.


---

## Author & License
Authored by **Muhammad Zeeshan** · [MIT License](LICENSE)
