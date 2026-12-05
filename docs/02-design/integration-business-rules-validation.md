# Integration Business Rules Validation

## 1. Document Information

| Information | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | fy |
| Role | Domain Expert |
| Day | D06 |
| Meeting | P6 |
| Date | 04 December 2026 |
| Version | 1.0 |
| Status | Draft - Ready for Review |

## 2. Introduction

Integration Testing merupakan pengujian untuk
mengetahui kesesuaian interaksi antara komponen
dalam suatu sistem.

Pada kegiatan D06, Domain Expert melakukan review
terhadap aturan bisnis, kebutuhan fungsional,
endpoint API, dan skenario Integration Testing
pada Wave Projects Center.ID.

Dokumen ini mendukung Integration Test Design
yang disusun oleh Fitrah serta implementasi
automation testing yang disiapkan oleh Ghatfani.

## 3. Objectives

1. Mengidentifikasi endpoint API yang digunakan.
2. Memeriksa keterkaitan requirement dan test case.
3. Mengidentifikasi kandidat aturan bisnis integrasi.
4. Memeriksa kesesuaian skenario pengujian.
5. Mengidentifikasi risiko pelaksanaan pengujian.
6. Mendukung sinkronisasi Integration Test ID.
7. Memberikan rekomendasi kepada QA Lead.

## 4. System Under Test

| Component | Description |
|---|---|
| Application | Wave Projects Center.ID |
| Platform | Web Application |
| Frontend | Next.js |
| Hosting | Vercel |
| Testing Framework | Pytest |
| Testing Level | Integration Testing |
| Testing Mode | Read-only |

SUT URL:
https://wave-projects-center-id.vercel.app

## 5. Integration Scope

### 5.1 In Scope

- Portfolio API.
- Settings API.
- Packages API.
- Homepage accessibility.
- AI Chat page accessibility using GET.
- Invalid route handling.
- Static assets availability.
- HTTP status code validation.
- Content-Type validation.
- Requirement traceability review.

### 5.2 Out of Scope

- POST request ke endpoint chat.
- Seluruh request ke checkout sesuai README.
- Transaksi pembayaran nyata.
- Perubahan data produksi.
- Pengujian database secara langsung.
- Security penetration testing.
- Performance testing resmi.

## 6. API Endpoint Inventory

| API ID | Method | Endpoint | Expected Status |
|---|---|---|---|
| API-001 | GET | /api/v1/portfolios | 200 |
| API-002 | GET | /api/v1/settings | 200 |
| API-003 | GET | /api/v1/packages | 200 |

Endpoint Configuration:

- Enabled: 1
- Write: 0
- Expected Content-Type: application/json
- Current Integration Test ID: IT-TBD
- Required JSON Keys: Not Defined

## 7. Candidate Integration Business Rules

| Rule ID | Business Rule |
|---|---|
| IBR-01 | Homepage dapat diakses pengguna. |
| IBR-02 | API portfolio menyediakan data portfolio. |
| IBR-03 | API settings menyediakan konfigurasi publik. |
| IBR-04 | API packages menyediakan katalog layanan. |
| IBR-05 | Harga paket konsisten dengan informasi UI. |
| IBR-06 | Halaman AI Chat dapat diakses melalui GET. |
| IBR-07 | URL tidak valid ditangani oleh sistem. |
| IBR-08 | Aset frontend homepage dapat diakses. |

Aturan tersebut merupakan kandidat aturan bisnis
dan kriteria teknis yang memerlukan validasi.

## 8. Integration Test Traceability Matrix

| Test ID | Scenario | Requirement | Test Case |
|---|---|---|---|
| IT-001 | API Portfolio | FR-002 | TC-002 (related) |
| IT-002 | API Settings | TBD | N/A |
| IT-003 | API Packages | FR-004 | TC-004 |
| IT-004 | Homepage | FR-001 | TC-001 |
| IT-005 | AI Chat Route | FR-006 (related) | N/A |
| IT-006 | Checkout Route | FR-008 | TC-009 |
| IT-007 | Invalid Route | N/A | N/A |
| IT-008 | Static Assets | FR-001 (supporting) | N/A |

