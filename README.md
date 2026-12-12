# Laporan Pengujian Perangkat Lunak (QA) — Website Wave Projects Center.ID

Laporan pengujian ini ada di berkas ini (README) dan **tidak memakai dokumen Word terpisah** sebagai dokumen utama. README memuat perencanaan, desain *test case* berbasis *keyword* (ISO/IEC/IEEE 29119-5:2024), hasil eksekusi otomasi (unit, integrasi, UI, API), pengujian kinerja dan keamanan, katalog temuan, serta status validasi praktisi QA untuk aplikasi web **Wave Projects Center.ID** (`https://wave-projects-center-id.vercel.app`). Alurnya mengikuti empat tahap dari modul perkuliahan (perencanaan, desain, eksekusi, pelaporan).

> Versi 1.0 (draf) — 11 Desember 2026. Siklus regresi otomatis 1 dan 2 dijalankan 8 dan 9 Desember 2026. Seluruh angka pada laporan ini bersumber dari `execution-logs/`, `automation/results/`, `api-tests/results/`, `performance-tests/results/`, dan `security-tests/`.

> **Catatan penting tentang cakupan.** Objek uji adalah situs produksi milik pihak ketiga dan **izin tertulis pemilik belum diperoleh**. Karena itu pengujian terhadap SUT dibatasi pada akses baca-saja (`GET`/`HEAD`). Pengujian kinerja (k6) dan keamanan (ZAP) hanya dijalankan pada target lokal dan target latihan, sehingga **bukan** hasil kinerja atau keamanan SUT (Bagian 6.4 dan 6.5).

---

## 1. Informasi Proyek & Tim

* **Objek Uji:** Wave Projects Center.ID — `https://wave-projects-center-id.vercel.app` (domain kanonik `waveprojects.my.id`). Platform layanan proyek yang memuat portofolio, katalog paket, konsultasi berbasis AI (`/chat`), pemesanan (`/checkout`), dan portal internal (`/login`).
* **Teknologi SUT (menurut dokumen tim):** Next.js dan Tailwind CSS, TiDB/MySQL, Vercel, Midtrans (pembayaran), Gemini AI.
* **Pemberi Izin:** belum ada. Konfirmasi tertulis pemilik masih ditunggu melalui QA Lead (Doni Nasution). Status ini dicatat di Bagian 4.2.
* **Standar:** ISO/IEC/IEEE 29119-5:2024 (*Keyword-Driven Testing*) dengan kesesuaian *tailored* (Cl. 4.3; rincian di `docs/01-planning/tailored-conformance.md`). Pemetaan proses mengacu ke ISO/IEC/IEEE 29119-2; templat dokumentasi mengacu ke ISO/IEC/IEEE 29119-3:2021.
* **Mata Kuliah / Dosen:** Testing dan QA Perangkat Lunak — [isi nama dosen pengampu] — Program Studi Teknik Informatika, Fakultas Ilmu Komputer, Universitas Pamulang, 2026.
* **Narasumber QA:** belum ada (lihat Bagian 8).
* **Tim (Kelompok 4):**

| Nama | NIM | Kode | Peran (29119-5 Annex D) | Kontribusi utama |
| :--- | :--- | :---: | :--- | :--- |
| Doni Nasution | 231011400185 | DN | QA Lead / Test Manager | Tata kelola repositori, aturan Git dan PR, rilis dan tag, rencana pengujian, pemetaan STLC, komunikasi dengan pemilik SUT |
| Fiyado Yudha Witama | 231011400095 | FY | Domain Expert [D.2] | Evaluasi SUT, *requirements inventory*, analisis *gray box*, *business rules*, skenario dan data UAT, *core regression suite* |
| Fitrah Gisma Ripan | 231011403213 | FG | Test Designer [D.3] | Spesifikasi *test case* dan skenario sistem, kondisi uji, *traceability*, Postman/Newman, pengujian API portofolio (*cycle* 1 dan 2), rencana keamanan input, Bab 5 dan 6 |
| Ghatfani Muhammad Ilham | 231011400101 | GI | Test Automation Expert [D.4] | Lingkungan dan *toolchain*, Robot Framework, *keyword library*, pytest, k6, ZAP, CI (GitHub Actions), Bab 8 dan 9 |

---

## 2. Struktur Repositori

```text
Testing-QA-Kelompok-4/
├── .github/                     # Workflow CI (ci-unit.yml, regression.yml), templat PR dan Issue
├── api-tests/                   # Postman (collection.json), Robot API data-driven, laporan Newman
├── automation/                  # Suite Robot, resource keyword, skrip bantu, konfigurasi, hasil siklus
├── docs/                        # Perencanaan, desain, desain uji, bab laporan, wawancara, rujukan
├── evidence/<kode>/dXX/         # Bukti (screenshot, log, output Robot) per anggota per hari
├── execution-logs/              # Log eksekusi (CSV) siklus 1 dan 2
├── keyword-library/             # Dokumentasi dan ekspor JSON keyword (Domain dan Interface)
├── logs/daily/<kode>/dXX.md     # Log harian per anggota
├── performance-tests/           # Skrip k6, target lokal, hasil swa-uji, analisis
├── security-tests/              # Laporan ZAP, pip-audit, rencana uji validasi input
├── test-cases/keyword-test-cases/  # 27 Keyword Test Case (KTC)
├── test-data/                   # Dataset CSV (API, boundary checkout, UAT, domain)
├── unit-integration/            # Unit test dan integration test (pytest)
├── CONTRIBUTING.md              # Aturan branching, commit, PR
└── README.md                    # Laporan pengujian (dokumen utama)
```

