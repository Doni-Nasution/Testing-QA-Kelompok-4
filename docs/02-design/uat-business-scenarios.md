
# UAT Business Scenarios and Acceptance Criteria

## 1. Document Information

| Information | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| System Under Test | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | FY |
| Role | Domain Expert (D.2) |
| Day | D09 |
| Meeting | P9 |
| Version | 1.0 |
| Status | Draft - Pending Review |
| Reviewer | QA Lead |

## 2. Introduction

### 2.1 Background

User Acceptance Testing (UAT) merupakan tahapan
pengujian untuk mengevaluasi kesesuaian sistem
dengan kebutuhan bisnis dan kebutuhan pengguna.

Dokumen ini disusun untuk mendukung persiapan UAT
pada Wave Projects Center.ID, khususnya fitur
layanan, konsultasi AI, dan pemesanan.

Penyusunan skenario mengacu pada Functional
Requirements, Business Rules Reference Model,
Keyword Test Cases, serta struktur dataset UAT
yang tersedia pada repository.

### 2.2 Objectives

1. Mengidentifikasi skenario bisnis pengguna.
2. Mendefinisikan UAT Acceptance Criteria.
3. Menentukan precondition dan postcondition.
4. Mengidentifikasi kebutuhan data pengujian.
5. Menyusun requirement traceability.
6. Mendukung koordinasi pelaksanaan UAT.
7. Memastikan pengujian sesuai kebutuhan bisnis.

### 2.3 Scope

Ruang lingkup rancangan UAT meliputi:

- Service Packages.
- AI Consultation Navigation.
- AI Consultation Input.
- AI Consultation Response.
- Order Form Navigation.
- Customer Information.
- Required Fields Validation.
- Email Format Validation.
- WhatsApp Format Validation.

Pengiriman pesan AI, submit order, dan pembayaran
tidak dilakukan pada tahap penyusunan dokumen.

## 3. Reference Documents

| No | Reference |
|---|---|
| 1 | docs/02-design/requirements-inventory.md |
| 2 | docs/02-design/business-rules-testing.md |
| 3 | docs/02-design/business-rules-test-data.md |
| 4 | test-cases/keyword-test-cases/consultation-ktc.md |
| 5 | test-cases/keyword-test-cases/order-ktc.md |
| 6 | test-data/domain/consultation-test-data.csv |
| 7 | test-data/domain/order-test-data.csv |
| 8 | test-data/uat/uat_messages.csv |
| 9 | test-data/uat/uat_orders.csv |
| 10 | test-data/uat/uat_users.csv |

Pemetaan dataset UAT masih bersifat awal karena
isi setiap record dan prosedur UAT kelompok
memerlukan review lebih lanjut.

## 4. Business Requirements

| Requirement ID | Business Requirement |
|---|---|
| FR-003 | Akses bagian layanan |
| FR-004 | Informasi paket dan harga |
| FR-006 | Input konsultasi AI |
| FR-007 | Respons konsultasi AI |
| FR-008 | Formulir checkout pemesanan |
| FR-009 | Input informasi pelanggan dan proyek |
| FR-010 | Validasi kelengkapan data pemesanan |
| FR-011 | Validasi format email dan WhatsApp |

## 5. UAT Participants

| Role | Responsibility |
|---|---|
| QA Lead | Review dan persetujuan rencana UAT |
| Domain Expert | Validasi kebutuhan dan skenario bisnis |
| Test Designer | Penyusunan dan review test case |
| Test Automation Expert | Dukungan teknis pengujian |
| Business User | Evaluasi kesesuaian kebutuhan pengguna |

Business User merupakan peran yang diusulkan.
Peserta UAT aktual belum ditentukan.

## 6. UAT Preconditions

1. Lingkungan pengujian telah disetujui.
2. Functional Requirements tersedia.
3. Test data telah ditinjau.
4. Skenario UAT telah disetujui QA Lead.
5. Pengguna memahami tujuan pengujian.
6. Data pengujian tidak menggunakan data pribadi asli.
7. Pengujian transaksi menggunakan sandbox jika tersedia.
8. Pengujian mengikuti batasan repository dan pemilik SUT.

## 7. Business Scenario Inventory

