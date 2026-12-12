# automation/: Otomasi Keyword-Driven (Robot Framework)

Arsitektur: **Test case** -> **Domain Layer** (keyword bermakna bisnis) -> **Test Interface Layer** (aksi dan verifikasi UI/API) -> pustaka Robot (`Browser`, `RequestsLibrary`, `DataDriver`).

## Struktur
| Path | Fungsi |
|---|---|
| `suites/smoke/` | Smoke test UI (5 test independen) |
| `suites/functional/` | Uji batas & input negatif data-driven (`negative_dd.robot`) |
| `suites/demo/` | Demo kegagalan sengaja (tag `demo-fail`, dikecualikan dari siklus) |
| `resources/config.resource` | `BASE_URL`, `HEADLESS`, `TIMEOUT`, `ALLOW_WRITE`, `API_THROTTLE`, `API_USER_AGENT` |
| `resources/locators.resource` | Locator terpusat |
| `resources/interface/` | `web.resource`, `api.resource`, `reporting.resource` |
| `resources/domain/` | Keyword Domain (`auth.resource`, `route_contract.resource`) |
| `config/` | `smoke.args`, `report.args` |
| `scripts/` | `robot_to_log.py`, `compare_cycles.py`, `seed_data.py`, `build_kwd_json.py`, `validate_kwd.py` |
| `run.ps1` | Pembungkus eksekusi smoke (`-Headed`, `-DryRun`) |

## Konfigurasi
| Variabel | Default (`config.resource`) | Keterangan |
|---|---|---|
| `SUT_BASE_URL` (env) -> `BASE_URL` | `https://wave-projects-center-id.vercel.app` | Alamat SUT |
| `HEADLESS` | `True` | Browser tanpa tampilan |
| `TIMEOUT` | `30s` | Batas tunggu elemen |
| `ALLOW_WRITE` | `False` | Mengizinkan metode tulis (**jangan** diaktifkan di produksi) |
| `API_THROTTLE` | `1s` | Jeda antarpermintaan |
| `API_USER_AGENT` | `QA-Student-Project/Kelompok4 (api-test; read-only)` | Identitas pengenal HTTP request |

Ganti variabel dengan `-v NAMA:nilai` atau environment variable `SUT_BASE_URL` sesuai `config.resource`.

## Konvensi
- **Penamaan:** kata kerja imperatif (Annex A); Verification diawali `Verify`; Navigation tidak boleh diawali `Verify`.
- **Tag:** level (`smoke`, `regression`) / `feature-*` / `risk-*` / `ktc-<id>` / `req-<id>`; khusus: `ai-nondeterministic`, `demo-fail`, `write`.
- **Teardown standar:** `Finish Test With Evidence` (tangkapan layar saat gagal).
- **Isolasi:** konteks browser baru per test.

## Menjalankan
```powershell
.\automation\run.ps1 -DryRun                      # validasi tanpa akses SUT
.\automation\run.ps1                              # smoke (headless)
.\automation\run.ps1 -Headed                      # smoke dengan browser terlihat
robot --outputdir automation\results\cycleN --exclude demo-fail --exclude write --metadata Cycle:N automation\suites api-tests\robot
```

## Skrip bantu
| Skrip | Fungsi | Contoh |
|---|---|---|
| `robot_to_log.py` | `output.xml` -> CSV log eksekusi (`PASS`/`FAIL`/`BLOCKED`) | `python automation\scripts\robot_to_log.py --run automation\results\cycle1\output.xml --cycle 1 --out execution-logs\automation-cycle1.csv` |
| `compare_cycles.py` | Bandingkan dua siklus | `python automation\scripts\compare_cycles.py --baseline execution-logs\automation-cycle1.csv --current execution-logs\automation-cycle2.csv --out automation\results\summary-cycle-comparison.md` |
| `seed_data.py` | Bangkitkan data sintetis lokal (`generate`) atau cek kesiapan SUT (`preflight`) | `python automation\scripts\seed_data.py generate` |
| `build_kwd_json.py` | Ekspor library Markdown ke JSON | `python automation\scripts\build_kwd_json.py --lib keyword-library` |
| `validate_kwd.py` | Validasi library, kesesuaian dokumen vs kode, dan skema | `python automation\scripts\validate_kwd.py --skip-schema` |

## Keselamatan SUT
Baca saja, jeda 1 detik, `User-Agent` pengenal; jangan mengirim ke `/chat` atau `/checkout`; berhenti pada HTTP `403`/`429`; metode tulis diblokir oleh `Ensure Request Is Allowed`.

## Keterbatasan yang diketahui
- Respons AI nondeterministik; verifikasi hanya pada keberadaan elemen antarmuka.
- Locator bergantung pada struktur halaman produksi yang dapat berubah.
- Validasi skema Annex G: **belum dilakukan karena `keyword-library/kwd_schema.json` dari standar resmi belum tersedia**.
