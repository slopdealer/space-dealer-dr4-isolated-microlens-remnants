# Lens Masses for Long Gaia DR4 Microlensing Events: A Four-Trap Audit of All 1,360 Events, with Epoch-Photometry and ZTF Checks (AS-036)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** AS-036  
**Paper URL:** `https://slopdealer.com/research/papers/as-036/`  
**License:** MIT

> **Correction notice (9 December 2026).** 2 objects are relabelled after a SIMBAD re-check; 5 cross-references to earlier studies are added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Standard checks notice (9 December 2026).** 1 object is relabelled after standard astronomical checks; notes are added for 5 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object is now listed as an independent recovery, because it was reported earlier by other researchers or already has the same orbit in Gaia DR3. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

Open-data publication archive for Space Dealer Astronomy Study **AS-036**: a complete all-sky forensic audit of all **1,360** entries in Gaia Data Release 4 `gaiadr4.vari_microlensing` (`1,359` `gaia_source` matches plus `1` orphaned source `DR4 1821196872314044032`), quantifying four systematic pipeline traps, delivering a `10,000`-draw Monte Carlo direct-mass dark compact remnant census (`N = 50` clean direct-mass lenses; `N = 79` union with long-`t_E >= 150 d` events), blindly validating the mass pipeline against published interferometric benchmark **`Gaia19bld`** (`DR4 5860179620698137600`, Rybicki et al. 2022; Cassan et al. 2022), and vetting our **Gold 12** portfolio with live 66-month ESA Gaia DR4 `EPOCH_PHOTOMETRY`, live IRSA ZTF DR23 multi-band light curves, IRSA Schlafly & Finkbeiner (2011) extinction, NASA HEASARC VSX/eRASS1 cross-matches, and `30" x 30"` optical sky cutouts.

## Headline Findings

1. **Four Gaia DR4 `vari_microlensing` Pipeline Traps (`N = 1,360`):**
   - **Trap 1 (`86.03%`, `1,170 / 1,360`):** IEEE-754 machine-epsilon (`1.08e-19` to `7.11e-15`, `461` components) or exact-zero (`1,573` components) `paczynski2_parallax` uncertainties, separated from the `686` honest uncertainties (`>= 3.34e-3`) by an empty eight-decade desert `(1e-12, 1e-4]`; only `190 / 1,360` (`13.97%`) retain valid 2D parallax errors.
   - **Trap 2 (`85 / 245 = 34.69%` raw `>= 5 sigma`):** Unphysical high-`chi2` astrometric Einstein radii `theta_E > 15 mas` (`68` between `20` and `190.71 mas` on `DR4 4063184030137581952`, `chi2_dof` up to `407.2`, catalog max `12,462.9`); `95 / 245` (`38.78%`) drop below `3 sigma` after `sqrt(max(1, chi2_p3))` rescaling, alongside `74` spurious negative Einstein radii at `<= -5 sigma`.
   - **Trap 3 (`54.93%`, `747 / 1,360`):** Hard boundary clamping at `paczynski1_fs_g = 1.000`.
   - **Trap 4 (`5 / 1,360`):** Multi-year timescale runaways above `1,000 d`, led by `DR4 4042542760917992448` (`t_E = 9,904.2 d = 27.1 yr`), proven via `69` live Gaia DR4 epochs to be a flat `G = 18.98` baseline plus a single `0.35 mag` 2016 outlier.