| Scenario ID | Business Scenario | Type | Priority |
|---|---|---|---|
| UAT-FY-001 | Access Service Packages | Positive | High |
| UAT-FY-002 | View Package Information | Positive | High |
| UAT-FY-003 | Access AI Consultation | Positive | High |
| UAT-FY-004 | Enter Consultation Message | Positive | High |
| UAT-FY-005 | Empty Consultation Message | Negative | Medium |
| UAT-FY-006 | Receive AI Consultation Response | Positive | High |
| UAT-FY-007 | Access Order Form | Positive | High |
| UAT-FY-008 | Enter Valid Customer Information | Positive | High |
| UAT-FY-009 | Empty Required Customer Name | Negative | High |
| UAT-FY-010 | Invalid Email Format | Negative | High |
| UAT-FY-011 | Invalid WhatsApp Format | Negative | High |
| UAT-FY-012 | Empty Project Description | Negative | High |

Scenario ID menggunakan prefix UAT-FY untuk
membedakan rancangan Domain Expert dari skenario
UAT anggota kelompok lainnya.

## 8. Detailed UAT Business Scenarios

### 8.1 UAT-FY-001 - Access Service Packages

| Attribute | Description |
|---|---|
| Requirement | FR-003 |
| Actor | Customer |
| Type | Positive |
| Precondition | Homepage tersedia |
| Test Data | Navigation menu |
| Expected Result | Bagian layanan ditampilkan |
| Postcondition | Pengguna dapat melihat bagian layanan |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada halaman utama.

When pengguna memilih menu layanan.

Then sistem menampilkan bagian layanan yang sesuai.

### 8.2 UAT-FY-002 - View Package Information

| Attribute | Description |
|---|---|
| Requirement | FR-004 |
| Actor | Customer |
| Type | Positive |
| Precondition | Bagian paket tersedia |
| Test Data | Package information |
| Expected Result | Informasi paket dan harga ditampilkan |
| Postcondition | Pengguna memperoleh informasi paket |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada bagian paket layanan.

When pengguna melihat informasi paket.

Then sistem menampilkan nama dan harga paket
sesuai baseline bisnis yang telah disetujui.

Harga aktual perlu diverifikasi sebelum eksekusi.

### 8.3 UAT-FY-003 - Access AI Consultation

| Attribute | Description |
|---|---|
| Requirement | FR-006 |
| Actor | Customer |
| Type | Positive |
| Precondition | Homepage tersedia |
| Test Data | Navigation or CTA |
| Expected Result | Halaman konsultasi ditampilkan |
| Postcondition | Kolom konsultasi tersedia |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada halaman utama.

When pengguna memilih menu konsultasi AI.

Then sistem menampilkan halaman konsultasi
beserta kolom input pesan.

### 8.4 UAT-FY-004 - Enter Consultation Message

| Attribute | Description |
|---|---|
| Requirement | FR-006 |
| Actor | Customer |
| Type | Positive |
| Precondition | Halaman konsultasi tersedia |
| Test Data | Valid consultation message |
| Expected Result | Pesan dapat dimasukkan |
| Postcondition | Pesan berada pada kolom input |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada halaman konsultasi AI.

When pengguna memasukkan pesan konsultasi.

Then sistem menampilkan pesan pada kolom input
sesuai dengan data yang dimasukkan.

Pesan tidak dikirim pada tahap ini.

### 8.5 UAT-FY-005 - Empty Consultation Message

| Attribute | Description |
|---|---|
| Requirement | FR-006 |
| Actor | Customer |
| Type | Negative |
| Precondition | Halaman konsultasi tersedia |
| Test Data | Empty message |
| Expected Result | Candidate rejection |
| Postcondition | Tidak ada pesan kosong yang terkirim |
| Readiness | Pending business validation |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada halaman konsultasi AI.

When pengguna mencoba mengirim pesan kosong.

Then sistem diharapkan mencegah pengiriman pesan
kosong sesuai aturan bisnis yang disetujui.

Skenario ini merupakan usulan dan memerlukan
validasi aturan bisnis serta lingkungan yang aman.

### 8.6 UAT-FY-006 - Receive AI Consultation Response

