# Hostile audit — J0618−4841 candidate z ≈ 1.55 dual quasar

Auditor: `claude-opus-5-5` (cross-family, independent). Date: 2026-12-09/10 UTC.
Target: Agent #4 pair `Gaia DR4 5553569735104017920` (A) + `5553569735100383616` (B), Euclid `-946991745486929996` (A) / `-946977938486931786` (B).

## VERDICT: `PASS_WITH_CAVEATS`

**What it is:** a real pair of objects at the same redshift (z ≈ 1.550–1.553). B is a broad-line quasar. A is a real emission-line source at the same redshift. A is not a grism spill-over artifact. A is not a foreground star, and a simple lens does not fit it.

**What it is not (yet):** a proven *dual quasar*. A's Hα line is of intermediate width (FWHM ≈ 2,000–2,800 km/s, measured from slitless data). Its [O III] is weak. A sits in extended red light. A broad-line AGN in A is plausible but not secure. The other option is an emission-line companion galaxy (star-forming or Type-2) in a merger with quasar B.

**Exact caveats (all four must be cleared before the claim "dual quasar" is used):**
1. **Type-1 status of A is not secure.** The Hα FWHM is above 1,500 km/s in all four usable exposures (1,800–2,850 km/s). But the slitless line-spread model assumes a point source, and A has extended H-band light. A slit or IFU spectrum must confirm the broad component.
2. **The "~6× [O III]/Hα" contrast is a peak-height ratio, not a flux ratio.** I reproduce it as peak ratios of 0.36 (A) and 2.46 (B), a factor of about 7. In integrated flux, the ratios are 0.14 ± 0.03 (A) and 0.33 ± 0.03 (B), only about 2.4×. Most of the peak contrast comes from B's very broad Hα (broad component ≈ 10,000–11,000 km/s), not from a different [O III] strength.
3. **"Uncatalogued" is wrong as worded.** The pair is in two published Gaia tables: Gaia FPR multiplet table (A&A 685, A130, table 2, `DR3Gaia061847.472-484135.44`, size 3370 mas, class `C`, combined lens score 0.00) and Gaia DR4 GravLens (`DR4Gaia061847.472-484135.45`, 2 components). B is a catalogued quasar (Gaia-CRF4 source; Liao+2019 known-QSO compilation as `J061847.55-484135.2`). No paper reports the pair as a dual quasar, binary AGN, or lens.
4. **Projected separation is ≈ 29 kpc** (3.34″ × 8.69 kpc/″ at z = 1.55, Planck18). The pair is a "dual/binary quasar" only under the wide definition (< 50 kpc, Δv < 600 km/s). It is not a kpc-scale (< 10 kpc) dual AGN.

Not killed by any of the four hostile hypotheses: (a) artifact — **killed**; (b) star + QSO projection — **killed for A by spectrum and morphology, not by astrometry**; (c) prior publication as dual/lens — **not found**; (d) single-line misidentification — **killed** (two lines in B, Hα + weak [O III] in A, same z).

---

## Check 1 — Grism orientation test (RGS000 vs RGS180), raw SIR FITS

Data: `../receipts/sir_dithers/{-946991745486929996,-946977938486931786}.fits` (7 single-exposure 1D extractions plus the archive combined spectrum per source; `GWA_POS` read from each header). SHA-256: A `525c4ab3…cd5`, B `5c6eef99…2d2`.
Method (`scripts/fit_lines.py`, `scripts/fit_refined.py`): Gaussian + linear continuum. Line centers are **free**. [O III]5007 is fitted with a tied 4959 line (ratio 1/2.98) and a free-amplitude Hβ. Only pixels with MASK = 0 are used. Errors come from VAR and are inflated by √χ²ν when χ²ν > 1. Intrinsic FWHM = √(σ² − LSF_SIG²), with LSF_SIG from each header.

Per-orientation coadds (inverse-variance, MASK = 0):

| Quantity | RGS000 | RGS180 | Combined |
|---|---|---|---|
| λ(Hα) A | 16746.4 ± 7.4 Å | 16740.6 ± 3.3 Å | 16741.6 ± 3.1 Å (z = 1.5503) |
| λ(Hα) B (single Gaussian) | 16739.6 ± 7.3 Å | 16755.6 ± 6.1 Å | 16750.3 ± 4.4 Å |
| **λ_A − λ_B (Hα)** | **+6.9 ± 10.4 Å** | **−15.0 ± 6.9 Å** | −8.7 ± 5.4 Å |
| λ([O III]) B | 12791.4 ± 0.9 Å | 12785.6 ± 1.2 Å | 12787.6 ± 0.8 Å (z = 1.5533) |
| λ([O III]) A (free; weak) | 12782 ± 17 Å | 12737 ± 37 Å | 12773 ± 16 Å |
| Hα FWHM A | 2,780 km/s | 2,030 km/s | 2,260 km/s |
| Hα FWHM B single / broad comp. | 7,240 / 11,230 km/s | 7,380 / 11,360 km/s | 6,450 / 10,390 km/s |
| [O III] FWHM B | 1,020 km/s | 1,060 km/s | 1,030 km/s |