| Folder | Isi |
| :--- | :--- |
| `docs/01-planning/` | `sut-evaluation.md`, `test-environment.md`, `roles-raci.md`, `stlc-mapping.md`, `tailored-conformance.md`, `risk-register.csv` (20 risiko) |
| `docs/02-design/` | `requirements-inventory.md`, `test-conditions.md` (24 kondisi), `traceability-matrix.csv`, `graybox-analysis.md`, `business-rules-*`, `integration-test-design.md`, `core-regression-test-suite.md`, `change-impact-analysis.md`, `uat-business-scenarios.md`, `uat-test-data-review.md` |
| `docs/03-test-design/` | `test-cases.md` (27 *test case*), `system-test-scenarios.md` (27 skenario), `unit-strategy.md`, `keyword-implementation-review.md` |
| `docs/03-report/` | `bab-05.md` (Desain Pengujian), `bab-06.md` (Keyword Library dan Data-Driven), `bab-08.md` (Otomasi dan Regresi), `bab-09.md` (API, Kinerja, Keamanan) |
| `docs/04-interview/` | `candidate-list.md` (daftar calon narasumber QA) |
| `automation/` | `suites/` (`smoke`, `functional`, `regression`, `demo`), `validation/auth_validation.robot`, `resources/` (`config`, `locators`, `interface/`, `domain/`), `scripts/` (`robot_to_log.py`, `compare_cycles.py`, `seed_data.py`, `validate_kwd.py`, `build_kwd_json.py`), `results/summary-cycle*.md`, `docker-compose.sut.yml`, `run.ps1` |
| `api-tests/` | `postman/collection.json`, `robot/api_dd.robot`, `api_json_dd.robot`, `api_spike.robot`, `results/newman-report.html` |
| `unit-integration/` | `unit/` (`test_sanity.py`, `test_business_rules.py`, `business_rules_reference.py`), `integration/` (`test_api_contract.py`, `test_routes.py`, `api_endpoints.csv`), `pytest.ini`, `.coveragerc` |
| `performance-tests/` | `k6/` (`baseline.js`, `load.js`, `stress.js`, `spike.js`, `lib/common.js`), `local-target/`, `results/selftest-*.json`, `analysis.md` |
| `security-tests/` | `zap/` (laporan baseline ZAP), `pip-audit-report.json`, `manual/input-validation.md` |

---

## 3. Alur Pengujian dan Pemetaan Modul Perkuliahan

Pengujian berjalan dalam empat tahap. Tahap eksekusi dibagi tiga karena materinya luas.

| Tahap | Modul (Pertemuan) | Yang dikerjakan pada Wave Projects | Artefak |
| :--- | :--- | :--- | :--- |
| **1. Perencanaan** | 1 Pengantar Testing & QA; 2 Tahapan Testing & QA | Evaluasi kandidat SUT, lingkup, batasan etika, lingkungan, peran dan RACI, pemetaan STLC ke 29119-2, *risk register* (Bagian 4) | `docs/01-planning/` |
| **2. Desain** | 3 Strategi (White Box); 4 Black/Gray Box; 7 Fungsional & Non-Fungsional | *Requirements inventory*, 24 kondisi uji, 27 skenario, 27 *test case*, 27 KTC, analisis *gray box*, *keyword library* dan data-driven (Bagian 5) | `docs/02-design/`, `docs/03-test-design/`, `keyword-library/`, `test-cases/` |
| **3a. Eksekusi: unit dan integrasi** | 5 Unit Testing; 6 Integration Testing | pytest: 19 unit (sanity dan *business rules* model referensi) dan 8 integrasi baca-saja ke SUT | `unit-integration/` |
| **3b. Eksekusi: sistem, UAT, kinerja, keamanan** | 8 System Testing; 9 UAT; 13 Performance; 14 Security | Skenario sistem dan UAT telah dirancang; k6 dan ZAP terbukti berjalan pada target lokal dan latihan; eksekusi ke SUT menunggu izin | `docs/03-test-design/`, `docs/02-design/uat-*`, `performance-tests/`, `security-tests/` |
| **3c. Eksekusi: otomasi, regresi, API** | 10 Automation; 11 Regression; 12 API Testing | Robot Framework 31 *test* lulus pada siklus 1 dan 2; Postman/Newman 3 *request* (10 asersi) lulus; kontrak API data-driven | `automation/`, `api-tests/`, `execution-logs/` |
| **4. Pelaporan** | 15 Manajemen Bug; 16 Dokumentasi Pengujian | Katalog temuan (Bagian 7), README ini sebagai laporan, log harian, bukti; validasi praktisi QA masih tertunda (Bagian 8) | `docs/03-report/`, `logs/`, `evidence/` |

---

## 4. Tahap 1 — Perencanaan

### 4.1 Lingkup

**Diuji** (karakteristik mutu: *functional suitability*, *usability*, *performance efficiency*, *security*, *compatibility*, *reliability*, *data integrity*):

| ID | Fitur | Requirement | Prioritas |
| :--- | :--- | :--- | :---: |
| FT-001 | Beranda dan navigasi | FR-001 | Sedang |
| FT-002 | Portofolio | FR-002 | Sedang |
| FT-003 | Informasi layanan | FR-003 | Sedang |
| FT-004 | Paket dan harga, pemilihan paket | FR-004, FR-005 | Tinggi |
| FT-005 | Konsultasi AI (`/chat`) | FR-006, FR-007 | Tinggi |
| FT-006/007 | Checkout dan validasi formulir | FR-008 s.d. FR-011 | Tinggi |
| FT-008 | Login | FR-012 s.d. FR-014 | Tinggi |
| FT-009 | Pembayaran (Midtrans) | FR-015 | Tinggi |
| FT-010 | Portal internal dan pembatasan akses | FR-016 | Tinggi |
| NFR | Usability, kinerja, keamanan, kompatibilitas, responsivitas, reliabilitas, ketersediaan, integritas data | NFR-001 s.d. NFR-008 | Tinggi |

**Tidak diuji / berstatus Blocked** karena batas izin dan lingkungan:

* Pembayaran nyata melalui Midtrans dan simulasi pembayaran (`TC-018`).
* Akses portal tanpa hak akses (`TC-019`), karena butuh akun dan akses internal yang diizinkan.
* Pengujian kinerja, keamanan, reliabilitas, ketersediaan, dan integritas data terhadap produksi (`TC-021`, `TC-022`, `TC-025`, `TC-026`, `TC-027`).
* Pengiriman pesan ke `/chat` (menghindari pemakaian kuota AI pemilik) dan pengiriman apa pun ke `/checkout`; seluruh metode tulis diblokir oleh pengaman `ALLOW_WRITE=FALSE`.
* Menjalankan k6 dan ZAP terhadap SUT sebelum ada izin tertulis.

