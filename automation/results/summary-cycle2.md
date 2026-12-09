# Ringkasan Eksekusi Otomatis, Siklus 2 dan Perbandingan Baseline (D18, P11)

| Atribut | Nilai |
|---|---|
| Penyusun | Ghatfani Muhammad Ilham (Test Automation Expert, D.4) |
| Tanggal / waktu | 2026-12-09, 20:02 WIB |
| Metode eksekusi | Lokal — Jalur B (CI belum dijalankan karena izin pemilik SUT belum ada dan opsi `full` pada `regression.yml` belum ter-merge ke `main`) |
| Baseline | Siklus 1 (`automation/results/summary-cycle1.md`) |
| Kebijakan | Read-only; tanpa k6/ZAP; perintah identik dengan siklus 1 |

## 1. Hasil Siklus 2
| Lapisan | Total | PASS | FAIL | BLOCKED |
|---|---|---|---|---|
| Robot (smoke, fungsional, regresi, API) | 31 | 31 | 0 | 0 |

(Unit/integrasi: tidak dijalankan ulang pada siklus 2 karena fokus regresi Robot dan perbandingan baseline; pada siklus 1 tercatat 19 unit + 8 integrasi seluruhnya PASS.)

## 2. Perbandingan dengan Baseline
Sumber lengkap: `automation/results/summary-cycle-comparison.md`.

| Kategori | Jumlah | Interpretasi |
|---|---|---|
| Stabil | 31 | Seluruh 31 test mempertahankan status PASS tanpa perubahan perilaku SUT |
| Diperbaiki (FAIL→PASS) | 0 | Tidak ada test yang gagal pada baseline siklus 1 |
| Regresi (PASS→FAIL) | 0 | Tidak ada perubahan SUT maupun test rapuh yang menyebabkan kegagalan |
| Masih gagal | 0 | Tidak ada kegagalan persisten |
| Baru / hilang | 0 / 0 | Cakupan dan urutan suite identik dengan siklus 1 |

Pass rate: baseline `100.0%` → siklus 2 `100.0%`.

## 3. Verifikasi Bug
Tidak ada laporan bug (`bug-reports/BUG-0xx.md`) dari siklus 1 karena seluruh pengujian lolos 100%, sehingga tidak ada verifikasi ulang (*retest*) bug yang perlu dilakukan.

## 4. Catatan Interpretasi
- "Regresi" pada SUT pihak ketiga berarti perilaku SUT berubah atau test rapuh; tim tidak mengubah kode SUT.
- Seluruh 31 skenario otomatis (smoke, negatif/boundary, serta API contract & spike) konsisten stabil antara siklus 1 dan siklus 2.
- Run CI: belum dilakukan melalui GitHub Actions karena konfirmasi izin pemilik SUT untuk *workflow dispatch* belum tersedia serta pembaruan opsi `full` pada `.github/workflows/regression.yml` baru ditambahkan pada PR D18 ini; sebagai gantinya dijalankan eksekusi lokal *read-only* yang setara persis dengan siklus 1.

## 5. Tindak Lanjut
| # | Tindakan | PIC | Status |
|---|---|---|---|
| 1 | Merge PR D17 (`feat/ghatfani/d17-cycle1-run`) dan D18 (`feat/ghatfani/d18-regression-cycle2`) ke `develop` sebelum tag `v0.3` | Doni Nasution | Menunggu review & merge |
