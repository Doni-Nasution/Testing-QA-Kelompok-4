#!/usr/bin/env python3
"""
Skrip Pendukung UAT (D09 / Pertemuan 9):
1. generate  : Membuat dataset sintetis lokal (CSV) secara deterministik tanpa menyentuh SUT.
2. preflight : Cek kesiapan SUT secara read-only (GET ke /, /chat, /checkout dengan jeda 1 detik).
"""

import argparse
import csv
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

DEFAULT_BASE_URL = "https://wave-projects-center-id.vercel.app"
PREFLIGHT_ROUTES = ["/", "/chat", "/checkout"]

FIRST_NAMES = [
    "Budi", "Siti", "Andi", "Dewi", "Rizky",
    "Putri", "Fajar", "Nadia", "Dimas", "Ayu",
    "Hendra", "Rina", "Bagus", "Tari", "Yoga",
]
LAST_NAMES = [
    "Santoso", "Wijaya", "Pratama", "Kusuma", "Saputra",
    "Lestari", "Hidayat", "Rahmawati", "Nugroho", "Permata",
]
PACKAGES = [
    "Starter / Landing Page (Web Profile Basic)",
    "Professional Web",
    "E-Commerce / Toko Online (F&B / Retail)",
]


def cmd_generate(args: argparse.Namespace) -> int:
    rng = random.Random(args.seed)
    os.makedirs(args.out, exist_ok=True)

    # 1. uat_users.csv (responden/aktor sintetis)
    users_path = os.path.join(args.out, "uat_users.csv")
    with open(users_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["user_id", "nama", "email", "whatsapp", "peran"])
        for i in range(1, args.count + 1):
            full_name = f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}"
            email = f"uat.user{i:02d}@example.com"
            whatsapp = f"08120000{1000 + i}"
            role = "Customer" if i % 2 == 1 else "Visitor"
            writer.writerow([f"USR-{i:03d}", full_name, email, whatsapp, role])

    # 2. uat_orders.csv (disesuaikan dengan field nyata /checkout hasil walkthrough D07: nama, email, whatsapp, paket)
    orders_path = os.path.join(args.out, "uat_orders.csv")
    with open(orders_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["nama", "email", "whatsapp", "paket", "case_type"])
        for i in range(1, args.count + 1):
            full_name = f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}"
            paket = PACKAGES[(i - 1) % len(PACKAGES)]
            if i == args.count - 1:
                # Edge case 1: format nomor WhatsApp tidak valid (uji regex pattern HTML5)
                email = f"order.edge{i:02d}@example.com"
                whatsapp = "12345"
                case_type = "edge_invalid_whatsapp"
            elif i == args.count:
                # Edge case 2: nama kosong (uji atribut required)
                full_name = ""
                email = f"order.edge{i:02d}@example.com"
                whatsapp = f"08130000{2000 + i}"
                case_type = "edge_empty_nama"
            else:
                email = f"order.user{i:02d}@example.com"
                whatsapp = f"08130000{2000 + i}"
                case_type = "valid"
            writer.writerow([full_name, email, whatsapp, paket, case_type])

    # 3. uat_messages.csv (pesan konsultasi AI: valid + edge case, tidak dikirim ke produksi)
    edge_messages = [
        ("edge_quotes", 'Saya butuh website "company profile" & katalog produk \'toko kue\'.'),
        ("edge_special_chars", "Estimasi biaya sistem POS + inventory (SQL/NoSQL) <Rp 5jt> @2026?"),
        ("edge_emoji", "Halo tim Wave Projects! Saya mau konsultasi aplikasi mobile 🚀📱✨"),
        ("edge_long_text", "Saya ingin membangun platform manajemen proyek internal dengan fitur pelacakan tugas, laporan otomatis, integrasi notifikasi, dan dashboard analitik untuk sekitar 50 pengguna aktif setiap hari."),
    ]
    messages_path = os.path.join(args.out, "uat_messages.csv")
    with open(messages_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["message_id", "category", "message"])
        for i in range(1, args.count + 1):
            if i > args.count - len(edge_messages):
                cat, msg = edge_messages[i - (args.count - len(edge_messages)) - 1]
            else:
                paket_ref = PACKAGES[(i - 1) % len(PACKAGES)]
                cat = "valid"
                msg = f"Halo, saya ingin konsultasi pembuatan {paket_ref} untuk bisnis saya."
            writer.writerow([f"MSG-{i:03d}", cat, msg])

    print(f"[OK] Dataset UAT berhasil dibuat di '{args.out}' (count={args.count}, seed={args.seed}):")
    print(f"  - {users_path}")
    print(f"  - {orders_path}")
    print(f"  - {messages_path}")
    return 0