### 4.2 Etika dan izin

SUT adalah situs produksi pihak ketiga. Aturan yang diterapkan pada seluruh lalu lintas otomatis ke SUT:

* Hanya metode `GET` dan `HEAD`; metode lain diblokir oleh keyword `Ensure Request Is Allowed` kecuali `ALLOW_WRITE=1`.
* Jeda 1 detik antarpermintaan, `User-Agent` pengenal (`QA-Kelompok4-StudentTest/1.0`), laju permintaan tidak dinaikkan.
* Pengujian berhenti seketika pada status HTTP 403/429.
* Tidak ada pembayaran, pesanan, atau pesan AI sungguhan; tidak ada data pribadi nyata maupun kredensial di repositori (data uji bersifat sintetis, `automation/scripts/seed_data.py`).
* k6 menolak berjalan ke host produksi kecuali `OWNER_PERMISSION=yes`, dengan batas keselamatan 50 VU.
* **Status izin tertulis pemilik: belum diperoleh sampai D20.** Workflow eksekusi ke SUT di GitHub Actions mensyaratkan kotak izin pemilik dicentang, sehingga belum dijalankan.

### 4.3 Lingkungan

| Aspek | Rincian |
| :--- | :--- |
| Mesin uji | Lenovo LOQ 15 (RAM 16 GB), Windows 11 64-bit, PowerShell 5.1 |
| Bahasa dan runtime | Python 3.10.6, Node.js v26.13.1 / npm 11.20.0 |
| Otomasi | Robot Framework 7.5.1, robotframework-browser 20.6.0 (Playwright), robotframework-requests 0.9.7, robotframework-datadriver 1.11.2 |
| Unit/integrasi | pytest 9.2.0, pytest-cov 7.1.0 |
| API | Postman Collection, Newman 6.2.3, newman-reporter-htmlextra 1.23.1 |
| Kinerja dan keamanan | k6 v2.4.0, OWASP ZAP 2.17.x, pip-audit |
| Infrastruktur | Docker Desktop 29.9.3; sandbox lokal `127.0.0.1:3000` dengan `mysql:8.0.40` (`automation/docker-compose.sut.yml`) |
| SUT produksi | `https://wave-projects-center-id.vercel.app` (akses baca-saja) |
| Kode sumber SUT | Ada secara lokal untuk analisis struktur dan Docker, tetapi **tidak** dimasukkan ke repositori (di-*ignore* Git) |

Catatan: sandbox lokal berguna untuk pengujian lanjutan, tetapi pada D16 rencana uji validasi input dicatat belum bisa dijalankan karena sandbox untuk keperluan itu belum siap (Bagian 6.5).

### 4.4 Kriteria status dan severity

| Status | Definisi |
| :--- | :--- |
| Pass | Hasil aktual sama dengan yang diharapkan |
| Fail | Hasil aktual berbeda dari yang diharapkan; wajib ada laporan bug dan bukti |
| Blocked | Tidak dapat dijalankan karena prasyarat, izin, atau lingkungan belum tersedia; alasan dicatat |
| Not Executed | Sudah dirancang tetapi belum dijalankan |

Pemetaan status Robot ke status laporan (Cl. 5.3.4): `PASS → PASS`, `FAIL → FAIL`, `SKIP/NOT RUN → BLOCKED`.

| Severity / Prioritas | Definisi |
| :--- | :--- |
| Critical | Pemesanan gagal diproses, data pengguna terekspos, atau data pemesanan hilang |
| High | Fungsi penting salah atau menyesatkan (mis. harga atau validasi salah) |
| Medium | Fungsi sekunder salah atau pengalaman pengguna terganggu |
| Low | Kosmetik atau konten |

*Pass rate* = PASS / (PASS + FAIL); *Blocked* dan *Not Executed* tidak dihitung.

### 4.5 Kriteria masuk dan keluar

| | Kriteria | Kondisi |
| :--- | :--- | :---: |
| Masuk | Situs produksi dapat diakses dan lingkungan lokal dapat dibangun | Terpenuhi (D02 dan D03) |
| Masuk | Lingkungan, alat, dan versi tercatat (Bagian 4.3) | Terpenuhi (`evidence/ghatfani/d01/`) |
| Masuk | Izin tertulis pemilik untuk uji lanjutan (kinerja, keamanan, transaksi) | **Belum terpenuhi** |
| Keluar | Semua *test case* dieksekusi atau berstatus Blocked dengan alasan | **Belum terpenuhi:** pada `test-cases.md`, 7 Blocked dan 20 masih Not Executed (Bagian 7B, G-02) |
| Keluar | Setiap Fail punya laporan bug, saran, dan bukti | Terpenuhi (tidak ada Fail pada eksekusi otomatis) |
| Keluar | Tidak ada temuan Critical yang disembunyikan | Terpenuhi (tidak ada temuan Critical pada SUT dari pengujian yang dijalankan) |
| Keluar | Laporan dan bukti tersimpan; praktisi QA memvalidasi | **Sebagian:** laporan dan bukti ada, validasi QA belum (Bagian 8) |

### 4.6 Jadwal, sumber daya, dan risiko

| Rilis | Hari | Isi |
| :--- | :---: | :--- |
| `v0.1` | D07 | Perencanaan dan desain awal |
| `v0.2` | D14 | Desain uji, *framework*, strategi API |
| `v0.3` | D18 | Eksekusi, laporan bug, ringkasan uji |
| `v1.0.0` | D21 | Laporan final |

Kegiatan inti dan tanggal yang tercatat: Postman dan skema JSON (D13, 7 Desember), eksekusi Newman (D14, 8 Desember), siklus otomatis 1 (8 Desember) dan 2 (9 Desember), pengujian API portofolio *cycle* 1 dan 2 (10 dan 11 Desember), penyusunan bab laporan dan konsolidasi *keyword library* (D19 dan D20).

Sumber daya: 4 penguji (peran di Bagian 1), perangkat dan alat di Bagian 4.3.

`docs/01-planning/risk-register.csv` memuat 20 risiko: **3 Critical**, 11 High, 5 Medium, 1 Low. Risiko utama:

