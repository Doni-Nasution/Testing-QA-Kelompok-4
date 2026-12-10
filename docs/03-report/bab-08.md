# BAB 8. Otomasi Pengujian dan Pengujian Regresi

> Penulis: Ghatfani Muhammad Ilham (Test Automation Expert). Standar acuan: ISO/IEC/IEEE 29119-5:2024 (Keyword-Driven Testing).
> Semua angka pada bab ini bersumber dari `execution-logs/` dan `automation/results/`; rujukan bukti ditulis di setiap tabel.

## 8.1 Tujuan dan Ruang Lingkup
Bab ini menjelaskan otomasi pengujian fungsional (web dan kontrak API baca-saja) pada SUT Wave Projects (`https://wave-projects-center-id.vercel.app`) dengan pendekatan *keyword-driven*, serta bagaimana pengujian regresi dijalankan dan dibandingkan antar siklus.

Cakupan otomasi dibatasi oleh sifat SUT: situs produksi milik pihak ketiga dengan fitur konsultasi AI (`/chat`) dan pemesanan (`/checkout`). Otomasi hanya melakukan akses **baca saja** (navigasi dan verifikasi). Pengiriman pesan ke `/chat` dan pengiriman pesanan di `/checkout` **tidak diotomasi** pada lingkungan produksi (lihat 8.9).

## 8.2 Arsitektur Keyword-Driven
Arsitektur mengikuti dua lapis sebagaimana dirujuk dari ISO/IEC/IEEE 29119-5:2024 (Cl.7.2.8/`<..>` Domain Layer, Cl.7.3.2 Test Interface Layer; nomor subklausul Domain Layer masih menunggu verifikasi dari salinan resmi):

| Lapis | Isi | Lokasi |
|---|---|---|
| Test case (KTC) | Prosedur uji yang hanya memanggil keyword | `automation/suites/`, `api-tests/robot/` |
| Domain Layer (komposit) | Keyword bermakna bisnis | `automation/resources/domain/`, `keyword-library/domain/` |
| Test Interface Layer (sederhana) | Keyword aksi dan verifikasi pada UI/API | `automation/resources/interface/`, `keyword-library/interface/` |
| Pustaka teknis | Robot Framework, Browser (Playwright), RequestsLibrary, DataDriver | `automation/requirements.txt` |

Konvensi penamaan: kata kerja imperatif (Annex A); keyword Verification selalu diawali `Verify`; keyword Navigation tidak boleh diawali `Verify`. Konvensi ini diperiksa otomatis oleh `automation/scripts/validate_kwd.py`.

## 8.3 Keyword Library
Ringkasan (sumber: `evidence/ghatfani/d19/build-output.txt` dan `evidence/ghatfani/d19/validate-project.txt`):

| Layer | Jumlah keyword | Dokumen |
|---|---|---|
| Domain | 16 | `keyword-library/domain/*.md` |
| Test Interface | 23 | `keyword-library/interface/*.md` |

Library diekspor ke JSON (`keyword-library/keywords.domain.json` dan `keyword-library/keywords.interface.json`, total 39 keyword). Status validasi terhadap skema Annex G: **belum dilakukan karena `keyword-library/kwd_schema.json` dari standar resmi belum tersedia** (`skema: missing` pada `validate_kwd.py`). Pemetaan nama field pada `keyword-library/annexg-mapping.json` masih bersifat identitas sementara sehingga kesesuaian Annex G belum dinyatakan.

## 8.4 Implementasi Suite
| Suite | Isi | Jumlah test | Tag utama |
|---|---|---|---|
| `automation/suites/smoke/smoke.robot` | Pemeriksaan halaman utama, navigasi, elemen kunci | 5 | `smoke`, `feature-*`, `ktc-*` |
| `automation/suites/functional/negative_dd.robot` | Uji batas dan input negatif (data-driven) | 15 | `boundary`, `data-driven`, `negative` |
| `api-tests/robot/api_spike.robot` | Spike API dan guard metode tulis | 3 | `api` |
| `api-tests/robot/api_dd.robot` | Kontrak rute HTTP (data-driven, DataDriver) | 5 | `api`, `data-driven` |
| `api-tests/robot/api_json_dd.robot` | Kontrak endpoint JSON publik (data-driven) | 3 | `api`, `data-driven` |
| `automation/suites/demo/demo_failure.robot` | Kegagalan sengaja untuk membuktikan tangkapan layar | 1 | `demo-fail` (dikecualikan dari siklus) |