Pemetaan di atas mengacu pada dokumen
integration-test-design.md milik Test Designer.

Pemetaan belum diverifikasi secara independen
terhadap Requirement Inventory D02.

## 9. API Traceability Recommendation

| API ID | Current ID | Recommended ID |
|---|---|---|
| API-001 | IT-TBD | IT-001 |
| API-002 | IT-TBD | IT-002 |
| API-003 | IT-TBD | IT-003 |

Perubahan konfigurasi automation perlu
dikoordinasikan dengan Ghatfani.

Domain Expert tidak mengubah file automation
milik anggota lain tanpa koordinasi.

## 10. Business Rules Mapping

| Rule ID | Related Test | Requirement |
|---|---|---|
| IBR-01 | IT-004 | FR-001 |
| IBR-02 | IT-001 | FR-002 |
| IBR-03 | IT-002 | TBD |
| IBR-04 | IT-003 | FR-004 |
| IBR-05 | IT-003 (related) | FR-004 (candidate) |
| IBR-06 | IT-005 | FR-006 |
| IBR-07 | IT-007 | N/A |
| IBR-08 | IT-008 | FR-001 (supporting) |

IT-003 saat ini belum menguji konsistensi harga
paket antara respons API dan antarmuka pengguna.

Validasi IBR-05 memerlukan skenario tambahan
dan konfirmasi kebutuhan bisnis.

## 11. Integration Test Scenario Review

| Test ID | Scenario | Expected Result |
|---|---|---|
| IT-001 | GET Portfolio API | HTTP 200, JSON |
| IT-002 | GET Settings API | HTTP 200, JSON |
| IT-003 | GET Packages API | HTTP 200, JSON |
| IT-004 | GET Homepage | HTTP 200, HTML |
| IT-005 | GET AI Chat Page | HTTP 200, HTML |
| IT-006 | GET Checkout Page | Excluded |
| IT-007 | GET Invalid Route | HTTP 404 |
| IT-008 | GET Static Assets | HTTP 200 |

## 12. Integration Test Collection

Command:

    python -m pytest integration --collect-only -q

| Test Category | Total |
|---|---:|
| API Contract Testing | 3 |
| Route Testing | 3 |
| Invalid Route Testing | 1 |
| Static Assets Testing | 1 |
| Total | 8 |

Collection Result:

- Tests Collected: 8
- Collection Errors: 0
- Collection Time: 0.11 seconds
- Live Test Execution: Not Executed

Test collection tidak membuktikan bahwa
pengujian integrasi telah berhasil dijalankan.

## 13. Code and Configuration Review Findings

### FIND-D06-01 - Traceability ID

Observation:
API Endpoint Inventory dan Route Testing
masih menggunakan IT-TBD.

Recommendation:
Sinkronisasi ID berdasarkan Integration Test Design.

Status: Open

### FIND-D06-02 - Checkout Testing Restriction

Observation:
IT-006 terdapat dalam Integration Test Design
dan test_routes.py.

Namun, README melarang seluruh request
ke endpoint checkout.

Recommendation:
Tidak menjalankan IT-006 sampai ketentuan
pengujian diklarifikasi oleh QA Lead.

Status: Open

### FIND-D06-03 - API Contract Completeness

Observation:
Required JSON Keys belum ditentukan.

Impact:
Pengujian belum memeriksa kelengkapan atribut
JSON yang diperlukan oleh proses bisnis.

Recommendation:
Tentukan atribut berdasarkan requirement
dan kontrak API yang telah divalidasi.

Status: Open

### FIND-D06-04 - Request Throttling

Observation:
Jeda satu detik diterapkan antar test,
bukan antar setiap HTTP request.

Recommendation:
Koordinasikan penerapan throttle antar request
dengan Test Automation Expert.

Status: Open

### FIND-D06-05 - Write Protection

Observation:
Pembatasan write bergantung pada marker
dan konfigurasi CSV.