| ID | Modul | Risiko | Skor | Penanganan |
| :--- | :--- | :--- | :---: | :--- |
| R-008 | Checkout | Pemesanan gagal diproses | 20 (Critical) | *End-to-end testing*; ditunda sampai ada izin dan sandbox |
| R-013 | Security | Data sensitif pengguna terekspos | 20 (Critical) | Uji keamanan hanya dengan izin tertulis |
| R-020 | Data Integrity | Data pemesanan tidak tersimpan benar | 20 (Critical) | Uji integritas pada lingkungan yang diizinkan |
| R-006 | Checkout | Formulir menerima data kosong | 16 (High) | Uji negatif data-driven (`boundary_checkout.csv`) |
| R-007 | Checkout | Total harga tidak sesuai | 15 (High) | *Calculation testing* |
| R-012 | Login | Kredensial tidak valid diterima | 15 (High) | Uji autentikasi negatif |
| R-018 | Availability | Situs tidak dapat diakses | 15 (High) | Uji ketersediaan terjadwal |

Risiko proyek tambahan:

| Risiko | Dampak | Penanganan |
| :--- | :--- | :--- |
| Izin pemilik belum ada | Kinerja, keamanan, dan transaksi tidak dapat diuji pada SUT | Target lokal dan latihan; pengaman di skrip; izin diminta lewat QA Lead |
| SUT produksi berubah tanpa pemberitahuan | Hasil hanyalah foto pada waktu eksekusi | Dua siklus berulang dengan perintah identik; perbandingan otomatis |
| Respons AI tidak deterministik | Isi jawaban tidak bisa diverifikasi tepat | Verifikasi hanya keberadaan dan perilaku elemen UI |
| Tim hanya 4 orang dan 21 hari | Cakupan terbatas | Prioritas berdasarkan skor risiko |

---

## 5. Tahap 2 — Desain *Test Case*

* **Notasi:** dua lapis *keyword* sesuai 29119-5. Lapisan antarmuka (*Test Interface Layer*, keyword sederhana): 23 keyword pada `keyword-library/interface/` (`web`, `api`, `reporting`). Lapisan domain (keyword komposit): 16 keyword pada `keyword-library/domain/` (`auth`, `consultation`, `order`, `route-contract`). Total 39 keyword diekspor ke `keywords.domain.json` dan `keywords.interface.json`. Konvensi penamaan (kata kerja imperatif; keyword *Verification* diawali `Verify`) diperiksa otomatis oleh `automation/scripts/validate_kwd.py`.
* **Rantai keterlacakan:** `Requirement → Test Condition → Test Case → Keyword Test Case → Keyword Library → Resource Robot Framework`.
* **Teknik:** pengujian *black-box* (skenario sistem, input valid, tidak valid, kosong), analisis *gray box* (`docs/02-design/graybox-analysis.md`, pengamatan lalu lintas DevTools), *boundary* dan negatif data-driven (`test-data/boundary_checkout.csv`, 15 kasus), uji kontrak API (`test-data/api_routes.csv` 5 kasus; `api_json_endpoints.csv` 3 kasus), serta model referensi *business rules* untuk unit test.
* **Daftar lengkap:** `docs/03-test-design/test-cases.md` (19 fungsional dan 8 nonfungsional), `test-cases/keyword-test-cases/` (27 KTC), `docs/02-design/test-conditions.md` (24 kondisi, `TCN-011` s.d. `TCN-034` dipakai oleh *test case*).

### Keterlacakan fitur ke *test case* dan otomasi

| Fitur | Requirement | *Test case* | Status pada spesifikasi | Otomasi terkait (hasil) |
| :--- | :--- | :--- | :---: | :--- |
| Beranda dan navigasi | FR-001 | `TC-001` | Not Executed | Kontrak rute `/` GET dan HEAD (Pass); smoke Robot (Pass) |
| Portofolio | FR-002 | `TC-002` | Not Executed | `GET /api/v1/portfolios`: `ART-API-01`–`04` (Pass, dua siklus), Newman `API-001` (Pass) |
| Layanan | FR-003 | `TC-003` | Not Executed | `GET /api/v1/settings`: Newman `API-002` (Pass) |
| Paket dan harga | FR-004, FR-005 | `TC-004`, `TC-005` | Not Executed | `GET /api/v1/packages`: Newman `API-003` dengan validasi skema (Pass) |
| Konsultasi AI | FR-006, FR-007 | `TC-006`–`TC-008` | Not Executed | Kontrak rute `/chat` GET (Pass); pengiriman pesan sengaja tidak diotomasi |
| Checkout dan validasi form | FR-008 s.d. FR-011 | `TC-009`–`TC-014` | Not Executed | Kontrak rute `/checkout` GET (Pass); 15 kasus negatif data-driven (Pass) |
| Login | FR-012 s.d. FR-014 | `TC-015`–`TC-017` | Not Executed | `auth_validation.robot` (3 test, baru *dry-run*) |
| Pembayaran | FR-015 | `TC-018` | Blocked | - |
| Pembatasan akses portal | FR-016 | `TC-019` | Blocked | - |
| Nonfungsional | NFR-001 s.d. NFR-008 | `TC-020`–`TC-027` | `TC-021`, `TC-022`, `TC-025`–`TC-027` Blocked; sisanya Not Executed | k6 dan ZAP pada target lokal dan latihan (bukan SUT) |

Matriks resmi: `docs/02-design/traceability-matrix.csv`. Semua nilai pada kolom Status di atas dikutip dari spesifikasi; sinkronisasi dengan hasil otomasi dicatat sebagai tindak lanjut (Bagian 7B, G-02).

---

## 6. Tahap 3 — Eksekusi dan Hasil

### 6.1 Ringkasan hasil