def cmd_preflight(args: argparse.Namespace) -> int:
    base_url = args.base_url.rstrip("/")
    results = []
    exit_code = 0

    print(f"[INFO] Memulai preflight read-only ke {base_url} (jeda {args.delay}s antar rute)...")
    for idx, route in enumerate(PREFLIGHT_ROUTES):
        if idx > 0 and args.delay > 0:
            time.sleep(args.delay)

        url = f"{base_url}{route}"
        start_ts = time.perf_counter()
        req = urllib.request.Request(
            url,
            method="GET",
            headers={"User-Agent": "Testing-QA-Kelompok-4-Preflight/1.0 (ReadOnly)"},
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                status = resp.getcode()
                elapsed_ms = round((time.perf_counter() - start_ts) * 1000, 1)
                results.append({"route": route, "url": url, "status": status, "latency_ms": elapsed_ms, "ok": status == 200})
                print(f"  [GET] {route:<10} -> status={status} ({elapsed_ms} ms)")
                if status != 200 and exit_code == 0:
                    exit_code = 1
        except urllib.error.HTTPError as exc:
            elapsed_ms = round((time.perf_counter() - start_ts) * 1000, 1)
            results.append({"route": route, "url": url, "status": exc.code, "latency_ms": elapsed_ms, "ok": False, "error": str(exc.reason)})
            print(f"  [GET] {route:<10} -> status={exc.code} ({exc.reason})")
            if exc.code in (403, 429):
                print(f"[BERHENTI] SUT membalas status {exc.code} (rate-limit/blocked). Hentikan preflight dan laporkan ke Lead.")
                exit_code = 2
                break
            if exit_code == 0:
                exit_code = 1
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            elapsed_ms = round((time.perf_counter() - start_ts) * 1000, 1)
            results.append({"route": route, "url": url, "status": None, "latency_ms": elapsed_ms, "ok": False, "error": str(exc)})
            print(f"  [GET] {route:<10} -> ERROR ({exc})")
            if exit_code == 0:
                exit_code = 1

    report_payload = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "base_url": base_url,
        "exit_code": exit_code,
        "routes": results,
    }
    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        with open(args.report, "w", encoding="utf-8") as rf:
            json.dump(report_payload, rf, indent=2)
        print(f"[INFO] Laporan preflight disimpan ke {args.report}")

    return exit_code


def main() -> int:
    parser = argparse.ArgumentParser(description="Skrip data sintetis & preflight kesiapan UAT (D09)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_gen = subparsers.add_parser("generate", help="Buat dataset sintetis lokal (CSV)")
    p_gen.add_argument("--out", default="test-data/uat", help="Direktori output CSV")
    p_gen.add_argument("--count", type=int, default=10, help="Jumlah baris per file CSV")
    p_gen.add_argument("--seed", type=int, default=42, help="Seed PRNG agar deterministik")
    p_gen.set_defaults(func=cmd_generate)

    p_pre = subparsers.add_parser("preflight", help="Cek kesiapan SUT (GET saja, 1x jalan)")
    p_pre.add_argument("--base-url", default=DEFAULT_BASE_URL, help="URL dasar SUT")
    p_pre.add_argument("--report", default="", help="Path file JSON output laporan")
    p_pre.add_argument("--delay", type=float, default=1.0, help="Jeda detik antar request GET")
    p_pre.set_defaults(func=cmd_preflight)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
