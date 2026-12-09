
# Business Rules, Test Execution and Risk Traceability Review

## 1. Document Information

| Attribute | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| System Under Test | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Role | Domain Expert (D.2) |
| Day | D11 |
| Date | 2026-12-09 |
| Version | 1.0 |
| Status | Draft - Pending QA Lead Review |
| Reviewer | QA Lead |

## 2. Introduction

Dokumen ini disusun untuk meninjau kesesuaian antara Business Rules Reference Model D05, spesifikasi data pengujian D08, Negative and Boundary Data-Driven Suite D11, Requirement Traceability Matrix, serta Risk Register.

Review dilakukan dari perspektif Domain Expert untuk memastikan bahwa skenario pengujian memiliki dasar kebutuhan bisnis yang jelas, hasil yang diharapkan sesuai dengan model referensi, dan risiko bisnis dapat ditelusuri melalui artefak pengujian.

## 3. Objectives

1. Meninjau kesesuaian skenario pengujian dengan Business Rules.
2. Mengidentifikasi cakupan Positive, Negative, dan Boundary Testing.
3. Memeriksa keterlacakan Business Rules terhadap requirement.
4. Mengidentifikasi keterkaitan pengujian dengan Risk Register.
5. Meninjau konsistensi identitas test condition.
6. Mengidentifikasi keterbatasan hasil pengujian.
7. Memberikan rekomendasi perbaikan kepada QA Lead.

## 4. Scope

### 4.1 In Scope

- Customer Name Validation.
- Email Address Validation.
- WhatsApp Number Validation.
- Project Description Validation.
- Negative and Boundary Test Data.
- Business Rules Traceability.
- Risk Traceability.
- Test Execution Evidence Review.
- Reporting and Tagging Review.

### 4.2 Out of Scope

- Pengiriman pesanan aktual.
- Transaksi pembayaran.
- Pengiriman pesan AI.
- Pengujian langsung terhadap database produksi.
- Perubahan source code SUT.
- Perubahan artefak milik anggota kelompok lain.
- Penetapan hasil pengujian SUT tanpa evidence.

## 5. Reference Documents

| ID | Reference |
|---|---|
| REF-01 | docs/02-design/business-rules-testing.md |
| REF-02 | unit-integration/unit/business_rules_reference.py |
| REF-03 | unit-integration/unit/test_business_rules.py |
| REF-04 | docs/02-design/business-rules-test-data.md |
| REF-05 | test-data/boundary_checkout.csv |
| REF-06 | automation/suites/functional/negative_dd.robot |
| REF-07 | docs/01-planning/risk-register.csv |
| REF-08 | docs/02-design/requirements-inventory.md |
| REF-09 | docs/02-design/traceability-matrix.csv |
| REF-10 | automation/suites/smoke/smoke.robot |
| REF-11 | keyword-library/interface/reporting.md |
| REF-12 | logs/daily/fitrah/d11.md |
| REF-13 | logs/daily/ghatfani/d11.md |

## 6. Review Methodology

Review dilakukan melalui tahapan berikut:

1. Mengidentifikasi Business Rules Reference Model.
2. Memeriksa dataset pengujian D11.
3. Membandingkan expected result dengan logika model referensi.
4. Memetakan skenario terhadap requirement.
5. Memetakan skenario terhadap risiko bisnis.
6. Meninjau dokumentasi hasil eksekusi.
7. Mengidentifikasi gap dan memberikan rekomendasi.

Review ini merupakan static review terhadap artefak pengujian. Tidak dilakukan eksekusi langsung terhadap SUT produksi.

## 7. Business Rules Inventory

| Rule ID | Business Rule | D11 Coverage |
|---|---|---|
| BR-01 | Customer Name | Covered |
| BR-02 | Email Address | Covered |
| BR-03 | WhatsApp Number | Covered |
| BR-04 | Package Selection | Not Covered |
| BR-05 | Package Price | Not Covered |
| BR-06 | Package Status | Not Covered |
| BR-07 | Project Description | Covered |
| BR-08 | Required Fields | Not Directly Covered |

Status Not Covered hanya berlaku pada suite D11 dan tidak berarti aturan tersebut belum memiliki unit test D05.

