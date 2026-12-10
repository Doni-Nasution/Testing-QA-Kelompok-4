# Testing & QA Kelompok 4: RealWorld Conduit

Proyek kelompok mata kuliah **Software Testing & Quality Assurance** (21 hari),
mengacu pada **ISO/IEC/IEEE 29119-5:2024 (Keyword-Driven Testing)**.

- **SUT**: RealWorld Conduit (Docker)
- **Repository**: https://github.com/Doni-Nasution/Testing-QA-Kelompok-4

## Tim & Peran (ISO/IEC/IEEE 29119-5:2024 Annex D)

| Anggota | Kode | Peran |
|---|---|---|
| Doni Nasution | DN / doni | QA Lead / Test Manager |
| Fiyado Yudha Witama | FY | Domain Expert [D.2] |
| Fitrah Gisma Ripan | FG | Test Designer [D.3] |
| Ghatfani Muhammad Ilham | GI | Test Automation Expert [D.4] |

## Struktur Repositori

| Folder | Isi |
|---|---|
| `docs/01-planning/` | Test plan, STLC mapping, regresi, performa, defect process |
| `docs/02-design/` | Desain uji, traceability matrix, arsitektur framework |
| `docs/03-report/` | Bab laporan & `laporan-final.pdf` |
| `docs/04-interview/` | Wawancara & validasi QA profesional |
| `unit-integration/` | Unit & integration test |
| `execution-logs/` | Log eksekusi uji |
| `bug-reports/` | Laporan bug & ringkasan |
| `security-tests/` | Rencana & bukti uji keamanan |
| `uat/` | Rencana & hasil UAT |
| `evidence/<kode>/dXX/` | Bukti screenshot/log per anggota per hari |
| `logs/daily/<kode>/dXX.md` | Log harian per anggota |

## Milestone Rilis

| Tag | Hari | Isi |
|---|---|---|
| `v0.1` | 7 | Perencanaan & desain awal |
| `v0.2` | 14 | Desain uji, framework, API strategy |
| `v0.3` | 18 | Eksekusi, defect, test summary |
| `v1.0.0` | 21 | Laporan final |

## Kontribusi Anggota

> Diisi pada Hari 21 dari `git shortlog -sn` dan daftar PR.

Baca [CONTRIBUTING.md](CONTRIBUTING.md) sebelum berkontribusi.

## How to run

> Ringkasan: otomasi pengujian keyword-driven (ISO/IEC/IEEE 29119-5:2024) untuk SUT **Wave Projects** (`https://wave-projects-center-id.vercel.app`).
> SUT adalah situs produksi **milik pihak ketiga**. Baca "Batasan penting" sebelum menjalankan apa pun.

### Batasan penting (wajib dibaca)
- Semua lalu lintas ke SUT bersifat **baca saja** (`GET`/`HEAD`), dengan jeda 1 detik dan `User-Agent` pengenal.
- **Jangan** mengirim pesan ke `/chat` (menghabiskan kuota layanan AI milik pemilik) dan **jangan** mengirim pesanan/pembayaran di `/checkout`.
- Uji kinerja (`k6`) dan keamanan (`OWASP ZAP`, payload serangan) terhadap SUT hanya dengan **izin tertulis pemilik**. Tanpa izin, gunakan target lokal/latihan; hasilnya **bukan** hasil SUT.
- Hentikan segera bila SUT membalas HTTP `403` atau `429`.
- Jangan commit kredensial atau data pribadi nyata. Data uji bersifat sintetis.

### Prasyarat
| Kebutuhan | Versi / catatan |
|---|---|
| Windows 11 + PowerShell | Perintah di bawah memakai PowerShell |
| Python | `3.10.6` (teruji) |
| Node.js | `v26.13.1` (teruji), diperlukan oleh Browser library (Playwright) |
| Git | |
| k6 (opsional) | Hanya untuk uji kinerja |
| Docker (opsional) | Hanya untuk ZAP baseline pada target latihan |

### 1. Kloning dan persiapan lingkungan
```powershell
git clone https://github.com/Doni-Nasution/Testing-QA-Kelompok-4.git
cd Testing-QA-Kelompok-4
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r automation\requirements.txt
rfbrowser init            # mengunduh browser Playwright (sekali saja)
```
Jika PowerShell menolak mengaktifkan venv: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