2. **Blind Benchmark Validation & Isolated Dark Compact Remnants:**
   - **`Gaia19bld` (`5860179620698137600`):** Recovered blindly at `M_L = 0.91 (+0.21/-0.17) M_sun` (`0.92 M_sun` point estimate) vs. VLTI `1.147 +/- 0.029 M_sun` (`1.1 sigma`), with `Pacz R^2 = 0.9994` and `Delta(BP-RP) = -0.002` across `102` live Gaia epochs.
   - **`DR4 4042386316815947648`:** non-VSX `2.04 (+1.28/-0.92) M_sun` isolated neutron-star / mass-gap black-hole candidate (`t_E = 240.5 d`, `+2.15 mag`, `Delta G_dark,3D = -6.11 mag`, `-5.63 mag` even under full-column dust, `57` Gaia epochs `R^2 = 0.991`; bulge crowding `5` neighbors in `3"` requires AO follow-up).
   - **`DR4 5995134605563805056`:** Known long event Gaia18cbf (Kruszynska et al. 2022), `t_E = 441.0 d`, achromatic, lens above about `0.7 M_sun` at 2 sigma (`+2.85 mag`, `0` neighbors in `3"`, `Delta(BP-RP) = -0.055`, `64` Gaia epochs `R^2 = 0.978`, `M_L = 27.2 (+26.7/-13.7) M_sun` [`>5 M_sun`], transparently flagged for its weak `1.3-1.8 sigma` `pi_E`).
   - **`DR4 4311179908525129088`:** Gaia DR3-flagged `1.01 M_sun` lens, star or remnant (P(dark) = 0.55) (`t_E = 177.1 d`, `+1.62 mag`, `87` Gaia epochs `R^2 = 0.994`, verified flat across `2,040` ZTF DR23 epochs over `7.5 yr`).
   - **`DR4 5944287514233111296`:** `2.17 M_sun` dark candidate (`t_E = 239.0 d`, `chi2_p3 = 0.95`, `Delta G_dark,3D = -2.81 mag`, `70` Gaia epochs `R^2 = 0.966`).
   - **`DR4 4258018933600303616`:** non-VSX `227.3 d` dark event (`0` neighbors in `3"`, `69` Gaia epochs `R^2 = 0.972`) independently confirmed by `70` live ZTF DR23 `zr` epochs capturing the exact `2.06 mag` synchronized fade across `2018-2019`.
   - **Live light-curve verification of prior AS-013 catalog lenses:** `DR4 4061275548455342080` (`1.21 M_sun`, `9.1 sigma` `theta_E`, `10.5 mmag` Gaia RMS, `178` flat ZTF epochs) and `DR4 4205736017534832896` (`0.81 M_sun` dark white dwarf, `7.2 sigma` `theta_E`, `1,296` ZTF epochs capturing the 2018 declining tail and seven-year flatline).

## Archive Contents

- `tables/as036_pipeline_trap_summary.csv`: Cohort summary of all four Gaia DR4 microlensing pipeline traps.
- `tables/as036_microlens_1360_complete_audit.csv`: Complete `1,360`-row catalog audit with trap flags and rescaled significances.
- `tables/as036_direct_mass_and_long_te_candidates.csv`: `79`-event clean union (`50` direct-mass + `37` long-`t_E >= 150 d`) with `10,000`-draw MC posteriors, IRSA SF11 dust, dark-lens contrasts, and VSX/eRASS1 matches.
- `tables/gold12_isolated_microlens_remnants.csv`: Gold 12 flagship showcase with live Gaia DR4 epoch `R^2`, ZTF DR23 baselines, and `30" x 30"` optical cutout metrics.
- `figures/fig1_microlens_trap_and_direct_mass_plane.png`: 300-DPI 3-panel trap audit and direct-mass `theta_E` vs. `pi_E` plane.
- `figures/fig2_live_gaia_epoch_and_ztf_microlens_curves.png`: 300-DPI 6-panel live Gaia DR4 + ZTF DR23 Paczynski light curves.
- `figures/gold12_microlens_cutout_sheet.png`: 300-DPI 12-panel `30" x 30"` optical cutout contact sheet.
- `verify_as036.py`: Standalone zero-dependency Python 3 verification suite (`16/16 PASS`).
- `manifest.json`: LF-normalized SHA-256 checksum manifest.

## Reproducibility Verification

Run the standalone pure-stdlib verifier from this directory:

```bash
python verify_as036.py
```

