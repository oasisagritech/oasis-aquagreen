# AquaGreen: 3D-printable parts

Overhead camera arm and bench clamp. Carries a webcam on its 1/4 inch thread above the measurement tray. The 20 mm mast is bought tube.

**Status:** CAD available: drafted in OpenSCAD and rendered to STL. Not sliced, printed or fit-checked.

Source: `aquagreen.scad` (OpenSCAD 2021.01 or later). Board and sensor sizes are nominal: measure yours and edit the source before printing.

| File | Size X × Y × Z (mm) | Solid volume, before (cm³) | Revision 3 (cm³) | Saved |
|---|---|---|---|---|
| `stl/mast-foot.stl` | 70 × 60 × 40 | 46.8 | 34.7 | 26% |
| `stl/camera-arm.stl` | 184 × 28 × 22 | 30.2 | 25.2 | 16% |
| **All** | | 77.0 | 60.0 | 22% |

**Revision 3 (2026-12-18):** the mast foot keeps its outline and flat bed face, but its plate has pockets in the top (4 mm floor) with ribs from the mast boss to the corners and the screw bosses, and the mast boss tapers from 32 to 27 mm. The camera arm uses the shared library revision 3 clamp (rounded tab) and its bar has rounded ends, a bed chamfer and four lightening slots between the camera holes and the clamp. The 20.4 mm mast bore, set-screw hole, bench-screw holes, clamp bore and screw, and the four 1/4 inch camera holes are unchanged (checked by `parts_check.json` with `tools/parts_check/parts_check.py` from the website repo). Volumes are solid volumes; actual filament depends on infill.

## Printing

- Stage 1, bench and demo: PLA+, indoors only. It softens at about 55–60 °C: never outdoors or in a barn, and never left in a parked vehicle or closed trunk in a warm climate.
- Stage 2, field trial, once the geometry is settled: ASA for sun and barns, or PETG for shade. Set `material_profile` to `ASA_FIELD` or `PETG_FIELD` and export again; the STL files are `PLA_BENCH`.
- Guide: https://oasisagritech.org/designs/print-guide/

3D view: https://oasisagritech.org/designs/aquagreen/

Licence: CERN-OHL-P-2.0 (hardware).

**Fixed 2026-12-22 (CAD only, not printed):** the end of the camera arm's bar reached 1.65 mm into the 20 mm mast bore, so the arm would not slide on. The bar is now cut back to the bore.