### 2. Pemeriksaan tanpa menyentuh SUT (aman)
```powershell
.\automation\run.ps1 -DryRun
python automation\scripts\validate_kwd.py --skip-schema
cd unit-integration; pip install -r requirements.txt; pytest unit; cd ..
```
`-DryRun` hanya memvalidasi sintaks dan keyword, tanpa membuka browser atau mengakses SUT.

### 3. Smoke test (baca saja, ke SUT)
```powershell
$env:SUT_BASE_URL = "https://wave-projects-center-id.vercel.app"
.\automation\run.ps1            # headless
.\automation\run.ps1 -Headed    # browser terlihat
```
Hasil ada di `automation/results/` (tidak di-commit): `report.html`, `log.html`, `output.xml`, dan tangkapan layar kegagalan.

### 4. Suite lengkap (UI + API) dan log eksekusi
```powershell
robot --outputdir automation\results\cycle1 --exclude demo-fail --exclude write --metadata Cycle:1 automation\suites api-tests\robot
python automation\scripts\robot_to_log.py --run automation\results\cycle1\output.xml --cycle 1 --out execution-logs\automation-cycle1.csv
python automation\scripts\compare_cycles.py --baseline execution-logs\automation-cycle1.csv --current execution-logs\automation-cycle2.csv --out automation\results\summary-cycle-comparison.md
```
Lihat opsi lengkap masing-masing skrip di `automation/README.md`.

### 5. Pengujian unit dan integrasi (pytest)
```powershell
cd unit-integration
pytest unit                                   # tanpa jaringan
$env:SUT_BASE_URL = "https://wave-projects-center-id.vercel.app"
pytest -m integration                         # baca saja, jeda 1 detik
```
Pengujian bertanda `write` hanya berjalan dengan `ALLOW_WRITE=1` dan **tidak** boleh diaktifkan terhadap produksi.

### 6. Kinerja (k6) dan keamanan (ZAP)
Lihat `performance-tests/` dan `security-tests/`.
- **k6 ke target lokal:** jalankan `python -m http.server 8080` di `performance-tests/local-target`, lalu jalankan skrip di `performance-tests/k6/` ke `http://localhost:8080`. Hasil `selftest-*` **bukan** kinerja SUT.
- **k6 ke SUT:** ditolak skrip kecuali `OWNER_PERMISSION=yes`, dan hanya dengan izin tertulis.
- **ZAP baseline:** dijalankan pada OWASP Juice Shop (target latihan) di jaringan Docker privat (`evidence/ghatfani/d16/README.md`).

### 7. CI (GitHub Actions)
- `.github/workflows/ci-unit.yml`: otomatis pada push/PR (`pytest unit`).
- `.github/workflows/regression.yml`: PR pada `automation/**` hanya dry-run (`--dryrun`); eksekusi ke SUT lewat **Run workflow** manual dan mensyaratkan centang izin pemilik.

### Struktur ringkas otomasi & pengujian
| Folder | Isi |
|---|---|
| `automation/` | Robot Framework: suites, resources (Domain/Interface), skrip, konfigurasi |
| `api-tests/robot/` | Pengujian API (Robot, data-driven) |
| `unit-integration/` | `pytest` unit dan integrasi |
| `keyword-library/` | Dokumen keyword Domain/Interface, ekspor JSON |
| `performance-tests/`, `security-tests/` | `k6` dan `OWASP ZAP` / `pip-audit` |
| `execution-logs/`, `evidence/`, `logs/daily/` | Log eksekusi, bukti, log harian |
| `docs/` | Perencanaan, desain, laporan |

### Pemecahan masalah
| Gejala | Tindakan |
|---|---|
| `rfbrowser init` gagal | Pastikan Node.js terpasang dan jaringan terbuka |
| `robot` tidak dikenali | Aktifkan venv (`.\.venv\Scripts\Activate.ps1`); jalankan `pip install -r automation\requirements.txt` |
| Banyak test gagal sekaligus | Cek akses ke SUT; jika HTTP `403`/`429`, **berhenti** |
| DataDriver tidak membaca CSV | Periksa header CSV dan jalur relatif dari root repositori |