| Kategori | Metode / Alat | Total | Pass | Fail | Blocked | Pass rate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Unit | pytest: 3 sanity lingkungan dan 16 *business rules* (model referensi) | 19 | 19 | 0 | 0 | 100% |
| Integrasi | pytest baca-saja ke SUT (3 kontrak API dan 5 kontrak rute/aset) | 8 | 8 | 0 | 0 | 100% |
| Otomasi UI, API, negatif | Robot Framework, siklus 1 (8 Des 2026) | 31 | 31 | 0 | 0 | 100% |
| Otomasi regresi | Robot Framework, siklus 2 (9 Des 2026) | 31 | 31 | 0 | 0 | 100% |
| API (Postman) | Newman: 3 *request*, 10 asersi | 3 | 3 | 0 | 0 | 100% |
| API portofolio | `ART-API-01`–`04`, siklus 1 (10 Des) dan 2 (11 Des) | 4 + 4 | 8 | 0 | 0 | 100% |
| **Subtotal otomatis (siklus 1)** | **Unit + integrasi + Robot** | **58** | **58** | **0** | **0** | **100%** |
| *Test case* sistem manual | `docs/03-test-design/test-cases.md` | 27 | - | - | 7 | belum dihitung (20 Not Executed) |
| Kinerja SUT | k6 | - | - | - | - | tidak dijalankan (izin) |
| Keamanan SUT | ZAP | - | - | - | - | tidak dijalankan (izin) |

> **Catatan lingkungan:** semua hasil otomatis terhadap SUT adalah hasil produksi dengan akses baca-saja. Karena SUT berubah di luar kendali tim, hasilnya merupakan foto pada waktu eksekusi.

### 6.2 Rekap per suite otomatis

| Suite | Isi | Test | Pass | Fail |
| :--- | :--- | :---: | :---: | :---: |
| `automation/suites/smoke/smoke.robot` | Halaman utama, navigasi, elemen kunci | 5 | 5 | 0 |
| `automation/suites/functional/negative_dd.robot` | Uji batas dan negatif data-driven dari `boundary_checkout.csv` | 15 | 15 | 0 |
| `api-tests/robot/api_spike.robot` | *Spike* API dan pengaman metode tulis | 3 | 3 | 0 |
| `api-tests/robot/api_dd.robot` | Kontrak rute HTTP (DataDriver) | 5 | 5 | 0 |
| `api-tests/robot/api_json_dd.robot` | Kontrak endpoint JSON publik (DataDriver) | 3 | 3 | 0 |
| **Total** | | **31** | **31** | **0** |

Suite lain (`automation/suites/regression/regression_core.robot` 4 test, `automation/validation/auth_validation.robot` 3 test) baru divalidasi lewat *dry-run* dan tidak termasuk dalam 31 test di atas. `demo_failure.robot` sengaja gagal untuk membuktikan tangkapan layar otomatis dan dikecualikan dari siklus.

**Kontrak rute (siklus 1):**

| Rute | Metode | Diharapkan | Hasil | Waktu (ambang < 10 s) |
| :--- | :---: | :---: | :--- | :---: |
| `/` | GET | 200 | Pass (200, `text/html`) | 7,22 s |
| `/chat` | GET | 200 | Pass (200, `text/html`) | 1,22 s |
| `/checkout` | GET | 200 | Pass (200, `text/html`) | 1,24 s |
| `/` | HEAD | 200 | Pass (200) | 2,28 s |
| `/halaman-tidak-ada-qa-kelompok4` | GET | 404 | Pass (404) | 3,13 s |

**Kontrak JSON:** `/api/v1/portfolios` (2,89 s), `/api/v1/settings` (1,89 s), dan `/api/v1/packages` (1,62 s) lulus pemeriksaan status 200, tipe konten JSON, dan struktur. Laporan Newman (8 Desember 2026): 3 *request*, 10 asersi, 0 gagal, rata-rata respons 3,6 s (`api-tests/results/newman-report.html`). Pada pengujian API portofolio, 4 *record* tervalidasi memenuhi atribut wajib dan tipe data.

### 6.3 Otomasi, regresi, dan CI

**Arsitektur.** KTC → keyword Domain → keyword Test Interface → pustaka teknis (Robot Framework, Browser/Playwright, RequestsLibrary, DataDriver). Setiap *test* memakai konteks browser baru; kegagalan menghasilkan tangkapan layar otomatis (`Finish Test With Evidence`).

**Siklus dan regresi.**

| Siklus | Tanggal | Total | Pass | Fail | Blocked | Sumber |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | 8 Des 2026 | 31 | 31 | 0 | 0 | `execution-logs/automation-cycle1.csv` |
| 2 | 9 Des 2026 | 31 | 31 | 0 | 0 | `execution-logs/automation-cycle2.csv` |

Perbandingan oleh `automation/scripts/compare_cycles.py`: 31 stabil; 0 diperbaiki; 0 regresi; 0 masih gagal; 0 baru; 0 hilang. Hasil triase: 0 bug SUT, 0 *test defect*, 0 *flaky* (pengulangan `--rerunfailed` disiapkan tetapi tidak terpakai karena tidak ada kegagalan). Pada SUT pihak ketiga, "regresi" dapat berarti SUT berubah atau *locator* rapuh, bukan otomatis cacat nyata.

**CI/CD (GitHub Actions).**

| Workflow | Pemicu | Fungsi |
| :--- | :--- | :--- |
| `.github/workflows/ci-unit.yml` | *push* ke `develop`, PR ke `develop`/`main` | Menjalankan pytest unit dengan laporan cakupan |
| `.github/workflows/regression.yml` | PR pada jalur `automation/**` | *Dry-run* Robot (validasi sintaks tanpa akses ke SUT) |
| `.github/workflows/regression.yml` | `workflow_dispatch` manual | Eksekusi `smoke`/`regression`/`full` ke SUT; mensyaratkan izin pemilik dicentang |

Tidak ada jadwal otomatis (*cron*); grup `concurrency` mencegah eksekusi paralel ke SUT. Karena izin belum ada, siklus 1 dan 2 dijalankan lokal dengan perintah identik, bukan lewat GitHub Actions.

### 6.4 Kinerja (k6)

Skrip `baseline.js`, `load.js`, `stress.js`, `spike.js` memakai bobot rute `/`:`/chat`:`/checkout` = 5:3:2, ambang `http_req_failed < 1%` dan `p(95) < 2000 ms` (usulan teknis awal tim, perlu disepakati dengan pemilik). Karena izin belum ada, skrip hanya diverifikasi pada target lokal (`python -m http.server`). **Angka berikut mengukur laptop lokal, bukan Wave Projects.**

