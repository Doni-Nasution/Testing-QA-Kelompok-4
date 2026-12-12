# Catatan Uji Klon Bersih (D21)

- **Lokasi uji:** `%TEMP%\cleanclone` (klon dari branch `feat/ghatfani/d21-readme-run-instructions`)
- **Lingkungan:** Windows 11, Python 3.10.6, Node.js v26.13.1
- **Langkah yang diuji:**
  1. `python -m venv .venv` dan aktivasi `.venv` — berhasil.
  2. `pip install -r automation\requirements.txt` — berhasil.
  3. `rfbrowser init` — berhasil mengunduh dependensi Node dan biner Playwright.
  4. `.\automation\run.ps1 -DryRun` — berhasil (`PASS` pada seluruh suite smoke).
  5. `python automation\scripts\validate_kwd.py --skip-schema` — berhasil (`ERROR=0`, 16 Domain + 23 Interface keyword).
  6. `cd unit-integration; pip install -r requirements.txt; pytest unit` — berhasil (`19 passed`).
- **Perbaikan yang ditemukan:** Tidak ada jalur rusak atau dependensi hilang pada `automation/requirements.txt` maupun `unit-integration/requirements.txt`.
