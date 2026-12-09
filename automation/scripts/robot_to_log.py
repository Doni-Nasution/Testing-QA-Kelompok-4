#!/usr/bin/env python3
"""robot_to_log.py - ubah output.xml Robot Framework menjadi CSV log eksekusi (D17, P15).

Pemetaan status (ISO/IEC/IEEE 29119-5:2024 Cl.5.3.4): PASS -> PASS, FAIL -> FAIL,
SKIP / NOT RUN -> BLOCKED (test tidak dapat dieksekusi; alasannya ada di kolom message).

Klasifikasi awal (hanya SARAN, triase akhir dilakukan manual):
  FAIL lalu PASS saat dijalankan ulang  -> flaky?
  FAIL lalu FAIL saat dijalankan ulang  -> persistent (bug SUT atau test defect)

Pemakaian:
  python automation/scripts/robot_to_log.py --run automation/results/cycle1/output.xml \
      --rerun automation/results/cycle1-rerun/output.xml --cycle 1 --out execution-logs/automation-cycle1.csv
"""
import argparse
import csv
import re
import sys

STATUS_MAP = {"PASS": "PASS", "FAIL": "FAIL", "SKIP": "BLOCKED", "NOT RUN": "BLOCKED"}
ID_PATTERN = re.compile(r"^([A-Za-z]+(?:-[A-Za-z0-9]+)+)\s")
COLUMNS = ["cycle", "suite", "test_id", "test_name", "tags", "status", "rerun_status",
           "suggested_class", "message", "duration_s"]


def full_name(item):
    return getattr(item, "full_name", None) or getattr(item, "longname", "") or item.name


def duration_seconds(test):
    elapsed = getattr(test, "elapsed_time", None)
    if elapsed is not None:
        return round(elapsed.total_seconds(), 2)
    return round(getattr(test, "elapsedtime", 0) / 1000.0, 2)


def map_status(robot_status):
    return STATUS_MAP.get(robot_status, "BLOCKED")


def suggest_class(status, rerun_status):
    if status != "FAIL":
        return "blocked: lihat message" if status == "BLOCKED" else ""
    if rerun_status == "PASS":
        return "flaky?"
    if rerun_status == "FAIL":
        return "persistent (bug SUT atau test defect: triase manual)"
    return "belum dijalankan ulang"


def build_row(test, cycle, rerun_status=""):
    status = map_status(test.status)
    match = ID_PATTERN.match(test.name + " ")
    parent = getattr(test, "parent", None)
    return {
        "cycle": cycle,
        "suite": full_name(parent) if parent is not None else "",
        "test_id": match.group(1) if match else "",
        "test_name": test.name,
        "tags": ";".join(str(t) for t in test.tags),
        "status": status,
        "rerun_status": rerun_status,
        "suggested_class": suggest_class(status, rerun_status),
        "message": " ".join((test.message or "").split())[:300],
        "duration_s": duration_seconds(test),
    }


def collect(path):
    from robot.api import ExecutionResult, ResultVisitor  # impor lambat: hanya perlu saat dijalankan

    tests = []

    class Collector(ResultVisitor):
        def visit_test(self, test):
            tests.append(test)

    ExecutionResult(path).visit(Collector())
    return tests


def main():
    parser = argparse.ArgumentParser(description="output.xml Robot -> CSV log eksekusi")
    parser.add_argument("--run", required=True)
    parser.add_argument("--rerun", default="")
    parser.add_argument("--cycle", default="1")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    rerun_status = {}
    if args.rerun:
        for t in collect(args.rerun):
            rerun_status[full_name(t)] = map_status(t.status)

    rows = [build_row(t, args.cycle, rerun_status.get(full_name(t), "")) for t in collect(args.run)]
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    print(f"[robot_to_log] {len(rows)} test -> {args.out}  {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
