# AquaGreen · software checks

15 December 2026 · Stage: Concept (TRL 2). These are software checks on synthetic data, not a hardware or field result.

**Tested function** — Green area from photographs. All inputs are synthetic.

## Result

5 automated tests passed. The new command-line tool measured 21 synthetic PNGs across seven coverage levels and three exposures. The tests also covered cropping, glare and dark frames.

## Repeat the run

Run from this project directory using Python 3.13 and pytest. Use NumPy for sensor models and signal simulations, Pillow for AquaGreen, Node.js for browser parity and Drumline, and a C++17 compiler for firmware replay. The combined package includes the tested versions.

```
python -m pytest -q
python prototype.py demo synthetic
```

## Evidence still needed

Check real trays against traced areas. Mass estimation needs paired harvest weights.

Base revision before this release: [d766f44923](https://github.com/oasisagritech/oasis-aquagreen/commit/d766f44923d06bf500087efa4cdd06a939c5d991). See [test log](software-evidence/run.txt).
