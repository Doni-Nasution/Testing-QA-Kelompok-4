#!/usr/bin/env python3
"""validate_kwd.py - validasi Keyword Library (D19, P16, Annex G).

Pemeriksaan:
1. Proyek : ID/nama unik, kata kerja imperatif (Annex A), Verification diawali "Verify",
              parameter punya info wajib/default, deskripsi terisi.
2. Dokumen = kode: keyword Interface di dokumen harus ada di *.resource; keyword Domain yang belum
              diimplementasikan hanya diberi peringatan.
3. Skema  : keywords.*.json divalidasi terhadap keyword-library/kwd_schema.json (Annex G, dari standar
              resmi). Bila berkas skema belum ada, pemeriksaan ini dilewati dengan pesan jelas.

Kode keluar: 0 = tidak ada ERROR; 1 = ada ERROR; 2 = skema tidak ditemukan (tanpa --skip-schema).

Pemakaian (dari root repo):
  python automation/scripts/validate_kwd.py
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_kwd_json as builder  # noqa: E402

# Daftar kata kerja imperatif yang dipakai proyek. Cocokkan dengan Annex A; tambahkan bila perlu.
IMPERATIVE_VERBS = {
    "open", "input", "click", "wait", "close", "end", "verify", "send", "create", "capture",
    "finish", "log", "fill", "submit", "enter", "ensure", "select", "navigate", "start", "get",
}


def implemented_names(resources_dir):
    names = {}
    for p in Path(resources_dir).rglob("*.resource"):
        in_keywords = False
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith("*"):
                in_keywords = line.replace("*", "").strip().lower() in ("keywords", "keyword")
                continue
            if in_keywords and line and not line[0].isspace() and not line.startswith("#"):
                names[line.strip().lower()] = str(p)
    return names


def project_checks(library, implemented):
    issues = []
    all_kws = library["domain"] + library["interface"]
    seen_names, seen_ids = {}, {}
    for kw in all_kws:
        where = f"{kw['source']} :: {kw['name']}"
        lname = kw["name"].lower()
        if lname in seen_names:
            issues.append(("ERROR", f"{where}: nama keyword duplikat dengan {seen_names[lname]}"))
        seen_names[lname] = kw["source"]
        if kw["id"]:
            if kw["id"] in seen_ids:
                issues.append(("ERROR", f"{where}: ID {kw['id']} duplikat"))
            seen_ids[kw["id"]] = kw["source"]
            if not re.match(r"^[A-Z]{2}-[A-Z]{3}-\d{2}$", kw["id"]):
                issues.append(("WARN", f"{where}: format ID '{kw['id']}' tidak sesuai pola XX-XXX-NN"))
        else:
            issues.append(("ERROR", f"{where}: ID kosong"))

        first = kw["name"].split()[0].lower() if kw["name"].split() else ""
        if first not in IMPERATIVE_VERBS:
            issues.append(("WARN", f"{where}: kata pertama '{first}' bukan kata kerja imperatif yang dikenal (cek Annex A)"))
        if kw["type"] == "verification" and first != "verify":
            issues.append(("ERROR", f"{where}: keyword Verification harus diawali 'Verify'"))
        if kw["type"] == "navigation" and first == "verify":
            issues.append(("ERROR", f"{where}: keyword Navigation tidak boleh diawali 'Verify'"))
        if kw["type"] not in ("navigation", "verification", "composite", "reporting"):
            issues.append(("WARN", f"{where}: tipe '{kw['type']}' tidak dikenal"))
        if not kw["description"].strip():
            issues.append(("ERROR", f"{where}: deskripsi kosong"))
        for p in kw["parameters"]:
            if p["required"] is None:
                issues.append(("WARN", f"{where}: parameter '{p['name']}' tanpa keterangan wajib/default"))

        if implemented is not None:
            if lname not in implemented:
                level = "ERROR" if kw["layer"] == "interface" else "WARN"
                note = "belum ada di *.resource" if kw["layer"] == "interface" else "belum diimplementasikan"
                issues.append((level, f"{where}: {note}"))

    if implemented is not None:
        documented = set(seen_names)
        for name, path in sorted(implemented.items()):
            if name not in documented:
                issues.append(("WARN", f"{path} :: {name}: ada di kode tetapi tidak terdokumentasi"))
    return issues


def schema_check(lib_dir, schema_path):
    """Kembalikan (daftar issue, status) dengan status 'ok' | 'missing' | 'error'."""
    if not Path(schema_path).exists():
        return [], "missing"
    try:
        import jsonschema
    except ImportError:
        return [("ERROR", "paket jsonschema belum terpasang (pip install jsonschema)")], "error"
    schema = json.loads(Path(schema_path).read_text(encoding="utf-8"))
    validator = jsonschema.validators.validator_for(schema)(schema)
    issues = []
    for layer in ("domain", "interface"):
        f = Path(lib_dir) / f"keywords.{layer}.json"
        if not f.exists():
            issues.append(("ERROR", f"{f}: belum ada (jalankan build_kwd_json.py)"))
            continue
        data = json.loads(f.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
        for e in errors[:20]:
            path = "/".join(map(str, e.absolute_path)) or "(root)"
            issues.append(("ERROR", f"{f.name}: {path}: {e.message[:200]}"))
        if len(errors) > 20:
            issues.append(("ERROR", f"{f.name}: ... {len(errors) - 20} kesalahan lain"))
    return issues, "ok"


def main():
    ap = argparse.ArgumentParser(description="Validasi Keyword Library")
    ap.add_argument("--lib", default="keyword-library")
    ap.add_argument("--resources", default="automation/resources")
    ap.add_argument("--schema", default="keyword-library/kwd_schema.json")
    ap.add_argument("--skip-schema", action="store_true")
    args = ap.parse_args()

    library, parse_warnings = builder.load_library(args.lib)
    implemented = implemented_names(args.resources) if Path(args.resources).exists() else None
    issues = [("WARN", w) for w in parse_warnings] + project_checks(library, implemented)

    schema_status = "dilewati"
    if not args.skip_schema:
        schema_issues, schema_status = schema_check(args.lib, args.schema)
        issues += schema_issues

    for level, msg in issues:
        print(f"[{level}] {msg}")
    errors = sum(1 for lvl, _ in issues if lvl == "ERROR")
    warns = sum(1 for lvl, _ in issues if lvl == "WARN")
    total = len(library["domain"]) + len(library["interface"])
    print(f"[validate_kwd] {total} keyword | ERROR={errors} WARN={warns} | skema: {schema_status}")
    if schema_status == "missing":
        print(f"[validate_kwd] {args.schema} tidak ditemukan. Ambil kwd_schema.json dari Annex G standar resmi "
              "(jangan menebak), simpan di lokasi itu, lalu jalankan ulang.")
        return 1 if errors else 2
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())