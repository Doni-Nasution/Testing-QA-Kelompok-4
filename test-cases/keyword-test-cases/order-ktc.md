# Order Keyword Test Cases

## 1. Document Information

| Information | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | fy |
| Role | Domain Expert |
| Day | D07 |
| Meeting | P7 |
| Version | 1.0 |
| Date | 04 December 2026 |
| Status | Draft - Ready for Review |

## 2. Introduction

Dokumen ini berisi rancangan Keyword Test Cases
untuk fitur layanan dan pemesanan pada aplikasi
Wave Projects Center.ID.

Pengujian dirancang menggunakan pendekatan
Keyword-Driven Testing dengan mengacu pada
Domain Layer Keywords yang telah disusun oleh
Test Automation Expert.

## 3. Objectives

1. Memvalidasi akses bagian layanan.
2. Memvalidasi akses halaman pemesanan.
3. Memvalidasi pengisian data pemesanan.
4. Memvalidasi field wajib.
5. Memvalidasi format email.
6. Memvalidasi format nomor WhatsApp.
7. Mendukung requirement traceability.
8. Mendukung implementasi automation testing.

## 4. Reference Documents

- docs/02-design/requirements-inventory.md
- keyword-library/domain/order.md
- test-cases/keyword-test-cases/keyword-test-cases.md
- unit-integration/README.md

## 5. Domain Keyword Inventory

| Keyword ID | Keyword Name | Type |
|---|---|---|
| DK-ORD-01 | Open Service Packages Section | Navigation |
| DK-ORD-02 | Open Order Page | Navigation |
| DK-ORD-03 | Fill Order Form | Navigation |
| DK-ORD-04 | Submit Order | Navigation |
| DK-ORD-05 | Verify Service Packages Section Is Displayed | Verification |
| DK-ORD-06 | Verify Order Page Is Displayed | Verification |
| DK-ORD-07 | Verify Order Field Has Value | Verification |
| DK-ORD-08 | Verify Order Validation Message Is Displayed | Verification |

## 6. Test Data

Seluruh data berikut merupakan data simulasi.

| Data ID | Field | Value |
|---|---|---|
| TD-ORD-01 | nama | QA Test User |
| TD-ORD-02 | email | qa@example.com |
| TD-ORD-03 | whatsapp | 081234567890 |
| TD-ORD-04 | paket | Starter / Landing Page |
| TD-ORD-05 | nama | Empty |
| TD-ORD-06 | email | invalid-email |
| TD-ORD-07 | whatsapp | abc123 |

Data simulasi tidak boleh dikirimkan ke
server produksi melalui proses pemesanan.

## 7. Keyword Test Case Inventory

| KTC ID | Scenario | Type | Priority |
|---|---|---|---|
| KTC-ORD-01 | Access service packages section | Positive | High |
| KTC-ORD-02 | Access order page | Positive | High |
| KTC-ORD-03 | Fill valid order data | Positive | High |
| KTC-ORD-04 | Validate required name field | Negative | High |
| KTC-ORD-05 | Validate invalid email | Negative | High |
| KTC-ORD-06 | Validate invalid WhatsApp | Negative | High |

## 8. Detailed Keyword Test Cases

### KTC-ORD-01 - Access Service Packages Section

Objective:
Memastikan pengguna dapat mengakses bagian layanan.

Precondition:
Homepage tersedia.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-ORD-01 | Open Service Packages Section | - |
| 2 | DK-ORD-05 | Verify Service Packages Section Is Displayed | - |

Expected Result:
Bagian layanan terlihat dan URL memuat anchor
#features sesuai definisi keyword saat ini.

Requirement:
FR-003, FR-004 (related).

Execution Status: Not Executed.

Note:
Kesesuaian anchor #features dengan tujuan navigasi
layanan masih memerlukan validasi requirement.

### KTC-ORD-02 - Access Order Page

Objective:
Memastikan halaman pemesanan tersedia.