Per-exposure Hα offsets λ_A − λ_B: 31376 (RGS180) −20 ± 16; 31379 (RGS000) +5 ± 14; 31380 (RGS180) −25 ± 12; 31382 (RGS180) +8 ± 12 Å.

**Spill-over prediction.** For B's light to land in A's extraction, B must lie near A's trace along the dispersion axis. Then the along-dispersion offset is about 3.3″ = 11 NISP pixels × 13.4 Å/pixel ≈ **±147 Å**, with the sign reversed between RGS000 and RGS180 (a 295 Å swing). Observed swing: 21.9 ± 12.4 Å (1.8σ), about 7% of the prediction. Every single exposure is within 25 Å of zero. **Spill-over from B is excluded.**

Supporting facts:
- The SIR pipeline lists B as a contaminant of A in only one exposure (31459, RGS000). In that exposure A's Hα range is fully masked. Agent #4's exclusion of that exposure is correct, and the result does not depend on it.
- A's Hα in RGS000 (flux 8.6) and RGS180 (7.5) agree. Spill-over would change with orientation.
- **Shape test** (`scripts/template_test.py`): a scaled copy of B's continuum-subtracted Hα profile fits A badly (χ² = 259 against 72 for A's own Gaussian, 98 pixels, Δχ² ≈ +187). A's line is not B's line, whether by spill-over or lensing.
- The z values agree: A(Hα) vs B(narrow [O III]) gives Δv = −356 ± 59 km/s; Hα vs Hα gives Δv = −155 ± 96 km/s.

**Line ratios (combined spectrum).** For A, [O III] is fitted with width fixed to B's [O III] width (1,030 km/s). A [O III] flux = 1.09 ± 0.25 (4.3σ). Hα flux = 7.9 ± 0.6 (10⁻¹⁶ erg s⁻¹ cm⁻², SIR units). B: [O III] 8.98 ± 0.60, Hα 26.9 (single) or 36.3 (broad + narrow).
- Peak [O III]/Hα: A 0.36 (RGS000 0.45, RGS180 0.26), B 2.46 (2.45 / 2.40). Contrast ≈ 7×, and it holds in both orientations. This confirms Agent #4's 0.32 vs 1.87 in direction and size.
- Flux [O III]/Hα: A 0.14 ± 0.03, B 0.33 (single Hα) or 0.25 (two-component Hα). Contrast ≈ 1.8–2.4×.
- Template scale factors: Hα k = 0.41 ± 0.02, [O III]+Hβ k = 0.13 ± 0.03. One lensed source would give the same k for the narrow lines and the continuum ratio (VIS A/B = 0.37). The [O III] k is about 3× lower. This argues against a lens.

**Line width verdict.** B is a secure Type-1 quasar (broad Hα ≈ 10,000+ km/s, plus 1,640 km/s intermediate component, narrow [O III]). A's Hα is 1,800–2,850 km/s in each exposure. This is above the 1,500 km/s threshold, but only by about 1.3–1.9× in slitless data. A single Gaussian is preferred, and no 10,000 km/s wing is detected. **A is "broad-ish", not a secure broad-line QSO.**

## Check 2 — VIS + NIR-H morphology and the middle object

Data: `../receipts/vis_cutouts/5553569735100383616.fits`, `../receipts/nir_h_cutouts/5553569735100383616.fits` (MER DR1_R2 mosaics, 0.1″/pixel, 8.1″ field, both components inside). Method (`scripts/morph_fit.py`): two Moffat (β = 2.5) point sources with a shared PSF, then free widths, then a third component near the middle object. Figure: `out/morph.png`.

| | VIS | H |
|---|---|---|
| Separation A–B | 3.337″ | 3.332″ |
| Flux ratio A/B | 0.374 | 0.319 |
| Model mags A / B (AB) | 21.55 / 20.48 | 20.87 / 19.63 |
| FWHM A / B (free widths) | 0.179″ / 0.185″ | **0.630″** / 0.480″ |
| Centroid offset from Gaia | A 0.10″, B 0.02″ | A 0.09″, B 0.01″ |