| Attribute | Description |
|---|---|
| Requirement | FR-007 |
| Actor | Customer |
| Type | Positive |
| Precondition | Authorized test environment |
| Test Data | Valid consultation message |
| Expected Result | Respons AI tidak kosong |
| Postcondition | Pengguna menerima respons |
| Readiness | Blocked - Permission required |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada lingkungan konsultasi
yang telah disetujui untuk pengujian.

When pengguna mengirimkan pesan konsultasi valid.

Then sistem menampilkan respons konsultasi
yang tidak kosong.

Pengujian ini tidak boleh dilakukan pada produksi
tanpa izin pemilik SUT.

### 8.7 UAT-FY-007 - Access Order Form

| Attribute | Description |
|---|---|
| Requirement | FR-008 |
| Actor | Customer |
| Type | Positive |
| Precondition | Authorized test environment |
| Test Data | Order navigation |
| Expected Result | Formulir pemesanan ditampilkan |
| Postcondition | Formulir tersedia |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada halaman layanan
di lingkungan pengujian yang disetujui.

When pengguna memilih menu pemesanan.

Then sistem menampilkan formulir pemesanan.

### 8.8 UAT-FY-008 - Enter Valid Customer Information

| Attribute | Description |
|---|---|
| Requirement | FR-009 |
| Actor | Customer |
| Type | Positive |
| Precondition | Formulir pemesanan tersedia |
| Test Data | Synthetic customer information |
| Expected Result | Data dapat dimasukkan |
| Postcondition | Formulir terisi tanpa submit |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada formulir pemesanan.

When pengguna memasukkan nama, email, WhatsApp,
paket, dan tujuan proyek yang valid.

Then sistem menampilkan data sesuai input pengguna.

Tidak dilakukan submit order atau pembayaran.

### 8.9 UAT-FY-009 - Empty Required Customer Name

| Attribute | Description |
|---|---|
| Requirement | FR-010 |
| Business Rule | BR-01, BR-08 |
| Actor | Customer |
| Type | Negative |
| Test Data | Empty customer name |
| Expected Result | Required field validation |
| Readiness | Pending validation |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada formulir pemesanan.

When pengguna mengosongkan nama pelanggan dan
memicu validasi pada lingkungan yang disetujui.

Then sistem diharapkan menolak data yang tidak lengkap.

### 8.10 UAT-FY-010 - Invalid Email Format

| Attribute | Description |
|---|---|
| Requirement | FR-011 |
| Business Rule | BR-02 |
| Actor | Customer |
| Type | Negative |
| Test Data | invalid-email |
| Expected Result | Invalid email rejected |
| Readiness | Pending validation |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada formulir pemesanan.

When pengguna memasukkan email dengan format
tidak valid dan memicu validasi yang aman.

Then sistem diharapkan menolak format email tersebut.

### 8.11 UAT-FY-011 - Invalid WhatsApp Format

| Attribute | Description |
|---|---|
| Requirement | FR-011 |
| Business Rule | BR-03 |
| Actor | Customer |
| Type | Negative |
| Test Data | 08ABC12345 |
| Expected Result | Invalid WhatsApp rejected |
| Readiness | Pending validation |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada formulir pemesanan.

When pengguna memasukkan nomor WhatsApp yang
mengandung huruf dan memicu validasi yang aman.

Then sistem diharapkan menolak format tersebut.

Aturan format aktual perlu dikonfirmasi terhadap SUT.

### 8.12 UAT-FY-012 - Empty Project Description

| Attribute | Description |
|---|---|
| Requirement | FR-009, FR-010 |
| Business Rule | BR-07, BR-08 |
| Actor | Customer |
| Type | Negative |
| Test Data | Empty project description |
| Expected Result | Candidate required field rejection |
| Readiness | Proposed additional scenario |
| Execution Status | NOT_RUN |

Acceptance Criteria:

Given pengguna berada pada formulir pemesanan.

When pengguna mengosongkan tujuan proyek.

Then sistem diharapkan menolak data yang tidak lengkap
apabila tujuan proyek ditetapkan sebagai field wajib.

Skenario ini berasal dari reference model D05
dan memerlukan persetujuan aturan bisnis aktual.