Precondition:
Lingkungan pengujian telah disetujui.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-ORD-02 | Open Order Page | - |
| 2 | DK-ORD-06 | Verify Order Page Is Displayed | timeout=30s |

Expected Result:
Halaman checkout dan form pemesanan terlihat.

Requirement:
FR-008 (related).

Execution Status: Not Executed.

Readiness:
Blocked pending approved environment.

### KTC-ORD-03 - Fill Valid Order Data

Objective:
Memastikan field pemesanan dapat menerima
data simulasi dengan format valid.

Precondition:
Halaman pemesanan tersedia pada lingkungan
pengujian yang telah disetujui.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-ORD-02 | Open Order Page | - |
| 2 | DK-ORD-03 | Fill Order Form | nama=QA Test User; email=qa@example.com; whatsapp=081234567890; paket=Starter / Landing Page |
| 3 | DK-ORD-07 | Verify Order Field Has Value | field=nama; expected=QA Test User |
| 4 | DK-ORD-07 | Verify Order Field Has Value | field=email; expected=qa@example.com |
| 5 | DK-ORD-07 | Verify Order Field Has Value | field=whatsapp; expected=081234567890 |

Expected Result:
Field nama, email, dan WhatsApp berisi nilai
yang telah dimasukkan.

Requirement:
FR-008 (candidate mapping).

Execution Status: Not Executed.

Note:
Skenario tidak melakukan submit order dan
belum memverifikasi nilai paket yang dipilih.

### KTC-ORD-04 - Validate Required Name Field

Objective:
Memastikan field nama wajib diisi.

Test Data:
nama kosong.

Proposed Keywords:
- DK-ORD-02
- DK-ORD-03
- DK-ORD-08

Expected Result:
Validasi HTML5 required aktif pada field nama.

Requirement:
FR-008 (candidate mapping).

Execution Status: Not Executed.

Readiness:
Blocked - keyword refinement required.

Note:
DK-ORD-03 mendefinisikan nama sebagai parameter
wajib. Dukungan nilai kosong perlu dikonfirmasi.
Parameter expected_message juga belum ditentukan.

### KTC-ORD-05 - Validate Invalid Email

Objective:
Memastikan format email tidak valid dapat ditolak.

Test Data:
email=invalid-email.

Proposed Keywords:
- DK-ORD-02
- DK-ORD-03
- DK-ORD-08

Expected Result:
Input email tidak valid terdeteksi apabila
field email menerapkan validasi format.

Requirement:
FR-008 (candidate mapping).

Execution Status: Not Executed.

Readiness:
Blocked - validation mechanism needs confirmation.

Note:
Tipe field email dan mekanisme validasinya
perlu dikonfirmasi melalui inspeksi atau
lingkungan pengujian yang disetujui.

### KTC-ORD-06 - Validate Invalid WhatsApp

Objective:
Memastikan format nomor WhatsApp tidak valid
dapat ditolak oleh validasi sisi klien.

Test Data:
whatsapp=abc123.

Proposed Keywords:
- DK-ORD-02
- DK-ORD-03
- DK-ORD-08

Expected Result:
Validasi pattern HTML5 mendeteksi input
WhatsApp yang tidak sesuai format.

Requirement:
FR-008 (candidate mapping).

Execution Status: Not Executed.

Readiness:
Blocked - keyword refinement required.

Note:
Validasi menggunakan mekanisme native HTML5.
Pesan error tidak harus tersedia sebagai
elemen teks terpisah pada DOM.

## 9. Requirement Traceability

| KTC ID | Parent KTC | Reference TC | Requirement | Test Condition |
|---|---|---|---|---|
| KTC-ORD-01 | KTC-003 | TC-003 | FR-003 | TCN-013 |
| KTC-ORD-02 | KTC-009 | TC-009 | FR-008 | TCN-018 |
| KTC-ORD-03 | KTC-011 | TC-011 | FR-009, FR-010 | TCN-019, TCN-020 |
| KTC-ORD-04 | KTC-012 | TC-012 | FR-010 | TCN-020 |
| KTC-ORD-05 | KTC-013 | TC-013 | FR-011 | TCN-021 |
| KTC-ORD-06 | KTC-014 | TC-014 | FR-011 | TCN-021 |