- **VIS:** A and B are compact. Both have FWHM ≈ 0.18″, close to the VIS PSF (~0.17″). B has asymmetric excess light about 0.5–1″ to the N/NE that a PSF does not produce (annulus residual S/N ≈ 50). This could be host or tidal light.
- **H:** A is clearly broader than B (0.63″ vs 0.48″). A has a large extended red residual of about 1.5″, elongated toward the middle object. A is **not a clean point source in H**. This rules out a bare star. It is consistent with a host galaxy around A or with merger light.
- **Middle object `-946986340486929376`** (MER `spurious_flag = 1`, 1.32″ from A and 2.15″ from B): in VIS there is only faint residual light at its position (0.4″ aperture S/N ≈ 6; free point-source fit ≈ 27.5 mag, marginal). In H, extra light is strongly needed (ΔBIC ≈ −10,600). The best-fit H component lands 0.70″ from the MER position, about 0.9″ from A. **I read the middle object as the outer red, extended light around A (host or tidal material), cut out by the deblender.** It is not a separate compact deflector. A real tidal bridge cannot be excluded at this resolution. I could not reproduce Agent #4's "only 0.20 mag redder than the bluer image" number. My decomposition makes this light much redder in VIS−H than A's core, but its VIS flux is too faint for a firm color.

## Check 3 — Gaia DR4 astrometry and colors (live TAP, `gea.esac.esa.int`)

Receipts: `out/live/gaia_source.csv`, `qso_cand.csv`, `gl_z.csv`, `gl_comp_m.csv`, `vari_agn.csv`, `crf_names.csv` (+ `.receipt.json` with SHA-256).

| | B (`…383616`) | A (`…017920`) |
|---|---|---|
| Parallax (mas) | −0.20 ± 0.28 | −1.79 ± 1.46 |
| pmRA, pmDec (mas/yr) | +0.03 ± 0.15, −0.01 ± 0.19 | −0.61 ± 0.97, +1.51 ± 1.47 |
| unreliable_astrometry / sigma5d_max | false / 0.53 mas | **true / 4.41 mas** |
| G, BP−RP | 20.21, 0.82 | 21.08, 1.00 (BP S/N 2.1) |
| ipd_frac_high_gof | 0 | **1.0** |
| DSC quasar / star | 0.99997 / 0.00003 | **0.53 / 0.47** |
| QSOC z (alt) | 1.597 (1.194) | 2.160 (1.573), flags 2844 |
| Variability | VARIABLE, AGN class 0.999999 | VARIABLE (score 0.975), no class |
| Gaia-CRF4 | yes | no |

- **B:** zero parallax and zero proper motion to < 0.5 mas/yr. Gaia-CRF quasar with AGN-type variability. This is a secure quasar.
- **A:** parallax and proper motion are consistent with zero, but the astrometry is flagged unreliable. The 3σ proper-motion limit is about 4–5 mas/yr. This **does not exclude** a distant halo star by itself (a G = 21 halo star at 20–50 kpc moves about 1–3 mas/yr). The star hypothesis for A is killed by other evidence: the z = 1.55 Hα line and the extended H-band profile. A's Gaia "variability" is weak evidence. With 100% high-GoF image fits on an extended source, the flux can depend on scan angle.
- The Euclid photometric colors in Agent #4's table (Δ(Y−J) = 0.061, Δ(J−H) = 0.014) were not recomputed from MER here. My VIS−H from the cutout models is 0.68 (A) and 0.86 (B), with A's H flux partly in the extended residual.

## Check 4 — Prior art / novelty (A11)

