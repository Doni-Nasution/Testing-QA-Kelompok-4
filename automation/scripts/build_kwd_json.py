#!/usr/bin/env python3
"""build_kwd_json.py - ekspor Keyword Library (tabel Markdown) ke JSON pertukaran (D19, P16, Annex G).

Sumber  : keyword-library/domain/*.md dan keyword-library/interface/*.md (tabel format Tabel F.1:
          ID | Keyword | Tipe | Parameter (default) | Deskripsi).
Keluaran: keyword-library/keywords.domain.json dan keywords.interface.json.

CATATAN: nama properti pada keluaran diatur oleh keyword-library/annexg-mapping.json. Isi pemetaan itu
setelah membaca kwd_schema.json (Annex G dari standar resmi). Skrip ini TIDAK menebak skema Annex G.

Pemakaian (dari root repo):
  python automation/scripts/build_kwd_json.py --lib keyword-library
"""
import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_MAPPING = {
    "root_key": None,
    "field_map": {"id": "id", "name": "name", "layer": "layer", "type": "type",
                  "type_note": "type_note", "parameters": "parameters",
                  "description": "description", "source": "source"},
    "parameter_field_map": {"name": "name", "required": "required", "default": "default"},
    "static_fields": {},
}


def split_top_level(text, seps=";,"):
    """Pisahkan teks pada pemisah yang berada di luar tanda kurung."""
    parts, depth, cur = [], 0, []
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch in seps and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return [p.strip() for p in parts if p.strip()]


def parse_param(token):
    token = token.replace("`", "").strip()
    m = re.match(r"^([^()]+?)\s*(?:\((.*)\))?$", token)
    if not m:
        return {"name": token, "required": None, "default": None}
    name, info = m.group(1).strip(), (m.group(2) or "").strip()
    if not info:
        return {"name": name, "required": None, "default": None}
    if info.lower() in ("wajib", "semua wajib"):
        return {"name": name, "required": True, "default": None}
    return {"name": name, "required": False, "default": info}


def parse_parameters(cell):
    cell = cell.strip()
    if cell in ("", "-", "\u2014"):
        return []
    return [parse_param(t) for t in split_top_level(cell)]


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_markdown(path, layer, rel):
    """Kembalikan (daftar keyword, daftar peringatan parsing) dari satu berkas Markdown."""
    keywords, warnings = [], []
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            header = [c.lower() for c in split_row(lines[i])]
            cols = {}
            for idx, h in enumerate(header):
                if h == "id":
                    cols["id"] = idx
                elif h == "keyword":
                    cols["name"] = idx
                elif h == "tipe":
                    cols["type"] = idx
                elif h.startswith("parameter"):
                    cols["parameters"] = idx
                elif h == "deskripsi":
                    cols["description"] = idx
            is_kw_table = {"name", "type", "description"} <= set(cols)
            j = i + 1
            if j < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[j]):
                j += 1
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                if is_kw_table:
                    cells = split_row(lines[j])
                    if len(cells) != len(header):
                        warnings.append(f"{rel}: baris dilewati (jumlah kolom {len(cells)} != {len(header)}): {lines[j][:60]}")
                    else:
                        tipe = cells[cols["type"]].replace("`", "")
                        m = re.match(r"^([A-Za-z]+)\s*(?:\((.*)\))?", tipe)
                        keywords.append({
                            "id": cells[cols["id"]].replace("`", "") if "id" in cols else "",
                            "name": cells[cols["name"]].replace("`", ""),
                            "layer": layer,
                            "type": m.group(1).lower() if m else tipe.lower(),
                            "type_note": (m.group(2) or "") if m else "",
                            "parameters": parse_parameters(cells[cols["parameters"]]) if "parameters" in cols else [],
                            "description": cells[cols["description"]],
                            "source": rel,
                        })
                j += 1
            i = j
        else:
            i += 1
    return keywords, warnings


def load_library(lib_dir):
    lib = Path(lib_dir)
    result, warnings = {"domain": [], "interface": []}, []
    for layer in ("domain", "interface"):
        for md in sorted((lib / layer).glob("*.md")):
            kws, warns = parse_markdown(md, layer, f"{layer}/{md.name}")
            result[layer].extend(kws)
            warnings.extend(warns)
        result[layer].sort(key=lambda k: k["id"])
    return result, warnings


def apply_mapping(kw, mapping):
    out = {}
    pmap = mapping["parameter_field_map"]
    for src, dst in mapping["field_map"].items():
        if dst is None or src not in kw:
            continue
        value = kw[src]
        if src == "parameters":
            value = [{pmap[k]: p[k] for k in pmap if pmap[k] is not None and k in p} for p in value]
        out[dst] = value
    out.update(mapping.get("static_fields", {}))
    return out


def load_mapping(path):
    p = Path(path)
    if p.exists():
        mapping = json.loads(p.read_text(encoding="utf-8"))
        for key, default in DEFAULT_MAPPING.items():
            mapping.setdefault(key, default)
        return mapping
    return DEFAULT_MAPPING


def main():
    ap = argparse.ArgumentParser(description="Ekspor Keyword Library Markdown ke JSON")
    ap.add_argument("--lib", default="keyword-library")
    ap.add_argument("--mapping", default="keyword-library/annexg-mapping.json")
    args = ap.parse_args()

    mapping = load_mapping(args.mapping)
    library, warnings = load_library(args.lib)
    for layer, kws in library.items():
        items = [apply_mapping(k, mapping) for k in kws]
        data = {mapping["root_key"]: items} if mapping["root_key"] else items
        out = Path(args.lib) / f"keywords.{layer}.json"
        out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"[build_kwd_json] {layer}: {len(items)} keyword -> {out}")
    for w in warnings:
        print(f"[build_kwd_json] PERINGATAN: {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())