## 8. Negative and Boundary Test Review

### 8.1 Customer Name

Business Rule: BR-01.

Model referensi menerima nilai bertipe string yang tidak kosong setelah whitespace dihilangkan.

| Case ID | Input | Expected | Review |
|---|---|---|---|
| D11-001 | Empty | False | Aligned |
| D11-002 | Whitespace | False | Aligned |
| D11-003 | A | True | Aligned |

Requirement terkait: FR-009 dan FR-010.

Risk terkait: R-006.

Penerimaan nama satu karakter masih merupakan perilaku model referensi dan memerlukan konfirmasi kebutuhan bisnis.

### 8.2 Email Address

Business Rule: BR-02.

Model referensi menggunakan regular expression:

`[^@\s]+@[^@\s]+\.[^@\s]+`

| Case ID | Input | Expected | Review |
|---|---|---|---|
| D11-004 | a@b.c | True | Aligned |
| D11-005 | qa-tester-invalid | False | Aligned |
| D11-006 | user@ | False | Aligned |

Requirement terkait: FR-011.

Risk terkait: R-009.

Penerimaan format email oleh model tidak membuktikan bahwa alamat email tersebut aktif atau dapat menerima pesan.

### 8.3 WhatsApp Number

Business Rule: BR-03.

Model referensi menggunakan regular expression:

`(?:\+62|62|0)8[0-9]{8,11}`

Untuk format awalan 08, panjang yang diterima model adalah 10 sampai 13 digit.

| Case ID | Input | Length | Expected | Review |
|---|---|---:|---|---|
| D11-007 | 081234567 | 9 | False | Aligned |
| D11-008 | 0812345678 | 10 | True | Aligned |
| D11-009 | 0812345678901 | 13 | True | Aligned |
| D11-010 | 08123456789012 | 14 | False | Aligned |
| D11-011 | abc123 | 6 | False | Aligned |

Requirement terkait: FR-011.

Risk terkait: R-010.

Batas panjang tersebut belum dikonfirmasi sebagai aturan resmi SUT. Nomor hanya digunakan sebagai data lokal dan tidak digunakan untuk mengirim pesan.

### 8.4 Project Description

Business Rule: BR-07.

Model referensi dirancang untuk menerima string yang tidak kosong setelah whitespace dihilangkan.

| Case ID | Input | Expected | Review |
|---|---|---|---|
| D11-012 | Empty | False | Aligned with intended rule |
| D11-013 | Whitespace | False | Aligned with intended rule |
| D11-014 | A | True | Aligned with intended rule |
| D11-015 | Long description | True | Aligned with intended rule |

Requirement terkait: FR-009 dan FR-010.

Risk terkait: R-006.

Batas minimum dan maksimum panjang deskripsi proyek belum ditetapkan oleh Domain Owner. Skenario deskripsi panjang tidak membuktikan bahwa sistem menerima panjang input tanpa batas.

Implementasi lengkap fungsi validate_description perlu diperiksa kembali karena sebagian baris tidak terlihat pada keluaran terminal.

## 9. Test Data Summary

| Business Rule | Total | Expected True | Expected False |
|---|---:|---:|---:|
| BR-01 | 3 | 1 | 2 |
| BR-02 | 3 | 1 | 2 |
| BR-03 | 5 | 2 | 3 |
| BR-07 | 4 | 2 | 2 |
| Total | 15 | 6 | 9 |

Expected True dan Expected False merupakan nilai yang diharapkan dari fungsi validasi, bukan jumlah test case passed dan failed.

## 10. Business Rules Coverage

Formula:

Business Rules Coverage =
(Number of Covered Rules / Total Business Rules) x 100%

Calculation:

Coverage = (4 / 8) x 100% = 50%

| Metric | Value |
|---|---:|
| Total Business Rules | 8 |
| Covered Rules in D11 Suite | 4 |
| Rules Not Directly Covered | 4 |
| Business Rules Coverage | 50% |

Coverage tersebut merupakan cakupan aturan bisnis berdasarkan desain suite D11, bukan code coverage atau requirement coverage SUT.