Dokumen ini merupakan rincian skenario pendukung
Keyword Test Cases utama yang disusun oleh
Test Designer (D.3).

FR-004 belum diverifikasi secara langsung karena
keyword pemeriksaan konten paket dan harga
belum tersedia.

Pemetaan masih memerlukan persetujuan QA Lead.

## 10. Keyword Coverage

| Keyword ID | Related KTC | Status |
|---|---|---|
| DK-ORD-01 | KTC-ORD-01 | Designed |
| DK-ORD-02 | KTC-ORD-02 to 06 | Designed / Proposed |
| DK-ORD-03 | KTC-ORD-03 to 06 | Designed / Proposed |
| DK-ORD-04 | None | Excluded |
| DK-ORD-05 | KTC-ORD-01 | Designed |
| DK-ORD-06 | KTC-ORD-02 | Designed |
| DK-ORD-07 | KTC-ORD-03 | Designed |
| DK-ORD-08 | KTC-ORD-04 to 06 | Proposed |

DK-ORD-04 tidak digunakan karena dapat
memicu proses transaksi atau pembayaran.

## 11. Domain Review Findings

### KRF-ORD-01 - Service Navigation Anchor

Observation:
Domain keyword menggunakan anchor #features
untuk navigasi bagian layanan.

Recommendation:
Validasi kesesuaian tujuan navigasi dengan
requirement bisnis layanan.

Status: Open.

### KRF-ORD-02 - Native HTML5 Validation

Observation:
Validasi required dan pattern WhatsApp
menggunakan mekanisme native HTML5.

Recommendation:
Pertimbangkan pemeriksaan validity.valueMissing,
validity.patternMismatch, dan validationMessage
sesuai jenis field.

Status: Open.

### KRF-ORD-03 - Negative Test Data Support

Observation:
Dukungan nilai kosong atau tidak valid pada
Fill Order Form belum dikonfirmasi.

Recommendation:
Koordinasikan parameter keyword untuk
mendukung negative test cases.

Status: Open.

### KRF-ORD-04 - Transaction Restriction

Observation:
Submit Order dapat memicu proses pembayaran.

Recommendation:
Nonaktifkan keyword Submit Order pada produksi.
Gunakan sandbox dengan izin resmi apabila
pengujian transaksi diperlukan.

Status: Open.

## 12. Execution Summary

| Description | Total |
|---|---:|
| Designed and proposed test cases | 6 |
| Positive scenarios | 3 |
| Negative scenarios | 3 |
| Executed | 0 |
| Passed | 0 |
| Failed | 0 |
| Not Executed | 6 |

Dokumen ini merupakan rancangan pengujian,
bukan laporan hasil eksekusi pengujian.

## 13. Testing Restrictions

1. Tidak melakukan transaksi nyata.
2. Tidak menggunakan data pribadi asli.
3. Tidak menjalankan Submit Order pada produksi.
4. Tidak mengakses checkout untuk pengujian live
   sebelum batasan README diklarifikasi.
5. Menggunakan staging atau sandbox dengan izin.
6. Melakukan koordinasi dengan QA Lead.
7. Tidak mengubah keyword milik anggota lain
   tanpa koordinasi.

## 14. Conclusion

Dokumen Order Keyword Test Cases menghasilkan
enam rancangan skenario pengujian yang terdiri
dari tiga skenario positif dan tiga negatif.

Rancangan mengacu pada delapan Domain Layer
Keywords milik Test Automation Expert.

Skenario negatif masih membutuhkan penyempurnaan
keyword dan validasi requirement.

Seluruh skenario belum dieksekusi terhadap SUT.

## 15. Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | 04-12-2026 | Initial Order KTC Draft | Fiyado Yudha Witama |