| Skenario | VU maks | Request | Rata-rata | p(95) | Galat |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Baseline | 1 | 7 | 17,92 ms | 64,83 ms | 0% |
| Load | 5 | 203 | 4,45 ms | 8,29 ms | 0% |
| Stress | 10 | 464 | 4,29 ms | 7,55 ms | 0% |
| Spike | 10 | 515 | 4,60 ms | 7,86 ms | 0% |

Berkas `sut-*-summary.json` belum ada. Analisis: `performance-tests/analysis.md`.

### 6.5 Keamanan

| Aktivitas | Target | Status | Hasil |
| :--- | :--- | :--- | :--- |
| ZAP *baseline* (pasif, v2.17.x) | OWASP Juice Shop pada jaringan Docker privat | Selesai | 8 alert: 0 High, 2 Medium, 3 Low, 3 Informational |
| ZAP terhadap SUT | Wave Projects | **Tidak dilakukan** (belum ada izin tertulis) | - |
| `pip-audit` | Dependensi Python tim | Selesai | `filelock` 4.1.0 memiliki 44 kerentanan; saran perbarui paket |
| Validasi input manual (XSS, SQLi, *header*, *cookie*, JWT) | Wave Projects | Hanya dirancang; seluruh *test case* `NOT RUN` | `security-tests/manual/input-validation.md` |

Temuan ZAP pada Juice Shop (tidak adanya `Content-Security-Policy`, CORS longgar, header COEP/COOP hilang) **bukan** temuan terhadap SUT; hasil ini hanya menunjukkan alat dan alur triase siap dipakai. Rincian teknis yang dapat dieksploitasi tidak dicantumkan di README; lihat `security-tests/zap/`.

### 6.6 Cara menjalankan

```powershell
# Persiapan (Windows/PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r automation/requirements.txt
rfbrowser init

# Unit test (tanpa jaringan)
cd unit-integration
pytest unit --cov --cov-config=.coveragerc --cov-report=term-missing

# Integrasi baca-saja ke SUT (jeda 1 detik antar request)
pytest integration -m "integration and not write" -rA
cd ..

# Smoke Robot (baca-saja); tambahkan -DryRun untuk validasi sintaks saja
.\automation\run.ps1

# Siklus penuh, tanpa demo-fail dan tanpa tes tulis
robot --exclude demo-fail --exclude write --metadata Cycle:1 automation/suites api-tests/robot

# Postman/Newman
npm install
npx newman run api-tests/postman/collection.json
```

Variabel penting: `SUT_BASE_URL`, `ALLOW_WRITE` (default tidak aktif), `THROTTLE_SECONDS` (default 1.0), `BASE_URL`, `HEADLESS`, `TIMEOUT`. Pengujian k6 ke produksi mensyaratkan `OWNER_PERMISSION=yes` dan **tidak boleh** dijalankan sebelum izin tertulis ada.

### 6.7 UAT dan regresi (catatan tambahan)

* **UAT:** skenario bisnis, kriteria penerimaan, dan data UAT telah dirancang (`docs/02-design/uat-business-scenarios.md`, `uat-test-data-review.md`, `test-data/uat/`). **Eksekusi UAT dan *sign-off* pemilik belum dilakukan.**
* **Regresi:** *suite* regresi inti dirancang di `docs/02-design/core-regression-test-suite.md` dan `change-impact-analysis.md`; regresi otomatis siklus 1 dan 2 stabil (Bagian 6.3). *Retest* bug belum diperlukan karena tidak ada bug.

---

## 7. Tahap 4 — Pelaporan Temuan

### A. Temuan pada SUT Wave Projects

Dari seluruh pengujian yang dijalankan terhadap SUT (31 test Robot, 8 integrasi, 3 *request* Newman, 4 pemeriksaan API portofolio), **tidak ditemukan defect (0 Fail, 0 bug)**. Ini berlaku hanya untuk lingkup baca-saja; fitur inti (AI Chat, checkout, autentikasi, pembayaran), kinerja, dan keamanan SUT **belum teruji**, sehingga tidak dapat disimpulkan bebas cacat.

### B. Temuan pada artefak dan lingkungan tim

| ID | Ringkasan | Dampak | Saran | Status |
| :--- | :--- | :--- | :--- | :---: |
| **G-01** | README awal repositori menyebut objek uji RealWorld Conduit, padahal seluruh dokumen dan eksekusi memakai Wave Projects Center.ID | Pembaca salah mengira objek uji | Diperbaiki oleh README ini | Selesai |
| **G-02** | Status 20 *test case* di `test-cases.md` masih Not Executed, padahal sebagian perilakunya sudah tercakup otomasi | Pelaporan tidak sinkron | Perbarui status dan pemetaan hasil otomasi ke `TC-xxx` | Open |
| **G-03** | Jumlah keyword berbeda: ekspor JSON 39 (16 domain + 23 interface), sedangkan dokumen gabungan D19 mencatat 45 (22 domain + 23 interface) | Dokumentasi dan implementasi tidak konsisten | Sinkronkan `keyword-library.md` dengan JSON | Open |
| **G-04** | Resource Robot untuk domain *consultation* dan *order* belum diimplementasikan; `regression_core.robot` dan `auth_validation.robot` baru *dry-run* | Cakupan otomasi alur inti terbatas | Implementasi setelah izin dan lingkungan aman tersedia | Open |
| **G-05** | Validasi skema Annex G belum dilakukan karena `kwd_schema.json` resmi belum tersedia; pemetaan `annexg-mapping.json` masih identitas sementara | Kesesuaian Annex G belum dapat dinyatakan | Peroleh skema resmi, jalankan `validate_kwd.py` | Open |
| **G-06** | Cakupan kode unit terukur sebagai `No data to report` (fungsi referensi di luar jalur `.coveragerc`); kode sumber SUT tidak ada di repositori | Tidak ada angka *coverage* | Arahkan `.coveragerc` atau gunakan kode sumber lokal | Open |
| **G-07** | Tabel F.4 (keyword ke prosedur uji) tidak lengkap karena dokumen *Test Procedure* belum ada | Keterlacakan tidak penuh | Susun *Test Procedure* | Open |
| **G-08** | Perbedaan NIM Fiyado: `231011402181` (`docs/02-design/requirements-inventory.md`) vs `231011400095` (sampul laporan progres) | Identitas tidak konsisten | Samakan; README ini memakai NIM pada sampul laporan | Open |
| **S-01** | `pip-audit`: `filelock` 4.1.0 memiliki 44 kerentanan pada lingkungan tim | Risiko rantai pasok pada alat uji | `pip install --upgrade "filelock>=4.3.0"` dan perbarui `requirements.txt` | Open |
| **G-09** | Izin tertulis pemilik belum ada | Kinerja, keamanan, dan transaksi tidak dapat diuji pada SUT | Ajukan permintaan izin dengan jendela waktu dan ambang beban | Open |