## 11. Requirement Traceability

| Requirement ID | Description | Related Rules |
|---|---|---|
| FR-009 | Penyediaan input data pemesanan | BR-01, BR-02, BR-03, BR-07 |
| FR-010 | Validasi kelengkapan data pemesanan | BR-01, BR-07 |
| FR-011 | Validasi format email dan WhatsApp | BR-02, BR-03 |

FR-009 merupakan requirement penyediaan input pada antarmuka. Pengujian model referensi tidak membuktikan bahwa seluruh field tersedia pada antarmuka SUT.

FR-010 dan FR-011 memiliki keterkaitan dengan validasi model lokal, tetapi status pengujian SUT tetap belum terverifikasi.

## 12. Risk Traceability

| Risk ID | Risk Description | Score | Priority | Related Rule |
|---|---|---:|---|---|
| R-006 | Form checkout menerima data kosong | 16 | High | BR-01, BR-07 |
| R-009 | Format email tidak valid diterima sistem | 12 | High | BR-02 |
| R-010 | Nomor telepon tidak valid diterima sistem | 12 | High | BR-03 |

Ketiga risiko tersebut memiliki keterkaitan dengan desain pengujian D11.

Status risiko tetap Identified sesuai Risk Register. Review ini tidak menetapkan bahwa risiko telah dimitigasi atau ditutup.

## 13. Test Condition Identifier Review

Dataset D11 menggunakan TCN-001 sampai TCN-015 sebagai identitas data pengujian.

Traceability Matrix juga menggunakan identitas TCN dengan makna berbeda.

Contoh:

| ID | D11 Dataset | Traceability Matrix |
|---|---|---|
| TCN-001 | Nama kosong | Akses bagian layanan |
| TCN-003 | Nama satu karakter | Akses pemesanan |
| TCN-004 | Email valid | Navigasi website |
| TCN-006 | Email tanpa domain | Respons AI |
| TCN-008 | WhatsApp minimum | Validasi data pemesanan |

Perbedaan tersebut berpotensi menimbulkan kesalahan traceability.

Rekomendasi:

- Gunakan namespace atau identitas yang unik.
- Bedakan data case ID dengan test condition ID.
- Lakukan pemetaan berdasarkan requirement dan Business Rules.
- Koordinasikan perubahan bersama Test Designer.
- Jangan mengubah ID pada artefak anggota lain tanpa persetujuan.

## 14. Test Execution Review

### 14.1 Fitrah - Negative and Boundary Testing

Berdasarkan Daily Log Fitrah D11:

- Robot Framework version: 7.5.1.
- DataDriver version: 1.12.0.
- Designed test cases: 15.
- Reported dry-run failures: 0.
- Execution target: Local Reference Model.
- Production order submission: None.

Daily Log menyatakan bahwa eksekusi aktual dilakukan terhadap model lokal. Namun, jumlah passed dan failed dari laporan eksekusi aktual belum diverifikasi dalam review ini.

### 14.2 Ghatfani - Smoke Testing

Berdasarkan Daily Log Ghatfani D11:

- Smoke tests: 5.
- Reported passed: 5.
- Reported failed: 0.
- Failure evidence mechanism: Reported validated.

Hasil tersebut merupakan hasil yang dilaporkan anggota kelompok, bukan hasil eksekusi baru oleh Domain Expert.

### 14.3 Execution Evidence Status

Folder execution-logs belum menampilkan file pada pemeriksaan terminal.

Evidence Fitrah tersedia pada:

`evidence/fitrah/d11/01-negative-boundary-test.png`

Isi screenshot dan laporan XML belum diperiksa pada tahap review ini.

### 14.4 Execution Summary

| Test Activity | Status |
|---|---|
| D11 dataset review | Reviewed |
| Expected result review | Reviewed |
| Fitrah dry-run | Reported |
| Fitrah actual local execution | Reported - Pending Evidence Verification |
| Ghatfani smoke execution | Reported |
| FY new test execution | Not Run |
| SUT checkout validation | Not Verified |
| Domain Owner validation | Pending |

## 15. Reporting and Tagging Review

Konvensi tagging yang tersedia:

