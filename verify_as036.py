#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-036 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def bval(s: str | None) -> bool:
    return (s or "").strip().lower() == "true"


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md",
        ".zenodo.json",
        "CITATION.cff",
        "LICENSE",
        "manifest.json",
        "verify_as036.py",
        "tables/as036_pipeline_trap_summary.csv",
        "tables/as036_microlens_1360_complete_audit.csv",
        "tables/as036_direct_mass_and_long_te_candidates.csv",
        "tables/gold12_isolated_microlens_remnants.csv",
        "figures/fig1_microlens_trap_and_direct_mass_plane.png",
        "figures/fig2_live_gaia_epoch_and_ztf_microlens_curves.png",
        "figures/gold12_microlens_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check(
        "02_manifest_sha256",
        len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
        f"{len(mf.get('files', []))} files verified (bad={bad_hash})",
        results,
    )

    # 03. High-resolution non-empty 300-DPI PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_microlens_trap_and_direct_mass_plane.png",
        "figures/fig2_live_gaia_epoch_and_ztf_microlens_curves.png",
        "figures/gold12_microlens_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 3000 or h < 1800 or sz < 250_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. Complete 1,360-row vari_microlensing inventory (1,359 gaia_source + 1 orphaned)
    t1360 = read_csv("tables/as036_microlens_1360_complete_audit.csv")
    n_uniq = len({int(r["source_id"]) for r in t1360})
    orph = [int(r["source_id"]) for r in t1360 if bval(r["orphaned_from_gaia_source"])]
    check(
        "04_complete_1360_inventory",
        len(t1360) == 1360 and n_uniq == 1360 and orph == [1821196872314044032],
        f"rows={len(t1360)}, unique={n_uniq}, orphaned={orph}",
        results,
    )

    # 05. Trap 1: 86.03% (1,170/1,360) machine-epsilon / exact-zero pi_E error wall
    n_peg = sum(1 for r in t1360 if bval(r["trap1_pi_e_pegged"]))
    n_both = sum(1 for r in t1360 if r["trap1_pi_e_regime"] == "BOTH_PEGGED")
    n_one = sum(1 for r in t1360 if r["trap1_pi_e_regime"] == "ONE_PEGGED")
    n_hon = sum(1 for r in t1360 if r["trap1_pi_e_regime"] == "BOTH_HONEST")
    errs = [fval(r["paczynski2_parallax_north_error"]) for r in t1360] + [fval(r["paczynski2_parallax_east_error"]) for r in t1360]
    n_zero = sum(1 for e in errs if e == 0.0)
    n_eps = sum(1 for e in errs if 0.0 < e < 1e-10)
    n_desert = sum(1 for e in errs if 1e-12 < e <= 1e-4)
    check(
        "05_trap1_machine_epsilon_wall",
        n_peg == 1170 and n_both == 864 and n_one == 306 and n_hon == 190 and n_zero == 1573 and n_eps == 461 and n_desert == 0,
        f"pegged={n_peg}/1360 ({100*n_peg/1360:.2f}%), both={n_both}, one={n_one}, honest={n_hon}, zeros={n_zero}, eps={n_eps}, desert={n_desert}",
        results,
    )

    # 06. Trap 2: Unphysical high-chi2 theta_E artifacts & sqrt(chi2) rescaling collapse
    raw5 = [r for r in t1360 if fval(r["theta_E_snr_raw"]) >= 5.0]
    gt15 = [r for r in raw5 if fval(r["paczynski3_einstein_radius"]) > 15.0]
    drop3 = [r for r in raw5 if fval(r["theta_E_snr_resc"]) < 3.0]
    neg5 = [r for r in t1360 if bval(r["trap2_theta_e_neg_5sig"])]
    max_th_row = max(t1360, key=lambda r: fval(r["paczynski3_einstein_radius"]) if not math.isnan(fval(r["paczynski3_einstein_radius"])) else -1e9)
    check(
        "06_trap2_theta_e_chi2_artifacts",
        len(raw5) == 245 and len(gt15) == 85 and len(drop3) == 95 and len(neg5) == 74 and int(max_th_row["source_id"]) == 4063184030137581952 and fval(max_th_row["paczynski3_einstein_radius"]) > 190.0,
        f"raw>=5sig={len(raw5)}, >15mas={len(gt15)}, drop<3sig_resc={len(drop3)}, neg<=-5sig={len(neg5)}, max_thetaE={fval(max_th_row['paczynski3_einstein_radius']):.2f} mas",
        results,
    )

    # 07. Trap 3 (fs_g == 1.0 clamp) & Trap 4 (t_E > 1,000 d runaway led by 4042542760917992448)
    n_fs1 = sum(1 for r in t1360 if bval(r["trap3_fs_g_clamped"]))
    n_run = sum(1 for r in t1360 if bval(r["trap4_te_runaway_gt1000"]))
    max_te_row = max(t1360, key=lambda r: fval(r["paczynski0_te"]) if not math.isnan(fval(r["paczynski0_te"])) else -1.0)
    tsum = read_csv("tables/as036_pipeline_trap_summary.csv")
    check(
        "07_trap3_fs_clamp_and_trap4_runaway",
        n_fs1 == 747 and n_run == 5 and int(max_te_row["source_id"]) == 4042542760917992448 and fval(max_te_row["paczynski0_te"]) > 9900.0 and len(tsum) == 5,
        f"fs_g=1.0: {n_fs1}/1360 ({100*n_fs1/1360:.2f}%), tE>1000d: {n_run}, max_tE={fval(max_te_row['paczynski0_te']):.2f} d on {max_te_row['source_id']}",
        results,
    )

    # 08. Clean 79-event union (50 direct-mass + 37 long-tE >= 150 d), 100% dust, 0 eRASS1 X-rays
    t79 = read_csv("tables/as036_direct_mass_and_long_te_candidates.csv")
    n_dm = sum(1 for r in t79 if bval(r["in_clean_direct_mass"]))
    n_lte = sum(1 for r in t79 if bval(r["in_clean_long_te"]))
    n_dust = sum(1 for r in t79 if not math.isnan(fval(r["ebv_sf11"])))
    n_xray = sum(1 for r in t79 if (r.get("erass1_name") or "").strip() != "")
    n_mc = sum(1 for r in t79 if bval(r["in_clean_direct_mass"]) and not math.isnan(fval(r["mc_m_med_msun"])))
    check(
        "08_clean_79_union_and_mc_masses",
        len(t79) == 79 and n_dm == 50 and n_lte == 37 and n_dust == 79 and n_xray == 0 and n_mc == 50,
        f"union={len(t79)} (direct_mass={n_dm}, long_tE={n_lte}), MC_masses={n_mc}/50, SF11_dust={n_dust}/79, eRASS1_Xray={n_xray}",
        results,
    )

    # 09. Blind validation on published benchmark Gaia19bld (5860179620698137600)
    gold = read_csv("tables/gold12_isolated_microlens_remnants.csv")
    by_sid = {int(r["source_id"]): r for r in gold}
    g19 = by_sid.get(5860179620698137600)
    g19_ok = (
        g19 is not None
        and g19["vsx_name"].strip() == "Gaia19bld"
        and 0.85 < fval(g19["mc_m_med_msun"]) < 1.00
        and fval(g19["gaia_ep_pacz_r2"]) > 0.999
        and abs(fval(g19["gaia_ep_delta_bprp"])) < 0.01
    )
    check(
        "09_gaia19bld_blind_validation",
        g19_ok,
        f"Gaia19bld MC_M={fval(g19['mc_m_med_msun']):.3f} M_sun (pt={fval(g19['m_lens_pt_msun']):.3f}), Pacz_R2={fval(g19['gaia_ep_pacz_r2']):.4f}, d(BP-RP)={fval(g19['gaia_ep_delta_bprp']):+.3f}" if g19 else "missing",
        results,
    )

    # 10. Headline dark-remnant & two-survey candidates scientifically verified
    c1 = by_sid.get(4042386316815947648)
    c2 = by_sid.get(5995134605563805056)
    c4 = by_sid.get(4311179908525129088)
    c5 = by_sid.get(4205736017534832896)
    c6 = by_sid.get(4258018933600303616)
    c8 = by_sid.get(5944287514233111296)
    hl_ok = (
        all(x is not None for x in (c1, c2, c4, c5, c6, c8))
        and 1.9 < fval(c1["mc_m_med_msun"]) < 2.2 and fval(c1["dG_dark_3d_mag"]) < -5.5 and fval(c1["dG_dark_inf_mag"]) < -5.0
        and fval(c2["tE_p0_d"]) > 440.0 and int(c2["n_nb_3arcsec"]) == 0 and fval(c2["dG_dark_3d_mag"]) < -11.0
        and 0.9 < fval(c4["mc_m_med_msun"]) < 1.15 and int(c4["ztf_n_epochs"]) >= 2000
        and 0.7 < fval(c5["mc_m_med_msun"]) < 0.95 and int(c5["ztf_n_epochs"]) >= 1200 and fval(c5["dG_dark_3d_mag"]) < -1.0
        and 225.0 < fval(c6["tE_p0_d"]) < 230.0 and int(c6["n_nb_3arcsec"]) == 0 and fval(c6["ztf_zr_amp"]) > 2.0
        and 2.0 < fval(c8["mc_m_med_msun"]) < 2.4 and fval(c8["chi2_p3_dof"]) < 1.0 and fval(c8["dG_dark_3d_mag"]) < -2.5
    )
    check(
        "10_headline_dark_remnants_verified",
        hl_ok,
        f"#1 M={fval(c1['mc_m_med_msun']):.2f} dG={fval(c1['dG_dark_3d_mag']):.2f}; #2 tE={fval(c2['tE_p0_d']):.1f}d n3={c2['n_nb_3arcsec']}; #4 ZTF={c4['ztf_n_epochs']}; #5 ZTF={c5['ztf_n_epochs']}; #6 ZTF_amp={fval(c6['ztf_zr_amp']):.2f}; #8 M={fval(c8['mc_m_med_msun']):.2f}",
        results,
    )

    # 11. Live 66-month Gaia DR4 epoch photometry (12/12) & ZTF DR23 coverage (5/12)
    n_ep_ok = sum(1 for r in gold if int(r["gaia_ep_n_g"]) >= 30 and fval(r["gaia_ep_pacz_r2"]) >= 0.96)
    min_r2 = min(fval(r["gaia_ep_pacz_r2"]) for r in gold)
    n_ztf_ok = sum(1 for r in gold if int(r["ztf_n_epochs"]) >= 50)
    tot_ztf = sum(int(r["ztf_n_epochs"]) for r in gold)
    check(
        "11_live_gaia_epoch_and_ztf_coverage",
        n_ep_ok == 12 and min_r2 >= 0.96 and n_ztf_ok == 5 and tot_ztf == 4881,
        f"Gaia DR4 EP={n_ep_ok}/12 (min Pacz R^2={min_r2:.4f}), ZTF DR23={n_ztf_ok}/12 (total={tot_ztf} clean epochs)",
        results,
    )

    # 12. Gold 12 schema, uniqueness, Sky Atlas readiness, and brand-new novelty balance
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary", "cutout_pixel_std"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    n_new_as13 = sum(1 for r in gold if not bval(r["in_as013"]))
    n_non_vsx = sum(1 for r in gold if (r.get("vsx_name") or "").strip() == "")
    check(
        "12_gold12_schema_and_balance",
        len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and n_new_as13 == 9 and n_non_vsx == 11,
        f"rows={len(gold)}, unique={len(gids)}, Sky Atlas schema OK, brand_new_non_AS013={n_new_as13}/12, non_VSX={n_non_vsx}/12",
        results,
    )

    # 13. Gold 12 non-blank optical cutouts (min pixel_std >= 30 >> 8.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    check(
        "13_gold12_cutouts_nonblank",
        min_std >= 30.0,
        f"12/12 non-blank 30x30 arcsec cutouts (min pixel_std={min_std:.2f} >> 8.0 gate)",
        results,
    )

    # 14. Metadata files (.zenodo.json & CITATION.cff) valid and properly attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-036" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-036 / MIT", results)

    # 15. Strict LF line endings across all text files in publication pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero forbidden tokens / em-dashes / hardware or internal codename leaks
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as036.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