### C. Deviasi dari rencana dan keterbatasan

1. Pengujian kinerja dan keamanan hanya pada target lokal dan latihan; hasilnya tidak mewakili SUT.
2. Alur konsultasi AI dan pemesanan tidak diuji *end-to-end* (dampak: cakupan fungsional inti terbatas pada UI baca-saja dan kontrak `GET`/`HEAD`).
3. Respons AI tidak deterministik sehingga verifikasi dibatasi pada keberadaan elemen UI.
4. Hanya dua siklus dalam rentang dua hari; angka stabilitas belum signifikan secara statistik.
5. Siklus otomatis dijalankan pada satu mesin dan belum pada CI maupun mesin anggota lain; verifikasi reproduksibilitas dijadwalkan pada D21.
6. Unit test pada tahap ini menguji model referensi *business rules* (`business_rules_reference.py`), bukan kode SUT, karena kode sumber SUT tidak tersedia di repositori.
7. Folder `bug-reports/` dan `uat/` serta `docs/03-report/laporan-final.pdf` yang direncanakan pada README awal belum ada karena belum ada bug dan UAT belum dieksekusi.
8. Daftar 27 KTC dan 27 *test case* adalah rancangan awal yang masih menunggu *review*.

---

## 8. Validasi Praktisi QA

* **Status:** belum dilaksanakan. Pada `docs/04-interview/candidate-list.md`, seluruh calon narasumber masih berstatus *Belum dihubungi*. Bab 8 mencatat belum ada masukan tertulis dari validator sampai D20.
* **Rencana:** wawancara oleh QA Lead (dengan Fitrah sebagai pencatat) dan pengiriman paket validasi pada D19.
* **Isi yang diisi setelah wawancara:**

| Item | Isi |
| :--- | :--- |
| Narasumber | Muhammad Bilal. QA Engineer,SDET,Software Tester. Pengalaman 5 Tahun |
| Tanggal wawancara | 05-12-2026 |
| Masukan utama dan tindak lanjut | Perbanyak Melakukan Test Case |
| Perubahan severity / skenario tambahan | **Perubahan severity:** Menaikkan tingkat severity risiko/temuan pada alur `/checkout` dan validasi input kritis dari *Medium* ke *High* karena berdampak langsung pada proses transaksi; menyesuaikan ekspektasi verifikasi pada `/chat` agar berfokus pada ketersediaan elemen UI (bukan teks jawaban AI yang nondeterministik). **Skenario tambahan:** Penambahan uji *negative/boundary* (input kosong, panjang ekstrem, karakter khusus) berbasis *data-driven*, verifikasi respons saat terjadi pembatasan laju (*rate limit* HTTP `403`/`429`), serta pengecekan pasif *security headers* tanpa mengubah data produksi. |

### Kesimpulan

Pada lingkup baca-saja, SUT Wave Projects Center.ID stabil: 58 dari 58 pengujian otomatis (unit, integrasi, Robot siklus 1) lulus, siklus 2 menunjukkan 31 dari 31 stabil tanpa regresi, dan Newman melaporkan 10 dari 10 asersi lulus. Namun fitur berisiko tertinggi (checkout, pembayaran, AI Chat, autentikasi) serta kinerja dan keamanan SUT **belum teruji** karena izin tertulis pemilik belum ada. Prioritas tindak lanjut:

1. **Izin pemilik:** ajukan permintaan tertulis dengan jendela waktu dan ambang beban agar `TC-018`, `TC-019`, `TC-021`, `TC-022`, `TC-025`–`TC-027` dapat dibuka dari Blocked.
2. **Sinkronisasi dokumentasi:** perbarui status 27 *test case*, jumlah keyword, dan keterlacakan (G-02, G-03, G-07, G-08).
3. **Cakupan otomasi:** implementasi resource *consultation* dan *order*, jalankan `regression_core.robot` dan `auth_validation.robot` (G-04).
4. **Validasi dan penutupan:** lakukan wawancara dan validasi praktisi QA, isi bagian Kontribusi Anggota dari `git shortlog -sn` dan daftar PR, lalu tandai `v1.0.0` (D21).

---

## 9. Referensi

1. **ISO/IEC/IEEE 29119-5:2024**, *Software and systems engineering — Software testing — Part 5: Keyword-driven testing*, Dec. 2024.
2. **ISO/IEC/IEEE 29119-2**, *Software testing — Part 2: Test processes* (dasar pemetaan STLC, `docs/01-planning/stlc-mapping.md`).
3. **ISO/IEC/IEEE 29119-3:2021**, *Software testing — Part 3: Test documentation* (dasar templat dokumentasi pengujian).
4. Dokumentasi resmi Robot Framework, Browser library (Playwright), RequestsLibrary, dan DataDriver.
5. Dokumentasi resmi k6 (`grafana/k6`), OWASP ZAP, Postman/Newman, dan `pip-audit`.
6. OWASP Juice Shop, *RealWorld* (gothinkster), dan Restful-Booker sebagai kandidat SUT dan target latihan (`docs/01-planning/sut-evaluation.md`).
7. [isi jurnal rujukan dari folder `Referensi Jurnal/` dengan format IEEE]

---

## 10. Kelengkapan Bukti Screenshot

Bukti disimpan per anggota dan per hari pada `evidence/<kode>/dXX/` dan dirujuk dari log harian di `logs/daily/<kode>/dXX.md`.