- smoke
- functional
- regression
- negative
- boundary
- feature-home
- feature-consultation
- feature-order
- risk-high
- risk-medium
- risk-low

Risk Register juga memiliki kategori Critical.

Rekomendasi penambahan tag:

- risk-critical
- risk-r006
- risk-r009
- risk-r010
- req-fr010
- req-fr011
- br-01
- br-02
- br-03
- br-07

Tag tersebut merupakan usulan dan belum diterapkan pada suite anggota kelompok.

Smoke test yang hanya membuka halaman checkout tidak membuktikan validasi data kosong atau keberhasilan transaksi.

## 16. Review Findings

| Finding ID | Description | Priority | Status |
|---|---|---|---|
| FY-D11-01 | TCN identifier collision | High | Open |
| FY-D11-02 | Four rules not directly covered by D11 suite | Medium | Open |
| FY-D11-03 | WhatsApp boundary requires owner confirmation | High | Open |
| FY-D11-04 | Risk tags lack specific risk identifiers | Medium | Open |
| FY-D11-05 | Local model does not verify production SUT | High | Open |
| FY-D11-06 | Execution reports not located during review | Medium | Open |
| FY-D11-07 | Critical risk tag not documented | Medium | Open |
| FY-D11-08 | DataDriver header and Test Template require verification | High | Open |

Prioritas merupakan usulan Domain Expert.

Seluruh finding merupakan review observation atau improvement recommendation, bukan confirmed SUT defects.

## 17. Recommendations

1. Menyelaraskan identitas test condition dengan Traceability Matrix.
2. Memastikan setiap test case memiliki Business Rule dan requirement yang relevan.
3. Memvalidasi batas panjang WhatsApp bersama Domain Owner.
4. Menetapkan aturan minimum dan maksimum deskripsi proyek.
5. Mempertahankan unit test BR-04, BR-05, BR-06, dan BR-08.
6. Menyelaraskan risk tagging dengan Risk Register.
7. Menyediakan laporan eksekusi yang dapat diverifikasi.
8. Memeriksa konfigurasi DataDriver dan Test Template.
9. Menghindari pengiriman order pada lingkungan produksi.
10. Melakukan validasi SUT hanya melalui lingkungan dan izin yang sesuai.

## 18. Acceptance Criteria for Review

| ID | Criteria | Status |
|---|---|---|
| RV-01 | Dataset D11 berhasil diinventarisasi | Completed |
| RV-02 | Business Rules terkait diidentifikasi | Completed |
| RV-03 | Expected result ditinjau | Completed with Limitations |
| RV-04 | Requirement mapping disusun | Completed - Proposed |
| RV-05 | Risk mapping disusun | Completed - Proposed |
| RV-06 | Review findings didokumentasikan | Completed |
| RV-07 | Actual execution evidence diverifikasi | Pending |
| RV-08 | QA Lead memberikan persetujuan | Pending |

## 19. Conclusion

Berdasarkan review terhadap 15 skenario Negative and Boundary Testing D11, terdapat empat Business Rules yang tercakup, yaitu BR-01, BR-02, BR-03, dan BR-07.

Cakupan aturan bisnis pada suite D11 adalah 50 persen dari delapan Business Rules Reference Model.

Dataset memiliki enam expected acceptance dan sembilan expected rejection. Nilai tersebut merupakan expected validation outcomes, bukan hasil kelulusan pengujian.

Review juga mengidentifikasi kebutuhan penyelarasan test condition ID, requirement traceability, risk tagging, serta verifikasi evidence eksekusi.

Hasil review tidak menyatakan bahwa validasi pada SUT produksi telah berhasil. Konfirmasi Domain Owner dan persetujuan QA Lead masih diperlukan.

## 20. Approval

| Role | Name | Status |
|---|---|---|
| Domain Expert | Fiyado Yudha Witama | Draft Prepared |
| Test Designer | Fitrah Gisma Ripan | Pending Coordination |
| Test Automation Expert | Ghatfani Muhammad Ilham | Pending Coordination |
| QA Lead | Doni Nasution | Pending Review |

## 21. Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | 2026-12-09 | Initial business rules, execution and risk traceability review | fy |
