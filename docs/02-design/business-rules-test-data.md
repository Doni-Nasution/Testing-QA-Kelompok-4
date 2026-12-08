
# Business Rules and Test Data Specification

## 1. Document Information

| Information | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| System Under Test | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | FY |
| Role | Domain Expert (D.2) |
| Day | D08 |
| Meeting | P8 |
| Date | 05 December 2026 |
| Version | 1.0 |
| Status | Draft - Pending Review |
| Reviewer | QA Lead |

## 2. Introduction

### 2.1 Background

Dokumen Business Rules and Test Data Specification disusun
untuk mendukung proses pengujian perangkat lunak pada
Wave Projects Center.ID.

Penyusunan data pengujian dilakukan berdasarkan Functional
Requirements, Business Rules Reference Model D05, dan
Keyword Test Cases D07.

Data pengujian difokuskan pada fitur AI Consultation dan
Order atau Checkout yang merupakan bagian dari proses
bisnis utama aplikasi.

### 2.2 Objectives

1. Mendefinisikan kebutuhan data pengujian.
2. Mengidentifikasi data valid dan tidak valid.
3. Mendokumentasikan aturan bisnis yang relevan.
4. Menyediakan data pengujian yang dapat digunakan kembali.
5. Mendukung implementasi keyword-driven testing.
6. Menjaga keterlacakan requirement dan test case.
7. Mendukung persiapan test automation pada tahap berikutnya.

### 2.3 Scope

Ruang lingkup pekerjaan meliputi:

- Service Packages Navigation.
- AI Consultation.
- Order Form Navigation.
- Customer Name Validation.
- Email Validation.
- WhatsApp Number Validation.
- Package Selection.
- Project Description.
- Required Fields Validation.
- Test Data Traceability.

Pekerjaan ini tidak mencakup pengiriman pesan AI,
pembuatan pesanan, pembayaran, atau perubahan data
pada lingkungan produksi.

## 3. Reference Documents

| No | Reference |
|---|---|
| 1 | docs/02-design/requirements-inventory.md |
| 2 | docs/02-design/business-rules-testing.md |
| 3 | unit-integration/unit/business_rules_reference.py |
| 4 | test-cases/keyword-test-cases/consultation-ktc.md |
| 5 | test-cases/keyword-test-cases/order-ktc.md |
| 6 | test-cases/keyword-test-cases/keyword-test-cases.md |
| 7 | keyword-library/domain/consultation.md |
| 8 | keyword-library/domain/order.md |
| 9 | keyword-library/interface/web.md |
| 10 | ISO/IEC/IEEE 29119-5:2024 |

## 4. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-003 | Sistem menyediakan akses bagian layanan. | High |
| FR-006 | Sistem menyediakan kolom input konsultasi AI. | High |
| FR-007 | Sistem memberikan respons terhadap pesan konsultasi. | High |
| FR-008 | Sistem menampilkan formulir checkout pemesanan. | High |
| FR-009 | Sistem menyediakan input nama, email, WhatsApp, paket, dan tujuan proyek. | High |
| FR-010 | Sistem memvalidasi kelengkapan data pemesanan. | High |
| FR-011 | Sistem memvalidasi format email dan nomor WhatsApp. | High |

## 5. Business Rules Specification

### 5.1 Order Business Rules

| Rule ID | Business Rule | Expected Condition |
|---|---|---|
| BR-01 | Customer Name | Nama tidak kosong setelah trim. |
| BR-02 | Email Address | Email mengikuti pola email pada reference model. |
| BR-03 | WhatsApp Number | Nomor mengikuti pola WhatsApp Indonesia pada reference model. |
| BR-04 | Package Selection | Package ID tersedia pada snapshot paket. |
| BR-05 | Package Price | Harga sesuai dengan package ID pada snapshot. |
| BR-06 | Package Status | Paket memiliki status aktif. |
| BR-07 | Project Description | Deskripsi tidak kosong setelah trim. |
| BR-08 | Required Fields | Seluruh field wajib memenuhi validasi reference model. |