Recommendation:
Pertimbangkan validasi method dan path
pada HTTP helper sebelum request dikirim.

Status: Open

## 14. Requirement Validation Findings

| Finding ID | Observation |
|---|---|
| RV-01 | IT-001 berkaitan dengan FR-002. |
| RV-02 | IT-002 belum memiliki requirement khusus. |
| RV-03 | IT-003 berkaitan dengan FR-004. |
| RV-04 | IT-004 berkaitan dengan FR-001. |
| RV-05 | IT-005 hanya menguji akses halaman. |
| RV-06 | IT-006 bertentangan dengan batasan README. |
| RV-07 | IT-007 merupakan pengujian teknis. |
| RV-08 | IT-008 merupakan pengujian pendukung. |

Temuan mengacu pada pemetaan Integration Test
Design dan belum merupakan validasi final
terhadap Requirement Inventory.

## 15. Execution Readiness

| Test ID | Readiness Status |
|---|---|
| IT-001 | Pending approval |
| IT-002 | Pending approval |
| IT-003 | Pending approval |
| IT-004 | Pending approval |
| IT-005 | Pending approval |
| IT-006 | Blocked - README restriction |
| IT-007 | Pending approval |
| IT-008 | Pending throttle review |

## 16. Testing Safety Requirements

1. Menggunakan mode read-only.
2. ALLOW_WRITE dinonaktifkan.
3. Tidak melakukan POST ke chat.
4. Tidak melakukan request ke checkout.
5. Mematuhi batasan request.
6. Tidak mengubah data produksi.
7. Tidak menyimpan data sensitif.
8. Melakukan koordinasi sebelum pengujian live.

## 17. Evidence Inventory

| Evidence ID | File Name | Status |
|---|---|---|
| EV-D06-01 | 01-api-endpoint-inventory.jpg | Available |
| EV-D06-02 | 02-integration-test-collection.jpg | Available |

Evidence Directory:
evidence/fy/d06/

File evidence tersedia pada repository lokal.
Isi screenshot perlu diperiksa sebelum commit.

## 18. Related Documents

- docs/01-planning/tailored-conformance.md
- docs/02-design/requirements-inventory.md
- docs/02-design/integration-test-design.md
- docs/02-design/business-rules-testing.md
- unit-integration/README.md
- unit-integration/integration/api_endpoints.csv
- unit-integration/integration/conftest.py
- unit-integration/integration/test_api_contract.py
- unit-integration/integration/test_routes.py

## 19. Limitations

- Source code asli SUT tidak tersedia.
- Database tidak dapat diakses langsung.
- Integration Test ID belum disinkronkan.
- Required JSON Keys belum ditentukan.
- Requirement Inventory belum diverifikasi ulang.
- Pengujian live belum dilaksanakan.
- Temuan review bukan defect SUT terkonfirmasi.
- Persetujuan QA Lead masih diperlukan.

## 20. Recommendations

1. Sinkronisasi IT-001 sampai IT-008.
2. Validasi requirement dan test case.
3. Klarifikasi aturan pengujian checkout.
4. Lengkapi kontrak API berdasarkan requirement.
5. Review penerapan request throttling.
6. Koordinasikan pengujian dengan Ghatfani.
7. Dokumentasikan hasil pengujian aktual.
8. Ajukan dokumen kepada QA Lead.

## 21. Conclusion

Kegiatan D06 menghasilkan identifikasi tiga
endpoint API, delapan kandidat aturan bisnis,
delapan pemetaan Integration Test ID, dan
lima temuan review kode serta konfigurasi.

Pytest berhasil mengumpulkan delapan skenario
pengujian dalam waktu 0.11 detik tanpa error.

Hasil tersebut merupakan hasil test collection
dan bukan hasil pengujian terhadap SUT live.

Dokumentasi ini mendukung koordinasi antara
Domain Expert, Test Designer, Test Automation
Expert, dan QA Lead.

## 22. Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | 04-12-2026 | Integration validation draft | Fiyado Yudha Witama |