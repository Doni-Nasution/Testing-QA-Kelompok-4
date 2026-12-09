#!/usr/bin/env python3
"""compare_cycles.py - bandingkan dua log eksekusi otomatis (baseline vs siklus berikutnya), D18, P11.

Masukan: CSV dari robot_to_log.py (kolom: suite, test_name, status, ...).
Keluaran: ringkasan Markdown (metrik + tabel perubahan status).

Pemakaian:
  python automation/scripts/compare_cycles.py --baseline execution-logs/automation-cycle1.csv \
      --current execution-logs/automation-cycle2.csv --out automation/results/summary-cycle-comparison.md
"""
import argparse
import csv
import sys


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {f"{r['suite']} :: {r['test_name']}": r for r in rows}


def pass_rate(rows):
    counts = {"PASS": 0, "FAIL": 0, "BLOCKED": 0}
    for r in rows.values():
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    executed = counts["PASS"] + counts["FAIL"]
    rate = f"{100.0 * counts['PASS'] / executed:.1f}%" if executed else "n/a"
    return counts, rate


def classify(old, new):
    if old is None:
        return "baru"
    if new is None:
        return "hilang"
    a, b = old["status"], new["status"]
    if a == "PASS" and b == "FAIL":
        return "regresi"
    if a == "FAIL" and b == "PASS":
        return "diperbaiki"
    if a == "FAIL" and b == "FAIL":
        return "masih gagal"
    if a == b:
        return "stabil"
    return "status berubah"


def build_markdown(base, cur):
    changes = {}
    for key in sorted(set(base) | set(cur)):
        changes[key] = classify(base.get(key), cur.get(key))

    bc, brate = pass_rate(base)
    cc, crate = pass_rate(cur)
    summary = {}
    for v in changes.values():
        summary[v] = summary.get(v, 0) + 1

    lines = ["# Perbandingan Siklus (baseline vs siklus berikutnya)", "",
             "| Metrik | Baseline | Siklus ini |", "|---|---|---|",
             f"| Total test | {len(base)} | {len(cur)} |",
             f"| PASS | {bc['PASS']} | {cc['PASS']} |",
             f"| FAIL | {bc['FAIL']} | {cc['FAIL']} |",
             f"| BLOCKED | {bc['BLOCKED']} | {cc['BLOCKED']} |",
             f"| Pass rate (PASS / (PASS+FAIL)) | {brate} | {crate} |", "",
             "## Ringkasan perubahan", "", "| Kategori | Jumlah |", "|---|---|"]
    for cat in ["stabil", "diperbaiki", "regresi", "masih gagal", "status berubah", "baru", "hilang"]:
        lines.append(f"| {cat} | {summary.get(cat, 0)} |")

    for cat, title in [("regresi", "Regresi (PASS menjadi FAIL)"),
                       ("diperbaiki", "Diperbaiki (FAIL menjadi PASS)"),
                       ("masih gagal", "Masih gagal"),
                       ("status berubah", "Status berubah (melibatkan BLOCKED)"),
                       ("baru", "Test baru"), ("hilang", "Test hilang")]:
        keys = [k for k, v in changes.items() if v == cat]
        if not keys:
            continue
        lines += ["", f"## {title}", "", "| Test | Baseline | Siklus ini | Catatan |", "|---|---|---|---|"]
        for k in keys:
            o = base.get(k, {}).get("status", "-")
            n = cur.get(k, {}).get("status", "-")
            note = (cur.get(k) or base.get(k)).get("message", "")[:120].replace("|", "/")
            lines.append(f"| {k} | {o} | {n} | {note} |")
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--baseline", required=True)
    p.add_argument("--current", required=True)
    p.add_argument("--out", default="")
    a = p.parse_args()
    md = build_markdown(load(a.baseline), load(a.current))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"[compare_cycles] ditulis: {a.out}")
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
