# BAB 9. Pengujian API, Kinerja, dan Keamanan

> Penulis: Ghatfani Muhammad Ilham. Pembatasan etika: SUT adalah situs produksi pihak ketiga. Pengujian kinerja dan keamanan terhadap SUT hanya dengan izin tertulis pemilik; tanpa izin, dilakukan pada target latihan lokal dan hasilnya **bukan** hasil kinerja/keamanan SUT.

## 9.1 Pengujian API
### 9.1.1 Temuan tentang permukaan API
SUT tidak mempublikasikan dokumentasi spesifikasi API (OpenAPI/Swagger). Hasil pengamatan lalu lintas jaringan melalui browser DevTools (D06, `evidence/ghatfani/d06/04-devtools-endpoints.png`) mengidentifikasi tiga endpoint JSON baca-saja publik: `GET /api/v1/portfolios`, `GET /api/v1/settings`, dan `GET /api/v1/packages`. Endpoint tulis pada fitur `/chat` dan `/checkout` tidak dipanggil dengan metode tulis (lihat 9.5).

### 9.1.2 Pengujian kontrak rute
Pengujian kontrak rute (status HTTP, tipe konten, dan waktu respons) dijalankan secara data-driven dari `test-data/api_routes.csv` melalui keyword Domain `Verify Route Contract` (durasi siklus 1 sebagai rujukan):

| Rute | Metode | Status diharapkan | Hasil | Waktu (ambang) |
|---|---|---|---|---|
| `/` | GET | 200 | PASS (200, `text/html`) | 7,22 s (< 10 s) |
| `/chat` | GET | 200 | PASS (200, `text/html`) | 1,22 s (< 10 s) |
| `/checkout` | GET | 200 | PASS (200, `text/html`) | 1,24 s (< 10 s) |
| `/` | HEAD | 200 | PASS (200) | 2,28 s (< 10 s) |
| `/halaman-tidak-ada-qa-kelompok4` (rute tidak ada) | GET | 404 | PASS (404) | 3,13 s (< 10 s) |

Selain rute halaman di atas, pengujian kontrak JSON (`test-data/api_json_endpoints.csv` via `Verify JSON Endpoint Contract`) juga lulus pada seluruh 3 endpoint publik: `/api/v1/portfolios` (2,89 s), `/api/v1/settings` (1,89 s), dan `/api/v1/packages` (1,62 s).

Sumber: `execution-logs/automation-cycle1.csv` dan `execution-logs/automation-cycle2.csv`.

### 9.1.3 Pengujian unit dan integrasi (pytest)
Struktur pengujian berbasis Python ditempatkan pada `unit-integration/{unit,integration}`. Pengujian integrasi bersifat baca-saja dengan jeda 1 detik antarpermintaan, sedangkan pengujian bertanda `write` hanya dijalankan bila variabel lingkungan `ALLOW_WRITE=1` diaktifkan.

Hasil eksekusi (`evidence/ghatfani/d17/pytest-unit.txt` dan `evidence/ghatfani/d17/pytest-integration.txt`):
- **Unit (`unit-integration/unit/`):** **19 lolos / 19** dalam 0,52 detik. Cakupan kode pada laporan `pytest-cov` belum terukur (`No data to report` pada `evidence/ghatfani/d05/pytest-run.txt` dan `d17/pytest-unit.txt`) karena fungsi referensi berada di luar jalur sumber yang dipantau `.coveragerc`.
- **Integrasi (`unit-integration/integration/`):** **8 lolos / 8** dalam 19,87 detik (3 kontrak endpoint API dan 5 kontrak rute halaman/aset statis).