Fitur pendukung:
- **Isolasi:** konteks browser baru per test; browser digunakan ulang dalam satu sesi.
- **Bukti kegagalan otomatis:** `Finish Test With Evidence` (teardown) mengambil tangkapan layar saat gagal (dibuktikan pada `evidence/ghatfani/d11/demo-fail/`).
- **Konfigurasi:** `BASE_URL`, `HEADLESS`, `TIMEOUT` dari variabel lingkungan (`automation/resources/config.resource`).
- **Pengaman:** `Ensure Request Is Allowed` memblokir metode selain GET/HEAD/OPTIONS kecuali `ALLOW_WRITE=1`; jeda antarpermintaan 1 detik; User-Agent pengenal (`QA-Kelompok4-StudentTest/1.0`).

## 8.5 Strategi Data
Data bersifat sintetis: `automation/scripts/seed_data.py` menghasilkan CSV lokal (`test-data/uat/`) dengan seed tetap sehingga hasil dapat direproduksi. Skrip tidak menulis ke SUT. Data kontrak rute berada di `test-data/api_routes.csv` (5 kasus), data endpoint JSON di `test-data/api_json_endpoints.csv` (3 kasus), dan data uji negatif di `test-data/boundary_checkout.csv` (15 kasus). Tidak ada data pribadi nyata maupun kredensial di repositori.

## 8.6 Integrasi Berkelanjutan (CI/CD)
| Workflow | Pemicu | Fungsi |
|---|---|---|
| `.github/workflows/ci-unit.yml` | push / pull request | Menjalankan pytest unit dengan laporan cakupan |
| `.github/workflows/regression.yml` | PR (jalur `automation/**`) | Dry-run Robot (`--dryrun`, validasi sintaks tanpa akses ke SUT) |
| `.github/workflows/regression.yml` | `workflow_dispatch` manual | Eksekusi suite `smoke` / `regression` / `full` ke SUT |

Pengendalian risiko: tidak ada jadwal otomatis (cron); eksekusi ke SUT mensyaratkan kotak **izin pemilik** dicentang dan URL berawalan `https://`; grup `concurrency` mencegah eksekusi paralel ke SUT. Status izin pemilik: **belum ada (masih menunggu konfirmasi pemilik SUT melalui QA Lead Doni Nasution)**. Karena belum ada izin tertulis pemilik, eksekusi siklus 1 dan 2 dilakukan secara lokal (*read-only*) dengan perintah identik, bukan melalui GitHub Actions.

## 8.7 Eksekusi Siklus
Perintah baku: `robot --exclude demo-fail --exclude write --metadata Cycle:<n> ...` (lihat `automation/run.ps1` dan `automation/results/summary-cycle1.md`). Hasil dikonversi ke CSV oleh `automation/scripts/robot_to_log.py` dengan pemetaan `PASS -> PASS`, `FAIL -> FAIL`, `SKIP/NOT RUN -> BLOCKED` (Cl.5.3.4).

| Siklus | Tanggal | Total | PASS | FAIL | BLOCKED | Sumber |
|---|---|---|---|---|---|---|
| 1 | 2026-12-08 | 31 | 31 | 0 | 0 | `execution-logs/automation-cycle1.csv` |
| 2 | 2026-12-09 | 31 | 31 | 0 | 0 | `execution-logs/automation-cycle2.csv` |