Aturan BR-01 sampai BR-08 berasal dari reference model D05.
Aturan tersebut merupakan model lokal yang diusulkan,
bukan implementasi asli SUT.

### 5.2 Consultation Business Rules

| Rule ID | Business Rule | Expected Condition |
|---|---|---|
| BR-CON-01 | Consultation Access | Halaman konsultasi dapat diakses. |
| BR-CON-02 | Message Input | Pengguna dapat memasukkan pesan konsultasi. |
| BR-CON-03 | Empty Message | Pesan kosong diusulkan untuk ditolak. |
| BR-CON-04 | Whitespace Message | Pesan berisi spasi diusulkan untuk ditolak. |
| BR-CON-05 | Consultation Response | Respons yang diterima tidak kosong. |

BR-CON-03 dan BR-CON-04 merupakan kandidat aturan
yang masih memerlukan validasi terhadap SUT.

BR-CON-05 memerlukan lingkungan pengujian yang
diizinkan oleh pemilik SUT.

### 5.3 WhatsApp Validation Reference

Reference model D05 menggunakan regular expression:

    (?:\+62|62|0)8[0-9]{8,11}

Format yang diterima oleh reference model:

- Prefix 08.
- Prefix 628.
- Prefix +628.
- Diikuti 8 sampai 11 digit setelah angka 8.

| Example | Expected Reference Result |
|---|---|
| 081234567890 | Valid |
| 6281234567890 | Valid |
| +6281234567890 | Valid |
| 08123 | Invalid |
| 08ABC12345 | Invalid |
| 081234567890123456 | Invalid |

Pola ini belum dikonfirmasi identik dengan validasi
frontend maupun backend SUT.

### 5.4 Package Data Reference

Snapshot paket berdasarkan observasi D04.

| Package ID | Package Name | Price (IDR) | Active |
|---|---|---:|---|
| 1 | Custom Enterprise | 25000000 | True |
| 2 | Professional | 2500000 | True |
| 3 | Starter | 750000 | True |
| 4 | E-Commerce | 3500000 | True |

Harga merupakan snapshot historis D04 dan perlu
diverifikasi kembali sebelum digunakan sebagai
ekspektasi harga pada pengujian aktual.

## 6. Test Data Design Technique

### 6.1 Equivalence Partitioning

Data pengujian dikelompokkan menjadi:

- Valid input.
- Invalid input.
- Empty input.
- Whitespace input.
- Invalid format.
- Navigation input.

### 6.2 Boundary Value Analysis

Boundary Value Analysis digunakan untuk merancang
data di sekitar batas panjang nomor WhatsApp
berdasarkan reference model D05.

| Partition | Example | Reference Result |
|---|---|---|
| Below minimum | 081234567 | Invalid |
| Minimum | 0812345678 | Valid |
| Normal | 081234567890 | Valid |
| Maximum | 0812345678901 | Valid |
| Above maximum | 08123456789012 | Invalid |

Batas tersebut menggunakan prefix 08 dan hanya
berlaku sebagai ekspektasi reference model lokal.

## 7. Consultation Test Data

| Data ID | Scenario | Type | Expected Result |
|---|---|---|---|
| TD-CON-001 | Access through navigation | Positive | Consultation page displayed |
| TD-CON-002 | Access through CTA | Positive | Consultation page displayed |
| TD-CON-003 | Valid consultation message | Positive | Message entered |
| TD-CON-004 | Empty consultation message | Negative | Candidate rejection |
| TD-CON-005 | Whitespace consultation message | Negative | Candidate rejection |
| TD-CON-006 | Request package information | Positive | Non-empty response |

Dataset location:

    test-data/domain/consultation-test-data.csv

TD-CON-004 dan TD-CON-005 memerlukan konfirmasi
aturan validasi dan kesiapan keyword.

TD-CON-006 tidak boleh dijalankan pada produksi
tanpa izin pemilik SUT.

