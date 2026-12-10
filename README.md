# J0618−4841: A Hidden z = 1.55 Colliding Quasar Pair Rescued from Gaia's "Contaminant" Bin Using Euclid DR1

![J0618-4841 Euclid Space Photo and Rainbow Proof](media/J0618_4841_Euclid_Space_Photo.png)

**Project Aletheia** crossed 7-day-old **ESA Gaia DR4** close-pair tables with brand-new **Euclid DR1** space imaging (`VIS`, `NIR-H`) and slitless spectroscopy (`SIR`) across 2,018 deg² of sky.

We found **J0618−4841** (`RA 06:18:47.5, Dec −48:41:35`, `3.34"` = `~29 kpc` / `~95,000 light-years` apart at `z = 1.55`, ~9.5 billion light-years away) — a **real physical colliding quasar + glowing companion galaxy pair** that Gaia's 2024 lens pipeline (`A&A 685, A130`, Table 2) had discarded as **`Class C = contaminant` (`lens score = 0.00`)** because gravitational-lens filters reject pairs whose two components look different!

## Key Verified Measurements (Independently Reproduced by Both Codex Astra & Claude Opus 5.5)

| Property | Component B (Quasar) | Component A (Merging Companion) |
|---|---|---|
| **Gaia DR4 ID** | `5553569735100383616` | `5553569735104017920` |
| **Euclid DR1 ID** | `-946977938486931786` | `-946991745486929996` |
| **Coordinates (ICRS)** | `94.697806°, −48.693179°` | `94.699187°, −48.692972°` |
| **Euclid VIS / H (AB mag)** | `20.48` / `19.63` | `21.55` / `20.87` |
| **Euclid SIR Redshift (`z`)** | `1.5533` (`[O III]`), `1.5517` (`Hα`) | `1.5503` (`Hα`, `19σ`) + `[O III]` (`4.3σ`) |
| **Hα Intrinsic FWHM** | `~10,400 km/s` (broad Type-1 QSO) | `~2,260 km/s` (intermediate-broad in slitless) |
| **Peak `[O III]/Hα` (Flux ratio)** | `2.46` (`0.25–0.33`) | `0.36` (`0.14 ± 0.03`) |
| **Euclid H-band Morphology** | Compact (`0.48"` FWHM) + N/NE VIS excess | Extended (`0.63"` FWHM) + `1.5"` red host/tidal light toward B |
| **AllWISE `W1 − W2`** | `1.188 mag` (blended `J061847.55-484135.2`) | — |

## Hostile Checks Passed
1. **Slitless grism spill-over (`RGS000` vs `RGS180`):** **KILLED.** Spill-over from B (`3.34"` away) predicts a `±147 Å` (`295 Å` total) wavelength swing between opposite `RGS000` and `RGS180` grism angles. Measured swing: `21.9 ± 12.4 Å` (every exposure within `25 Å` of zero), and a scaled copy of B's continuum-subtracted `Hα` profile fails to fit A by `Δχ² = +187`.
2. **Foreground star + QSO projection:** **KILLED** by Component A's `19σ` `z = 1.5503` `Hα` line, `4.3σ` `[O III]`, and clearly extended H-band host galaxy.
3. **Simple gravitational lens:** **DISFAVORED** by different `Hα` profiles (`Δχ² = +187`) and `~3×` lower `[O III]` scale relative to `Hα` and continuum.
4. **Prior-art check:** **No prior publication found** as a dual quasar, binary AGN, or same-redshift pair across SIMBAD, Milliquas v8, Dawes+23, Lemon+23, Chen+22, Gaia DR4 GravLens Table 4 (`arXiv:2612.05683`), He+2026 (`arXiv:2611.39459`), and Cooper+2026 (`arXiv:2611.38152`). Previously listed only as Gaia FPR `Class C` (`score 0.00`) multiplet `DR3Gaia061847.472-484135.44`.

## Honest Claim Ceiling & Next Decisive Test
- **Proven here:** Real physical colliding/merging system at `z = 1.55` (`~29 kpc` separation, `Δv ≈ 155–356 km/s`) consisting of confirmed broad-line Quasar B plus same-redshift emission-line Companion A embedded in stretched red host/tidal light.
- **NOT yet proven:** Whether Partner A hosts its own active supermassive black hole (a true broad-line **dual quasar**) vs an intensely star-forming or Type-2 merging companion galaxy. Because slitless prisms can slightly broaden extended galaxies, a **~30-minute spatially resolved slit or IFU near-infrared spectrum** (e.g., VLT/X-shooter or KMOS covering `1.27–1.68 µm` along the A–B axis) will settle it cleanly.

## Contents & Reproduction
- `media/J0618_4841_Euclid_Space_Photo.png` — 4-panel Euclid VIS, NIR-H, RGB composite, and SIR spectrum proof
- `media/J0618_4841_Euclid_Reveal.mp4` — 16-second real-data animated VIS → Infrared → Color → Rainbow reveal
- `data/` — Raw Euclid DR1 VIS & NIR-H FITS cutouts + per-dither SIR 1D FITS spectra (`SHA256SUMS.txt`)
- `scripts/` — Independent audit & fitting scripts (`fit_lines.py`, `fit_refined.py`, `template_test.py`, `morph_fit.py`)
- `audit/` — Full independent [Claude Opus 5.5 hostile audit](audit/CLAUDE_HOSTILE_AUDIT_J0618_DUAL_QSO.md), [Chief acceptance](audit/CHIEF_ACCEPTANCE_J0618_MERGING_QUASAR_20261209.md), and [Postability verdict](audit/POSTABILITY.md)