## 9.2 Pengujian Kinerja (k6)
### 9.2.1 Rancangan
Skrip pengujian kinerja berada pada `performance-tests/k6/` (`baseline.js`, `load.js`, `stress.js`, `spike.js`) dengan mekanisme pengaman:
- Menolak eksekusi ke host produksi kecuali `OWNER_PERMISSION=yes` diberikan secara eksplisit (`evidence/ghatfani/d15/01-guard-blocked.png`).
- Batas maksimum 50 VU dengan beban dasar 2 VU.
- Henti otomatis (`abortOnFail`) apabila muncul status HTTP 403/429 atau laju galat melebihi ambang (`< 1%` pada load, `< 5%` pada stress/spike).
- Bobot rute `5/3/2` (`/` = 5, `/chat` = 3, `/checkout` = 2) dan ambang (`http_req_failed < 1%`, `p(95) < 2000 ms`) memakai nilai default awal karena dokumen rencana uji kinerja rekan belum tersedia saat skrip dibuat (`performance-tests/k6/lib/common.js`).

### 9.2.2 Status eksekusi
- **Tanpa izin pemilik:** pengujian kinerja terhadap SUT Wave Projects **tidak dilakukan**. Skrip diverifikasi pada target lokal (`performance-tests/local-target` melalui `python -m http.server`); berkas `performance-tests/results/selftest-*.json` memvalidasi fungsi skrip dan **bukan** ukuran kinerja SUT.

Ringkasan hasil verifikasi skrip pada target lokal (sumber: `performance-tests/results/selftest-*-summary.json` dan `performance-tests/analysis.md`):

| Skenario | VU maks | Durasi / Request | Rata-rata | p(95) | Galat | Status verifikasi skrip |
|---|---|---|---|---|---|---|
| Baseline | 1 | 7 request | 17,92 ms | 64,84 ms | 0% | Skrip berjalan normal (`selftest-baseline-summary.json`) |
| Load | 5 | 50 s (203 request) | 4,45 ms | 8,29 ms | 0% | Metrik memenuhi ambang, JSON threshold perlu verifikasi ulang |
| Stress | 10 | 464 request | 4,29 ms | 7,56 ms | 0% | Skrip berjalan normal (`selftest-stress-summary.json`) |
| Spike | 10 | 2 m 30 s (515 request) | 4,60 ms | 7,86 ms | 0% | Metrik memenuhi ambang, JSON threshold perlu verifikasi ulang |

### 9.2.3 Pembatasan interpretasi
Angka dari target lokal (`localhost`) tidak boleh dipakai untuk menyimpulkan kinerja produksi SUT karena perangkat keras, latensi jaringan, dan arsitektur server berbeda sepenuhnya.

## 9.3 Pengujian Keamanan
### 9.3.1 Pendekatan
| Aktivitas | Target | Dasar | Status |
|---|---|---|---|
| ZAP baseline (pasif, `v2.17.1`) | OWASP Juice Shop (`http://juice:3000`) pada jaringan Docker privat | Target latihan terbuka, aman diuji | Selesai (`evidence/ghatfani/d16/README.md`) |
| ZAP terhadap SUT | Wave Projects (`wave-projects-center-id.vercel.app`) | Hanya dengan izin tertulis pemilik | Tidak dilakukan (belum ada izin tertulis) |
| `pip-audit` | Dependensi Python proyek | Audit kerentanan paket yang diketahui | Selesai (`evidence/ghatfani/d16/pip-audit.txt`) |

### 9.3.2 Ringkasan hasil
Ringkasan jumlah temuan per tingkat risiko (sumber: `evidence/ghatfani/d16/README.md`, `security-tests/zap/zap-baseline-report.json`, dan `security-tests/pip-audit-report.json`):

| Tingkat | Jumlah (Juice Shop, latihan) | Jumlah (`pip-audit`) |
|---|---|---|
| High | 0 | Tidak dipisah per tingkat (total 44 CVE pada 1 paket) |
| Medium | 2 | — |
| Low / Informational | 6 (3 Low, 3 Informational) | — |

Rincian teknis yang dapat dieksploitasi **tidak** dicantumkan di laporan ini; rincian lengkap tersimpan pada `security-tests/zap/zap-baseline-report.json` dan `security-tests/pip-audit-report.json` di repositori internal tim.