## 8. Order Test Data

| Data ID | Scenario | Type | Expected Result |
|---|---|---|---|
| TD-ORD-001 | Access service section | Positive | Service section displayed |
| TD-ORD-002 | Access order page | Positive | Order form displayed |
| TD-ORD-003 | Valid customer data | Positive | Data entered |
| TD-ORD-004 | Empty customer name | Negative | Reference validation rejects |
| TD-ORD-005 | Empty email | Negative | Reference validation rejects |
| TD-ORD-006 | Empty WhatsApp | Negative | Reference validation rejects |
| TD-ORD-007 | Invalid email format | Negative | Reference validation rejects |
| TD-ORD-008 | Alphabetic WhatsApp | Negative | Reference validation rejects |
| TD-ORD-009 | WhatsApp below minimum | Boundary | Reference validation rejects |
| TD-ORD-010 | WhatsApp above maximum | Boundary | Reference validation rejects |

Dataset location:

    test-data/domain/order-test-data.csv

TD-ORD-005 dan TD-ORD-006 merupakan usulan perluasan
cakupan test case.

TD-ORD-003 tidak mencakup pengiriman pesanan.

## 9. Test Data Traceability Matrix

### 9.1 Consultation Traceability

| Data ID | Supporting KTC | Parent KTC | Requirement | Business Rule |
|---|---|---|---|---|
| TD-CON-001 | KTC-CON-01 | KTC-006 | FR-006 | BR-CON-01 |
| TD-CON-002 | KTC-CON-02 | KTC-006 | FR-006 | BR-CON-01 |
| TD-CON-003 | KTC-CON-03 | KTC-006 | FR-006 | BR-CON-02 |
| TD-CON-004 | KTC-CON-04 | KTC-007 | FR-006 | BR-CON-03 |
| TD-CON-005 | KTC-CON-04 | KTC-007 | FR-006 | BR-CON-04 |
| TD-CON-006 | KTC-CON-05 | KTC-008 | FR-007 | BR-CON-05 |

### 9.2 Order Traceability

| Data ID | Supporting KTC | Parent KTC | Requirement | Business Rule |
|---|---|---|---|---|---|
| TD-ORD-001 | KTC-ORD-01 | KTC-003 | FR-003 | N/A |
| TD-ORD-002 | KTC-ORD-02 | KTC-009 | FR-008 | N/A |
| TD-ORD-003 | KTC-ORD-03 | KTC-011 | FR-009, FR-010 | BR-01, BR-02, BR-03, BR-04 |
| TD-ORD-004 | KTC-ORD-04 | KTC-012 | FR-010 | BR-01, BR-08 |
| TD-ORD-005 | Proposed | TBD | FR-010 | BR-02, BR-08 |
| TD-ORD-006 | Proposed | TBD | FR-010 | BR-03, BR-08 |
| TD-ORD-007 | KTC-ORD-05 | KTC-013 | FR-011 | BR-02 |
| TD-ORD-008 | KTC-ORD-06 | KTC-014 | FR-011 | BR-03 |
| TD-ORD-009 | KTC-ORD-06 | KTC-014 | FR-011 | BR-03 |
| TD-ORD-010 | KTC-ORD-06 | KTC-014 | FR-011 | BR-03 |

Traceability menunjukkan hubungan rancangan data dengan
requirement, bukan bukti keberhasilan pengujian.

## 10. Test Data Management

### 10.1 Data Privacy

- Menggunakan nama simulasi.
- Menggunakan domain email example.com.
- Menggunakan nomor WhatsApp sintetis.
- Tidak menggunakan data pelanggan asli.
- Tidak menyimpan password atau token API.
- Tidak mengirim data ke layanan eksternal.

Nomor sintetis tidak dijamin belum dimiliki pihak lain.
Nomor tersebut tidak boleh digunakan untuk mengirim
pesan atau melakukan panggilan.

### 10.2 Execution Restrictions