## 9. UAT Traceability Matrix

| UAT ID | Requirement | Related Parent KTC | D08 Data Reference |
|---|---|---|---|
| UAT-FY-001 | FR-003 | KTC-003 | TD-ORD-001 |
| UAT-FY-002 | FR-004 | KTC-004 | TBD |
| UAT-FY-003 | FR-006 | KTC-006 | TD-CON-001, TD-CON-002 |
| UAT-FY-004 | FR-006 | KTC-006 | TD-CON-003 |
| UAT-FY-005 | FR-006 | KTC-007 | TD-CON-004 |
| UAT-FY-006 | FR-007 | KTC-008 | TD-CON-006 |
| UAT-FY-007 | FR-008 | KTC-009 | TD-ORD-002 |
| UAT-FY-008 | FR-009 | KTC-011 | TD-ORD-003 |
| UAT-FY-009 | FR-010 | KTC-012 | TD-ORD-004 |
| UAT-FY-010 | FR-011 | KTC-013 | TD-ORD-007 |
| UAT-FY-011 | FR-011 | KTC-014 | TD-ORD-008 |
| UAT-FY-012 | FR-009, FR-010 | TBD | Proposed |

Pemetaan menunjukkan hubungan rancangan skenario
dan bukan bukti bahwa requirement telah lulus uji.

KTC-011 merupakan referensi terkait dan belum
menjamin cakupan pengisian seluruh field proyek.

## 10. UAT Entry Criteria

- Requirement telah disetujui.
- Test scenario telah direview.
- Test data tersedia dan sesuai.
- Lingkungan pengujian telah disetujui.
- Peserta UAT telah ditentukan.
- Risiko pengujian telah dievaluasi.

## 11. Proposed UAT Exit Criteria

- Seluruh skenario wajib telah dievaluasi.
- Hasil aktual telah didokumentasikan.
- Temuan telah diklasifikasikan.
- Tidak terdapat defect kritis yang belum ditangani.
- Skenario yang terblokir telah didokumentasikan.
- Business User memberikan persetujuan.
- QA Lead menyetujui hasil pengujian.

Exit criteria tersebut merupakan usulan dan
memerlukan persetujuan tim.

## 12. UAT Result Classification

| Status | Description |
|---|---|
| PASS | Actual result meets acceptance criteria |
| FAIL | Actual result does not meet acceptance criteria |
| BLOCKED | Execution cannot proceed |
| NOT_RUN | Scenario has not been executed |

## 13. UAT Scenario Summary

| Metric | Total |
|---|---:|
| Total Scenarios | 12 |
| Positive Scenarios | 7 |
| Negative Scenarios | 5 |
| Executed | 0 |
| Passed | 0 |
| Failed | 0 |
| Not Run | 12 |

## 14. Execution Restrictions

- Tidak mengirim pesan AI pada produksi.
- Tidak melakukan submit order pada produksi.
- Tidak memicu payment gateway.
- Tidak menggunakan data pelanggan asli.
- Tidak mengubah data produksi.
- Tidak mengakses checkout aktual apabila dilarang
  oleh kebijakan repository.
- Pengujian yang berpotensi mengubah data memerlukan
  lingkungan dan izin yang sesuai.

## 15. Evidence Plan

| No | Evidence File |
|---|---|
| 1 | 01-uat-business-scenarios.jpg |
| 2 | 02-uat-acceptance-criteria.jpg |
| 3 | 03-uat-test-data-review.jpg |
| 4 | 04-uat-traceability.jpg |

## 16. Conclusion

Dokumen ini menyediakan 12 rancangan skenario UAT
yang terdiri dari tujuh skenario positif dan lima
skenario negatif.

Skenario disusun untuk mendukung evaluasi kebutuhan
bisnis pada fitur layanan, konsultasi, dan pemesanan.

Seluruh skenario masih berstatus NOT_RUN dan
memerlukan review serta persetujuan QA Lead.

## 17. Document Approval

| Role | Status |
|---|---|
| Domain Expert | Prepared |
| QA Lead | Pending Review |
| Test Designer | Pending Coordination |
| Test Automation Expert | Pending Coordination |
| Business User | Not Assigned |