Expected result: `SUMMARY: 16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 2 objects with a specific SIMBAD type or at least five references: **2** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries. 5 objects presented in this study were also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `5860179620698137600` | Gaia19bld (DR4 5860179620698137600) | AT 2019dqb | transient event | 13 | **Known Object (Independent Recovery).** Already in the literature as microlensing event Gaia19bld with VLTI lens mass (SIMBAD: AT 2019dqb, 13 references). This row is an independent recovery, not a new discovery. |
| `4061439448723558016` | Gaia DR4 4061439448723558016 | SN 2018auz | supernova | 2 | **Known Object (Independent Recovery).** Already in the literature as microlensing event (also classified SN 2018auz) in Spitzer dark-remnant sample (SIMBAD: SN 2018auz, 2 references). This row is an independent recovery, not a new discovery. |

Objects also reported in an earlier study of this programme:

- `4042542760917992448`: first reported in AS-013 (https://slopdealer.com/research/papers/as-013/).
- `4258018933600303616`: first reported in AS-013 (https://slopdealer.com/research/papers/as-013/).
- `4311179908525129088`: first reported in AS-013 (https://slopdealer.com/research/papers/as-013/).
- `5944287514233111296`: first reported in AS-013 (https://slopdealer.com/research/papers/as-013/).
- `5995134605563805056`: first reported in AS-013 (https://slopdealer.com/research/papers/as-013/).

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 6 objects of this study are affected: **1** is now listed as an independent recovery of an object in a published catalogue; for **5** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `4258018933600303616` | Gaia DR4 4258018933600303616 | **Known Object (Independent Recovery)** (was Gold Discovery) | First reported in AS-013 of this programme and listed in the Gaia DR4 microlensing catalogue (Wyrzykowski et al. 2026). This event was already listed by Gaia Science Alerts as Gaia18cik. A neighbouring Gaia source lies 3.68 arcsec away (2.52 mag brighter), close enough for blended light to affect this object's photometry. |
| `4042386316815947648` | Gaia DR4 4042386316815947648 | Unchanged: Gold Discovery | Classified as microlensing in Gaia DR3 and listed in the Gaia DR4 microlensing catalogue (Wyrzykowski et al. 2026); the lens-mass estimate is ours. 7 neighbouring Gaia sources lie within 4 arcsec (the closest 1.53 arcsec away, 0.15 mag brighter), close enough for blended light to affect this object's photometry. |
| `4061439448723558016` | Gaia DR4 4061439448723558016 | Unchanged: Known Object (Independent Recovery) | This event is OGLE-2018-BLG-0483 (Gaia18ayh); Rybicki et al. (2024) identified it as a dark remnant candidate with a lens mass of about 4.7 solar masses. 4 neighbouring Gaia sources lie within 4 arcsec (the closest 2.02 arcsec away, 1.1 mag brighter), close enough for blended light to affect this object's photometry. |
| `4205736017534832896` | Gaia DR4 4205736017534832896 | Unchanged: Gold Discovery | First reported in AS-013 of this programme and listed in the Gaia DR4 microlensing catalogue (Wyrzykowski et al. 2026). A neighbouring Gaia source lies 1.96 arcsec away (2.14 mag fainter), close enough for blended light to affect this object's photometry. |
| `4311179908525129088` | Gaia DR4 4311179908525129088 | Unchanged: Gold Discovery | Classified as microlensing in Gaia DR3, first reported in AS-013 and listed in the Gaia DR4 microlensing catalogue (Wyrzykowski et al. 2026); the dark-lens test is inconclusive. A neighbouring Gaia source lies 2.81 arcsec away (2.25 mag fainter), close enough for blended light to affect this object's photometry. |
| `5932843350525331968` | Gaia DR4 5932843350525331968 | Unchanged: Gold Discovery | Listed in the Gaia DR4 microlensing catalogue (Wyrzykowski et al. 2026). A neighbouring Gaia source lies 1.86 arcsec away (2.94 mag fainter), close enough for blended light to affect this object's photometry. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object is now listed as an independent recovery, because it was reported earlier by other researchers or already has the same orbit in Gaia DR3.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `4042386316815947648` | Gaia DR4 4042386316815947648 | **Known Object (Independent Recovery)** (was Gold Discovery) | Reported as an isolated dark compact-object lens candidate by Paliwal (2026, Zenodo doi:10.5281/zenodo.24771867, 3 December 2026), before this study was released. Andrews et al. (2026, Zenodo doi:10.5281/zenodo.24982014) later published an independent lens-mass estimate. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX). Earlier designations and papers for individual objects are credited in the tables and notes above.