Pengulangan otomatis atas test gagal (`--rerunfailed`) disiapkan untuk membedakan kegagalan **flaky** dari **persisten**: 0 test gagal pada run utama sehingga 0 test lolos pada pengulangan dan 0 tetap gagal (`automation/results/summary-cycle1.md` Bagian 2).

## 8.8 Analisis Regresi
Perbandingan siklus 1 dan 2 dilakukan oleh `automation/scripts/compare_cycles.py` dengan kunci `suite :: nama test`:

| Kategori | Jumlah | Penjelasan |
|---|---|---|
| Stabil | 31 | Lolos pada kedua siklus |
| Diperbaiki | 0 | Gagal di siklus 1, lolos di siklus 2 |
| Regresi | 0 | Lolos di siklus 1, gagal di siklus 2 |
| Masih gagal | 0 | Gagal di kedua siklus |
| Baru / Hilang / Berubah status | 0 / 0 / 0 | Cakupan dan urutan suite identik antar siklus |

Sumber: `automation/results/summary-cycle-comparison.md`.

**Interpretasi.** Karena SUT adalah situs pihak ketiga yang berubah di luar kendali tim, sebuah "regresi" tidak otomatis berarti cacat yang ditemukan tim; penyebabnya dapat berupa (a) perubahan pada SUT, (b) locator rapuh, (c) gangguan jaringan sementara, atau (d) cacat nyata. Hasil triase pada `automation/results/summary-cycle2.md` mencatat **0 bug baru (`BUG-0xx`), 0 test defect, dan 0 flaky** karena seluruh 31 skenario otomatis konsisten berstatus `PASS` pada kedua siklus.

## 8.9 Keterbatasan dan Ancaman Validitas
- Pengujian dilakukan pada produksi milik pihak ketiga; hanya perilaku baca-saja yang diverifikasi. Alur konsultasi AI dan pemesanan **tidak diuji end-to-end** (dampak: cakupan fungsional untuk fitur inti terbatas pada pemeriksaan UI dan kontrak GET/HEAD).
- Respons AI bersifat nondeterministik, sehingga verifikasi dibatasi pada keberadaan elemen antarmuka, bukan isi jawaban.
- Hanya dua siklus eksekusi yang dijalankan dalam rentang 2 hari; angka stabilitas belum signifikan secara statistik untuk jangka panjang.
- Kode Robot dan k6 belum dijalankan pada lingkungan CI maupun mesin anggota lain; verifikasi reproduksibilitas dijadwalkan pada D21.
- Akses ke `kwd_schema.json` resmi: **belum tersedia**, sehingga validasi skema JSON Annex G ditunda.

## 8.10 Kesesuaian dengan Standar (Tailored Conformance)
Kesesuaian dinyatakan **tailored** (Cl.4.3), dengan rincian per komponen pada `docs/01-planning/tailored-conformance.md`. Komponen yang dihilangkan beserta alasannya:
- **Tool manajemen uji khusus:** dihilangkan dan diganti GitHub Issues + berkas Markdown/CSV karena biaya dan kompleksitasnya tidak sebanding dengan skala tim 4 orang selama 21 hari.
- **Pembuatan keyword otomatis berbasis AI/model:** dihilangkan karena berada di luar ruang lingkup standar dan kebutuhan proyek.

Selain itu, dilakukan penyesuaian pada pemisahan *Navigation* dan *Verification* untuk keyword komposit template data-driven (`Verify Route Contract` dan `Verify JSON Endpoint Contract`) agar satu baris CSV dapat diproses oleh satu keyword.

## 8.11 Masukan Validator dan Tindak Lanjut
Belum ada masukan tertulis dari validator sampai D20; bagian ini diperbarui bila diterima.

## 8.12 Rujukan
- ISO/IEC/IEEE 29119-5:2024, *Software and systems engineering — Software testing — Part 5: Keyword-driven testing*
- Dokumentasi resmi Robot Framework, Browser library (Playwright), RequestsLibrary, dan DataDriver
- Berkas internal: `keyword-library/`, `automation/`, `execution-logs/`, `automation/results/`, `docs/01-planning/tailored-conformance.md`