- Dataset digunakan untuk persiapan pengujian lokal.
- Tidak melakukan POST terhadap layanan AI produksi.
- Tidak melakukan submit order.
- Tidak memicu payment gateway.
- Tidak membuat transaksi nyata.
- Pengujian checkout aktual memerlukan persetujuan
  sesuai kebijakan repository dan pemilik SUT.

### 10.3 Dataset Format

- File format: CSV.
- Encoding: UTF-8.
- Delimiter: comma.
- Unique identifier: data_id.
- Default execution status: NOT_RUN.
- Dataset readiness: DRAFT.
- Empty string digunakan untuk pengujian input kosong.
- N/A digunakan untuk referensi yang tidak relevan.
- TBD digunakan untuk referensi yang belum ditentukan.

## 11. Domain Review Findings

| ID | Finding | Priority | Recommendation |
|---|---|---|---|
| DR-D08-01 | Aturan WhatsApp SUT belum dikonfirmasi identik dengan reference model. | High | Validasi bersama QA Lead. |
| DR-D08-02 | Penanganan pesan kosong belum terverifikasi. | Medium | Konfirmasi aturan bisnis. |
| DR-D08-03 | Penanganan pesan whitespace belum terverifikasi. | Medium | Tambahkan validasi jika disetujui. |
| DR-D08-04 | Data email dan WhatsApp kosong belum memiliki supporting KTC khusus. | Medium | Koordinasikan perluasan test case. |
| DR-D08-05 | Respons AI memerlukan lingkungan yang diizinkan. | High | Gunakan staging atau mock yang disetujui. |
| DR-D08-06 | Harga paket menggunakan snapshot historis. | Medium | Perbarui baseline sebelum pengujian harga. |
| DR-D08-07 | Validasi lengkap tujuan proyek belum tercakup dalam supporting KTC D07. | Medium | Usulkan skenario tambahan. |

Temuan merupakan hasil review rancangan dan tidak
diklasifikasikan sebagai defect SUT yang terkonfirmasi.

## 12. Test Data Summary

| Metric | Total |
|---|---:|
| Consultation Test Data | 6 |
| Order Test Data | 10 |
| Total Test Data | 16 |
| Positive Data | 7 |
| Negative Data | 7 |
| Boundary Data | 2 |
| Executed Test Cases | 0 |
| Passed Test Cases | 0 |
| Failed Test Cases | 0 |
| Not Run | 16 |
| Domain Review Findings | 7 |

## 13. Evidence Plan

| No | Evidence File | Description |
|---|---|---|
| 1 | 01-business-rules-specification.jpg | Business Rules Specification |
| 2 | 02-consultation-test-data.jpg | Consultation CSV Dataset |
| 3 | 03-order-test-data.jpg | Order CSV Dataset |
| 4 | 04-test-data-traceability.jpg | Test Data Traceability Matrix |

Evidence location:

    evidence/fy/d08/

Evidence akan dilengkapi setelah dokumen dan dataset
selesai disusun.

## 14. Conclusion

Business Rules and Test Data Specification menyediakan
rancangan data pengujian yang terstruktur untuk fitur
AI Consultation dan Order.

Dataset terdiri dari 16 data pengujian yang mencakup
positive testing, negative testing, dan boundary testing.

Dokumen ini mendukung requirement traceability,
keyword-driven testing, serta persiapan implementasi
test automation.

Seluruh data masih berstatus NOT_RUN. Aturan bisnis
yang belum terverifikasi memerlukan review dan
persetujuan QA Lead sebelum digunakan pada pengujian
aktual.

## 15. Document Approval

| Role | Name | Status |
|---|---|---|
| Domain Expert | Fiyado Yudha Witama | Prepared |
| QA Lead | Doni Nasution | Pending Review |
| Test Designer | Fitrah Gisma Ripan | Pending Coordination |
| Test Automation Expert | Ghatfani Muhammad Ilham | Pending Coordination |

## 16. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 1.0 | 2026-12-05 | Fiyado Yudha Witama | Initial business rules and test data specification |