| Anggota | Hari dengan bukti | Berkas | Isi bukti |
| :--- | :--- | :---: | :--- |
| Doni (`doni`) | D01, D02 | 2 | Bukti penataan repositori awal |
| Fiyado (`fy`) | D01 s.d. D12 | 57 | Observasi SUT, risiko, jaringan DevTools, *business rules*, data uji, UAT, traceability |
| Fitrah (`fitrah`) | D01, D02, D05, D10–D20 | 36 | Postman/Newman, analisis kinerja, uji API portofolio, *keyword library*, Bab 5 dan 6 |
| Ghatfani (`ghatfani`) | D01 s.d. D20 | 142 | Versi *toolchain*, pytest, CI, Robot (`log.html`, `report.html`, `output.xml`), k6, ZAP, perbandingan siklus |

Bukti utama otomasi: `evidence/ghatfani/d17/` (siklus 1), `evidence/ghatfani/d18/` (siklus 2 dan perbandingan), `evidence/ghatfani/d11/demo-fail/` (bukti tangkapan layar saat gagal). Log harian Doni baru tersedia untuk D01 dan D02.

---

## 11. Kesesuaian dengan Modul 1–16

Penilaian jujur terhadap isi repositori per modul. **Selesai** berarti ada artefak dan hasilnya. **Selesai (lingkup izin)** berarti seluruh yang boleh diuji sudah dikerjakan dan sisanya terbatas oleh izin. **Sebagian** berarti artefak ada tetapi hasil eksekusi belum lengkap. **Belum** berarti belum dikerjakan.

| Pertemuan | Materi | Status | Bukti di repositori | Yang belum / catatan |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Pengantar Testing dan QA | Selesai | Bagian 1 dan 4; `docs/01-planning/` | - |
| 2 | Tahapan Testing dan QA | Selesai | `stlc-mapping.md`, `roles-raci.md`, Bagian 3 dan 4 | - |
| 3 | Strategi pengujian (White Box) | Sebagian | `unit-strategy.md`, `business-rules-*`, `graybox-analysis.md` | Kode sumber SUT tidak ada di repositori; belum ada *coverage* kode SUT |
| 4 | Black Box dan Gray Box | Selesai | 27 *test case*, 24 kondisi uji, analisis *gray box*, 15 kasus *boundary* | Status eksekusi manual belum diperbarui (G-02) |
| 5 | Unit Testing | Selesai (lingkup model referensi) | 19 test pytest lulus | Cakupan kode belum terukur (G-06) |
| 6 | Integration Testing | Selesai (lingkup izin) | 8 test integrasi baca-saja lulus; `integration-test-design.md` | Integrasi ke database atau Midtrans nyata di luar izin |
| 7 | Fungsional dan Non-Fungsional | Selesai | Bagian 5; 19 fungsional dan 8 nonfungsional dirancang | Eksekusi nonfungsional pada SUT Blocked |
| 8 | System Testing | Sebagian | 27 skenario sistem (`system-test-scenarios.md`), kontrak rute lulus | Eksekusi manual alur inti belum dilakukan |
| 9 | UAT | Sebagian | Skenario, kriteria, dan data UAT dirancang | Eksekusi UAT dan *sign-off* pemilik belum |
| 10 | Otomatisasi | Selesai | Robot Framework, 31 test lulus, 39 keyword, CI | Resource *consultation* dan *order* belum dikodekan |
| 11 | Regresi | Selesai | Siklus 1 dan 2, 31 stabil, 0 regresi; `compare_cycles.py` | Belum ada *retest* bug (tidak ada bug) |
| 12 | API Testing | Selesai (lingkup izin) | Postman/Newman (10 asersi), Robot data-driven, `ART-API-01`–`04` | Endpoint tulis (`chat/send`, `orders/checkout`) tidak diuji |
| 13 | Performa | Sebagian | Skrip k6 dan swa-uji lokal | Belum ada hasil pada SUT (izin) |
| 14 | Keamanan | Sebagian | ZAP pada Juice Shop, `pip-audit`, rencana validasi input | Belum ada uji pada SUT (izin); *test case* manual `NOT RUN` |
| 15 | Manajemen Bug | Sebagian | Katalog temuan (Bagian 7); templat Issue di `.github/ISSUE_TEMPLATE/bug_report.md` | Tidak ada bug SUT; folder `bug-reports/` belum ada |
| 16 | Dokumentasi Pengujian | Sebagian | README ini, 4 bab laporan, log harian, bukti | Bab laporan lain, validasi QA, dan `laporan-final.pdf` belum |

**Kesimpulan penilaian:** seluruh 16 modul sudah memiliki padanan pekerjaan. Modul 1, 2, 4, 5, 6, 7, 10, 11, dan 12 berstatus Selesai atau Selesai (lingkup izin). Modul 3, 8, 9, 13, 14, 15, dan 16 berstatus Sebagian karena eksekusi pada SUT dibatasi izin pemilik yang belum diperoleh, validasi praktisi QA belum dilakukan, dan sebagian dokumen final masih disusun. Setelah izin diperoleh dan tindak lanjut pada Bagian 7B selesai, status modul-modul tersebut dapat dinaikkan.

---

## Kontribusi Anggota

> Diisi pada D21 dari `git shortlog -sn` dan daftar PR.

| Anggota | Jumlah commit | PR | Ringkasan kontribusi |
|---|---|---|---|
| Doni Nasution | `<commit>` | `<#PR>` | QA Lead / Test Manager: manajemen repositori & rilis, *Test Plan*, manajemen cacat (*bug reports*), UAT, wawancara QA, dan kompilasi laporan akhir. |
| Fiyado Yudha Witama | `<commit>` | `<#PR>` | Domain Expert [D.2]: spesifikasi alur bisnis SUT, *workload model* uji kinerja, validasi domain keyword, dan log eksekusi. |
| Fitrah Gisma Ripan | `<commit>` | `<#PR>` | Test Designer [D.3]: perancangan *test case*, matriks ketertelusuran (*traceability matrix*), dan spesifikasi *Domain/Interface keyword* (`keyword-library/`). |
| Ghatfani Muhammad Ilham | `<commit>` | `<#PR>` | Test Automation Expert [D.4]: framework Robot Framework dua lapis, uji API & `pytest` (*unit/integration*), skrip validasi JSON, CI GitHub Actions, uji `k6` & `OWASP ZAP`, serta dokumentasi *How to run*. |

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
