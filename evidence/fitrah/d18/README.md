# D18 - Article/API Regression Evidence

## Informasi Pengujian
- Tester: Fitrah
- Hari: D18
- Pertemuan: P11
- SUT: Wave Projects Center.ID
- Feature: Article -> Portofolio (FT-002)
- Requirement: FR-002
- Acceptance Criteria: AC-002
- Endpoint: GET /api/v1/portfolios
- Tanggal: 2026-12-11

## Aktivitas
1. Melakukan regression testing pada endpoint Portfolio.
2. Mengulang validasi HTTP status dan Content-Type.
3. Memvalidasi struktur JSON, required fields, dan tipe data.
4. Menjalankan data-driven API test menggunakan Robot Framework.

## Hasil Pengujian

| Test ID | Pemeriksaan | Status |
|---|---|---|
| ART-API-01 | HTTP Status 200 | PASS |
| ART-API-02 | Content-Type application/json | PASS |
| ART-API-03 | JSON structure valid | PASS |
| ART-API-04 | Required fields dan data types | PASS |

- Total Article regression checks: 4
- Passed: 4
- Failed: 0
- Blocked: 0
- Portfolio records: 4

## Robot Framework
- Total suite tests: 3
- Passed: 3
- Failed: 0
- Endpoint yang diuji: Portfolios, Settings, Packages.
- Hanya Portfolios yang dihitung sebagai Article regression.

## Defect Retest
Tidak ada defect Article/API dari Cycle 1 yang perlu diretest karena tidak ditemukan bug pada pengujian D17.

## Kesimpulan
Regression testing endpoint Portfolio berhasil. Seluruh empat pemeriksaan Article/API berstatus PASS dan tidak ditemukan regresi.

Pengujian menggunakan metode read-only GET. Tidak ada data yang dibuat, diubah, atau dihapus.

## Evidence Files
- `article-api-regression.txt`: Detail hasil validasi API D18.
- `output.xml`: Hasil eksekusi Robot Framework.
- `log.html`: Log eksekusi Robot Framework.
- `report.html`: Laporan eksekusi Robot Framework.