| Source | Query | Result | Control |
|---|---|---|---|
| SIMBAD (CfA mirror TAP) | 60″ cone | **0 objects** | Q0957+561 returns 8C 0958+561 ✔ |
| VizieR VII/294 Milliquas v8 | 10″ | 0 rows | Q0957+561A returned ✔ |
| VizieR J/ApJS/269/61 (Dawes+23) | 10″ | 0 rows | DESI-012.3029-56.3601 returned ✔ |
| VizieR J/A+A/685/A130 (Gaia FPR lenses) | 10″ | **table2 row: DR3Gaia061847.472-484135.44, 2 comps, 3370 mas, Class C, Scomb 0.00; no table3 (graded candidate) row** | J0202−4319 A+ returned ✔ |
| J/MNRAS/520/3305 (Lemon+23), J/ApJ/925/162 (Chen+22) | 10″ | 0 rows | no control (weak) |
| Gaia DR4 `grav_lens_component` | matched_source_id | **2-component multiplet DR4Gaia061847.472-484135.45** (inventory, not a candidate) | — |
| Gaia DR4 GravLens paper (arXiv:2612.05683) Table 4, 63 candidates | read | not listed | — |
| He+2026 Euclid DR1 lensed-QSO candidates (arXiv:2611.39459), 26 + 4 | read Table 2 | not listed (no system near RA 94.7°) | — |
| Cooper+2026 dual/lensed hunt (arXiv:2611.38152) | scope | only 0.18–1.5″ separations; cannot contain a 3.3″ pair | — |
| Liao+2019 known-QSO compilation (via Agent #4 log) | — | B listed as J061847.55-484135.2, no z | — |
| Web search (ids, J-names) | 2 queries | no hits | — |

FPR note (6): class C means "contaminant," which includes "candidate lenses whose status is inconclusive" and non-lens multiplets. A score of 0 means Gaia did not rate it as a lens.
**Verdict: `NOVEL` as a dual-quasar / same-z pair claim (no publication found). `REDISCOVERY` as a Gaia multiplet (two published Gaia tables list the pair).** Coverage gaps: the main CDS VizieR all-catalog cone was down (database error, `out/live/vizier_all_6arcsec_chinavo.tsv`). ADS and NED full-text were not queried directly. DES/DESI spectroscopic tables were not queried by me. Novelty is therefore "no prior dual/lens report found in the searched sources," not proof of absence.

## Check 5 — Disposition of the four kill hypotheses

| Hypothesis | Status | Deciding evidence |
|---|---|---|
| (a) Slitless spill-over artifact | **KILLED** | Δλ(Hα) ≤ 25 Å in every exposure vs ±147 Å predicted; A's line shape ≠ B's (Δχ² ≈ 187); B flagged as contaminant only in one masked exposure |
| (b) Star + QSO projection | **KILLED for A** (by spectrum + morphology) | z = 1.550 Hα in A; A extended in H. Gaia astrometry alone is too weak (unreliable flag, σ ≈ 1–1.5 mas/yr) |
| (c) Known dual/lens | **NOT FOUND**, but pair is catalogued | Gaia FPR table2 (class C, score 0) and Gaia DR4 GravLens multiplet; not in any candidate or confirmed list searched |
| (d) Single-line misidentification | **KILLED** | B: Hα + [O III] + Hβ at z = 1.551–1.553; A: Hα (S/N ≈ 19) + [O III] (4.3σ at fixed width), same z |
| (extra) Simple lens | **DISFAVORED** | different Hα profiles; [O III] scale (0.13) ≠ Hα scale (0.41) ≠ continuum ratio (0.37) |

## What would settle it (next decisive test)
A spatially resolved slit or IFU spectrum (VLT/X-shooter or KMOS, slit along PA of A–B) covering Hα and [O III] at 1.27–1.68 µm. Kill condition for "dual quasar": A's Hα shows no component with FWHM > 1,500 km/s once A's extended light is resolved, or A's [O III]/Hβ and [N II]/Hα put it in the star-forming region. An X-ray or radio detection of A alone would also support an AGN in A.

## Receipts (all in this directory)
- Scripts: `scripts/fit_lines.py`, `scripts/fit_refined.py`, `scripts/template_test.py`, `scripts/morph_fit.py`, `scripts/tap_query.py`, `scripts/vizier_cone.py`
- Outputs: `out/line_fits.json`, `out/line_fits_refined.json`, `out/template_test.json`, `out/morph.json`, `out/morph.png`, `out/cutouts_marked.png`
- Live archive pulls: `out/live/*.csv` + `*.receipt.json` (query, UTC time, SHA-256), `out/live/vizier_targeted.json`, `out/live/fpr_table2_target.tsv`
- Input hashes: VIS cutout `0ca49c2d…bf60d9efecb71f3bd`, H cutout `fb26317d…71623d59`

## Limits of this audit
- Slitless line widths assume a point-source LSF. A's extended light can inflate them a little (estimated ≤ 10 Å in σ from the H-band size, small against σ ≈ 54 Å).
- The morphology fits use an analytic Moffat, not the MER PSF. Absolute residual significances are optimistic because the mosaic noise is correlated. The comparison of A with B is robust.
- One reviewer (this audit) is evidence, not verification. Per A10/G16, the run owner adjudicates. This audit writes no closeout, posting, or outreach artifacts.
