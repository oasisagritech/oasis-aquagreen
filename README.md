# AquaGreen

<a href="https://certification.oshwa.org/ca000086.html"><img src="assets/oshw-certified-CA000086-wide.svg" alt="OSHW certified open source hardware, UID CA000086" width="240"></a>

Version 0.2.0 is [OSHWA-certified open source hardware](https://certification.oshwa.org/ca000086.html), ID CA000086. See [Open hardware](#open-hardware) for what that covers.

**Concept (TRL 2)** · Green area from photographs: software checked on synthetic data only ([checks and limits](SOFTWARE-EVIDENCE.md)). No physical build, real data or field trial yet.

An offline tool estimates green surface coverage from a saved overhead photograph. The first study asks whether a tray photograph can also predict the drained fresh weight of its harvest. Hardware assembly, camera compatibility checks and trials are pending.

[AquaGreen project page](https://oasisagritech.org/products/aquagreen/)

## Run the coverage tool

Use Python 3 with NumPy and Pillow. Run the following from the project directory:

    python prototype.py demo synthetic
    python prototype.py measure synthetic/synthetic-050-1.0.png --box 0 0 160 120
    python -m pytest -q

For an actual tray, pass its photograph and set the rectangle to the water boundary. Supply the left and top coordinates and the exclusive right and bottom bounds in pixels after applying camera orientation. Use an overhead view. The file stem supplies the photo ID. Copy the percentage to the matching row in harvest-log.csv. The classifier counts pixels with green at least 45, at least 18 above red and 12 above blue on the 8-bit scale. These initial thresholds need local calibration. Review lighting flags, background and algae by hand. This workflow measures green area only.

## Set up the bench

Allow roughly 1.2 × 1.5 m including standing room. Use a 120 × 60 cm bench with two opaque 40 × 30 cm trays. Keep a stock culture in one and use the other for measurements. Mark the waterline and tray position. Start with the camera about 50 cm above the water and adjust until all four inside corners are visible. Keep the scale and computer on the dry side. Secure the camera and cables independently of the tray.

Use diffuse white lights from opposite sides. Take a bare-water photo and adjust the lamps until reflections leave the measurement area clear. Record the camera height, resolution, exposure and white balance. Check which settings can be locked on the selected computer.

## Computer

* **Raspberry Pi 5, 4 GB** — proposed starting point for scheduled capture and offline image analysis. [Starter kit](https://www.pishop.ca/product/raspberry-pi-5-starter-kit-4gb/)

The design uses one overhead USB camera. The preliminary parts list is in BOM.csv. Verify a full-resolution still capture and stable settings on the chosen operating system before collecting a series.

## Pair a photo with a harvest

1. Tare the weighing cup and photograph bare water as a control.
2. Transfer duckweed from the stock tray. Once settled, photograph the whole measurement tray and assign a unique photo ID.
3. Harvest all plants from the photographed tray. Drain in the same sieve for a fixed, recorded time and weigh immediately. Enter the drained mass and photo ID in harvest-log.csv.
4. Repeat at sparse, intermediate and near-complete coverage on several days. Save original photos. Trace duckweed within the water boundary on a sample of images. Reference coverage is 100 × traced duckweed area / traced water-surface area, including the area underneath the plants in the denominator.
5. Compare automated and reference coverage in percentage points. For the separate fresh-weight experiment, fit the relationship on training days and assess error in grams on whole held-out days. Report errors by density and retain near-full trays with differing masses.

## Interpretation

Overlapping fronds can hide additional mass at full coverage. Algae, glare and changes in light can alter the image. The usable range for biomass estimates requires local harvest data. Water quality, multispectral sensing and dosing are separate future studies.

## Open hardware

Version 0.2.0 of this design was certified by the Open Source Hardware Association (OSHWA) on 28 December 2026, with the ID [CA000086](https://certification.oshwa.org/ca000086.html). The certification covers version 0.2.0 only; a later version would need its own certification and ID. It is about openness, meaning that the files here let anyone study, build, change and sell the design. It says nothing about how well the instrument works. This is still a concept: it has not been built or compared with weighed harvests.

**Certified files.** The certified version is the [v0.2.0 release](https://github.com/oasisagritech/oasis-aquagreen/tree/v0.2.0). Later changes, on the main branch and in later releases, are not covered by the certificate.

## Cite

Haddad H. (2026). AquaGreen v0.3.0 [Software]. Oasis Agritech. https://doi.org/10.5281/zenodo.24847311

This DOI always resolves to the latest archived version.

## Use of AI

Much of this repository (code, designs and documentation) was produced with generative AI tools, including Anthropic's Claude, OpenAI Codex and Google Gemini, under the direction of the author. Check anything here before you rely on it. See [AI-USE.md](.github/AI-USE.md) and [how generative AI was used](https://oasisagritech.org/pricing/#ai).

[`okh.toml`](okh.toml) lists where the parts list, build instructions and design files are, in the machine-readable Open Know-How format, so that open hardware search engines and reviewers (for example under DIN SPEC 3105) can find them.

## License

- Software: MIT, see [LICENSE](LICENSE).
- Hardware design (the parts list, [BOM.csv](BOM.csv)): CERN Open Hardware Licence Version 2, Permissive (CERN-OHL-P-2.0), see [LICENSE-HARDWARE.txt](LICENSE-HARDWARE.txt).
- Documentation (this README and the other written guides, protocols and data sheets): Creative Commons Attribution 4.0 (CC BY 4.0), see [LICENSE-DOCS.txt](LICENSE-DOCS.txt).

The [`LICENSES/`](LICENSES/) folder and [`REUSE.toml`](REUSE.toml) record which licence covers each file, in the machine-readable [REUSE](https://reuse.software/) format. Security problems: see [SECURITY.md](.github/SECURITY.md). Contributions: see [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## 3D-printable parts

OpenSCAD source and STL files are in [`hardware/3d/`](hardware/3d/). [Turn them in 3D](https://oasisagritech.org/designs/aquagreen/). CAD only: not yet sliced, printed or fit-checked.