### 9.3.3 Catatan tentang target latihan
Temuan pada OWASP Juice Shop mendemonstrasikan kesiapan alat ZAP Baseline dan alur triase keamanan, dan **bukan** temuan kerentanan terhadap SUT Wave Projects.

## 9.4 Triase dan Tindak Lanjut
1. **Header keamanan HTTP belum terpasang pada target latihan (`CWE-693` & `CWE-264`):** pemindaian ZAP menemukan ketiadaan header `Content-Security-Policy` (Medium) dan konfigurasi CORS lintas-domain yang longgar (Medium). Rekomendasi umum untuk aplikasi web serupa adalah menerapkan header `Content-Security-Policy` yang ketat serta membatasi `Access-Control-Allow-Origin` hanya pada domain terpercaya oleh pengembang aplikasi.
2. **Header isolasi lintas-origin hilang (`COEP` dan `COOP`, Low):** direkomendasikan penambahan `Cross-Origin-Embedder-Policy: require-corp` dan `Cross-Origin-Opener-Policy: same-origin` pada konfigurasi server web.
3. **Kerentanan dependensi Python lokal (`filelock` versi `4.1.0`, 44 CVE):** terdeteksi melalui `pip-audit` pada lingkungan pengujian tim. Tindak lanjut berupa pembaruan paket ke versi aman (`pip install --upgrade filelock>=4.3.0`) oleh Test Automation Expert pada berkas `requirements.txt` proyek.

## 9.5 Etika dan Pembatasan Operasional
- Semua lalu lintas otomatis ke SUT hanya menggunakan metode `GET` dan `HEAD`, diberi jeda 1 detik antarpermintaan, serta menyertakan header `User-Agent` pengenal.
- Tidak ada pesan yang dikirim ke `/chat` (menghindari pemakaian kuota layanan AI pemilik) dan tidak ada pesanan maupun transaksi pembayaran yang dikirim ke `/checkout`.
- Pengujian dirancang berhenti seketika pada status HTTP 403/429; laju permintaan tidak dinaikkan dan identitas pengirim tidak disamarkan.
- Tidak ada kredensial atau data pribadi nyata di dalam repositori.
- Status izin pemilik: **belum diperoleh secara tertulis sampai D20**.

## 9.6 Keterbatasan
- Kinerja dan postur keamanan SUT Wave Projects tidak dapat disimpulkan karena izin tertulis pemilik belum diperoleh; laporan ini tidak mengklaim kondisi kinerja maupun keamanan SUT.
- Pengujian k6 dan OWASP ZAP dijalankan hanya pada target lokal (`local-target`) dan target latihan (`OWASP Juice Shop`).
- Ambang kinerja (`p(95) < 2000 ms`, galat `< 1%`) merupakan usulan teknis awal tim dan perlu disepakati bersama pemilik sistem sebelum pengujian produksi.

## 9.7 Rekomendasi
1. Memperoleh izin tertulis dari pemilik SUT beserta kesepakatan jendela waktu dan ambang beban sebelum menjalankan pengujian kinerja (k6) maupun pemindaian keamanan (ZAP) terhadap SUT.
2. Menyediakan lingkungan *staging* atau *sandbox* terpisah yang mencerminkan arsitektur produksi agar pengujian fungsional *end-to-end*, beban, dan keamanan dapat dilakukan tanpa risiko terhadap pengguna nyata.
3. Menerapkan pemeriksaan header keamanan HTTP standar dan audit dependensi otomatis (`pip-audit` / `npm audit`) pada alur CI/CD pemilik sistem.

## 9.8 Rujukan
- ISO/IEC/IEEE 29119-5:2024, *Software and systems engineering — Software testing — Part 5: Keyword-driven testing*
- Dokumentasi resmi k6 (`grafana/k6`), OWASP ZAP (`v2.17.1`), dan `pip-audit`
- Berkas internal: `performance-tests/`, `security-tests/`, `api-tests/`, `unit-integration/`, `evidence/ghatfani/d15/`, `evidence/ghatfani/d16/`, `evidence/ghatfani/d17/`