# D17 - Article/API Cycle 1

## Identitas
- Tester: Fitrah
- Pertemuan: P15
- SUT: Wave Projects Center.ID
- Area: Article/API
- Pemetaan fitur: Article -> Portofolio (FT-002)
- Requirement: FR-002
- Acceptance Criteria: AC-002
- Tanggal: 10 Desember 2026

## Cakupan Pengujian
Endpoint yang diuji:
GET /api/v1/portfolios

Jenis pengujian:
- HTTP status validation
- Content-Type validation
- JSON response validation
- Required fields and data type validation

## Hasil
| Test ID | Pengujian | Status |
|---|---|---|
| ART-API-01 | HTTP Status 200 | PASS |
| ART-API-02 | Content-Type JSON | PASS |
| ART-API-03 | JSON structure valid | PASS |
| ART-API-04 | Required fields and data types | PASS |

- Total data portfolio: 4
- Total test: 4
- PASS: 4
- FAIL: 0
- BLOCKED: 0

## Defect
Tidak ditemukan defect pada pemeriksaan yang dilakukan.
Tidak ada BUG report yang dibuat.

## Evidence
- article-api-cycle1.txt
- execution-logs/execution-log-cycle1.csv

## Batasan
Pengujian dilakukan secara read-only terhadap endpoint API.
Tidak ada data yang dibuat, diubah, atau dihapus.
Hasil ini tidak membuktikan seluruh Acceptance Criteria AC-002 pada antarmuka pengguna.
