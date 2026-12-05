
# Consultation Keyword Test Cases

## 1. Document Information

| Information | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | fy |
| Role | Domain Expert (D.2) |
| Day | D07 |
| Meeting | P7 |
| Version | 1.0 |
| Date | 04 December 2026 |
| Status | Draft - Ready for Review |

## 2. Introduction

Dokumen ini berisi rancangan Keyword Test Cases
untuk fitur konsultasi berbasis AI pada aplikasi
Wave Projects Center.ID.

Pengujian dirancang menggunakan pendekatan
Keyword-Driven Testing dengan mengacu pada
Domain Layer Keywords yang telah disusun oleh
Test Automation Expert.

Dokumen ini mendukung koordinasi antara Domain
Expert, Test Designer, dan Test Automation Expert
dalam pengembangan pengujian perangkat lunak.

## 3. Objectives

1. Memvalidasi akses halaman konsultasi AI.
2. Memvalidasi navigasi melalui menu utama.
3. Memvalidasi navigasi melalui tombol CTA.
4. Memvalidasi pengisian pesan konsultasi.
5. Merancang validasi pesan kosong.
6. Merancang pemeriksaan respons AI.
7. Mendukung requirement traceability.
8. Mendukung pengembangan automation testing.

## 4. Reference Documents

- docs/02-design/requirements-inventory.md
- keyword-library/domain/consultation.md
- test-cases/keyword-test-cases/keyword-test-cases.md
- unit-integration/README.md
- ISO/IEC/IEEE 29119-5:2024

## 5. Domain Keyword Inventory

| Keyword ID | Keyword Name | Type |
|---|---|---|
| DK-CON-01 | Open Consultation Chat | Navigation |
| DK-CON-02 | Enter Consultation Message | Navigation |
| DK-CON-03 | Send Consultation Message | Navigation |
| DK-CON-04 | Verify Consultation Page Is Displayed | Verification |
| DK-CON-05 | Verify Consultation Message Is Entered | Verification |
| DK-CON-06 | Verify Consultation Response Is Displayed | Verification |

## 6. Test Data

| Data ID | Parameter | Value |
|---|---|---|
| TD-CON-01 | entry | nav |
| TD-CON-02 | entry | cta |
| TD-CON-03 | message | Apa saja layanan pembuatan website yang tersedia? |
| TD-CON-04 | message | Berapa harga paket Starter? |
| TD-CON-05 | message | Empty |
| TD-CON-06 | timeout | 30s |
| TD-CON-07 | min_length | 1 |

Seluruh data merupakan data simulasi dan tidak
mengandung informasi pribadi pengguna.

## 7. Keyword Test Case Inventory

| KTC ID | Scenario | Type | Priority |
|---|---|---|---|
| KTC-CON-01 | Access consultation via navigation | Positive | High |
| KTC-CON-02 | Access consultation via CTA | Positive | High |
| KTC-CON-03 | Enter consultation message | Positive | High |
| KTC-CON-04 | Validate empty consultation message | Negative | High |
| KTC-CON-05 | Verify AI consultation response | Positive | High |

## 8. Detailed Keyword Test Cases

### KTC-CON-01 - Access Consultation via Navigation

Objective:
Memastikan pengguna dapat mengakses halaman
konsultasi AI melalui menu navigasi.

Precondition:
Homepage tersedia pada lingkungan pengujian
yang disetujui.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-CON-01 | Open Consultation Chat | entry=nav |
| 2 | DK-CON-04 | Verify Consultation Page Is Displayed | timeout=30s |

Expected Result:
Halaman konsultasi AI ditampilkan, URL memuat
/chat, dan kolom input pesan terlihat.

Requirement:
FR-006 (candidate mapping).

Execution Status: Not Executed.

### KTC-CON-02 - Access Consultation via CTA

Objective:
Memastikan pengguna dapat mengakses halaman
konsultasi melalui tombol Konsultasi Gratis.

Precondition:
Homepage dan tombol CTA tersedia.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-CON-01 | Open Consultation Chat | entry=cta |
| 2 | DK-CON-04 | Verify Consultation Page Is Displayed | timeout=30s |

Expected Result:
Pengguna diarahkan ke halaman konsultasi AI
dan kolom input pesan terlihat.

Requirement:
FR-006 (candidate mapping).

Execution Status: Not Executed.

### KTC-CON-03 - Enter Consultation Message

Objective:
Memastikan kolom konsultasi dapat menerima
pesan yang dimasukkan pengguna.

Precondition:
Halaman konsultasi tersedia.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-CON-01 | Open Consultation Chat | entry=nav |
| 2 | DK-CON-04 | Verify Consultation Page Is Displayed | timeout=30s |
| 3 | DK-CON-02 | Enter Consultation Message | message=Apa saja layanan pembuatan website yang tersedia? |
| 4 | DK-CON-05 | Verify Consultation Message Is Entered | expected_message=Apa saja layanan pembuatan website yang tersedia? |

Expected Result:
Kolom input berisi pesan sesuai dengan data
yang dimasukkan.

Requirement:
FR-006 (candidate mapping).

Execution Status: Not Executed.

Note:
Pesan hanya diketik dan tidak dikirim ke server.

### KTC-CON-04 - Validate Empty Consultation Message

Objective:
Merancang validasi untuk mencegah pengiriman
pesan konsultasi kosong.

Test Data:
message=Empty.

Precondition:
Halaman konsultasi tersedia.

Proposed Keywords:
- DK-CON-01
- DK-CON-04

Expected Result:
Sistem mencegah pengiriman pesan kosong
sesuai aturan bisnis yang telah disetujui.

Requirement:
FR-006 (candidate mapping).

Execution Status: Not Executed.

Readiness:
Blocked - keyword refinement required.

Note:
Domain Layer saat ini belum memiliki keyword
khusus untuk memverifikasi tombol kirim
nonaktif atau validasi pesan kosong.

Diperlukan pengembangan keyword tambahan
dan konfirmasi aturan bisnis.

### KTC-CON-05 - Verify AI Consultation Response

Objective:
Memastikan sistem dapat menampilkan respons AI
setelah pengguna mengirimkan pesan konsultasi.

Precondition:
1. Staging atau sandbox tersedia.
2. Izin pengujian dari pemilik SUT tersedia.
3. Penggunaan kuota AI telah disetujui.
4. Konfigurasi pengujian write telah disetujui.

| Step | Keyword ID | Keyword | Parameters |
|---|---|---|---|
| 1 | DK-CON-01 | Open Consultation Chat | entry=nav |
| 2 | DK-CON-04 | Verify Consultation Page Is Displayed | timeout=30s |
| 3 | DK-CON-03 | Send Consultation Message | message=Berapa harga paket Starter? |
| 4 | DK-CON-06 | Verify Consultation Response Is Displayed | timeout=30s; min_length=1 |

Expected Result:
Area respons AI menampilkan teks dengan
panjang minimal satu karakter.

Requirement:
FR-007 (related).

Execution Status: Not Executed.

Readiness:
Blocked - approved staging and owner
permission required.

Note:
Skenario ini tidak boleh dijalankan pada
lingkungan produksi.

Respons AI bersifat nondeterministik sehingga
tidak dilakukan perbandingan teks secara persis.

Respons yang tidak kosong belum membuktikan
akurasi informasi bisnis yang diberikan AI.

## 9. Requirement Traceability

| KTC ID | Parent KTC | Reference TC | Requirement | Test Condition |
|---|---|---|---|---|
| KTC-CON-01 | KTC-006 | TC-006 | FR-006 | TCN-016 |
| KTC-CON-02 | KTC-006 | TC-006 | FR-006 | TCN-016 |
| KTC-CON-03 | KTC-006 | TC-006 | FR-006 | TCN-016 |
| KTC-CON-04 | KTC-007 | TC-007 | FR-006 | TCN-016 |
| KTC-CON-05 | KTC-008 | TC-008 | FR-007 | TCN-017 |

Dokumen ini merupakan rincian skenario pendukung
Keyword Test Cases utama yang disusun oleh
Test Designer (D.3).

Pemetaan mengacu pada dokumen
keyword-test-cases.md dan masih memerlukan
persetujuan QA Lead.

## 10. Keyword Coverage

| Keyword ID | Related KTC | Status |
|---|---|---|
| DK-CON-01 | KTC-CON-01 to 05 | Designed / Proposed |
| DK-CON-02 | KTC-CON-03 | Designed |
| DK-CON-03 | KTC-CON-05 | Restricted |
| DK-CON-04 | KTC-CON-01 to 05 | Designed / Proposed |
| DK-CON-05 | KTC-CON-03 | Designed |
| DK-CON-06 | KTC-CON-05 | Restricted |

Seluruh enam Domain Keyword telah direferensikan
dalam rancangan pengujian.

Keyword coverage pada dokumen ini tidak
menunjukkan coverage hasil eksekusi.

## 11. Domain Review Findings

### KRF-CON-01 - AI Response Characteristics

Observation:
Respons AI bersifat nondeterministik.

Recommendation:
Gunakan pemeriksaan keberadaan respons dan
evaluasi aturan bisnis secara terpisah.

Status: Open.

### KRF-CON-02 - Empty Message Validation

Observation:
Belum tersedia keyword khusus untuk
memverifikasi validasi pesan kosong.

Recommendation:
Koordinasikan pengembangan keyword validasi
dengan Test Automation Expert.

Status: Open.

### KRF-CON-03 - AI Usage Restriction

Observation:
Pengiriman pesan dapat menggunakan kuota
AI milik pemilik aplikasi.

Recommendation:
Pengujian pengiriman pesan hanya dilakukan
pada lingkungan yang disetujui dengan izin
pemilik aplikasi.

Status: Open.

### KRF-CON-04 - Test Interface Dependency

Observation:
Beberapa Test Interface Layer Keywords
masih direncanakan pada D08.

Recommendation:
Lakukan sinkronisasi Domain Keyword dan
Test Interface Layer sebelum eksekusi.

Status: Open.

### KRF-CON-05 - Business Information Accuracy

Observation:
Pemeriksaan respons tidak kosong belum
memastikan informasi layanan dan harga benar.

Recommendation:
Rancang validasi fakta bisnis berdasarkan
informasi layanan dan harga yang telah
disetujui oleh pemilik aplikasi.

Status: Open.

## 12. Execution Summary

| Description | Total |
|---|---:|
| Designed and proposed test cases | 5 |
| Positive scenarios | 4 |
| Negative scenarios | 1 |
| Executed | 0 |
| Passed | 0 |
| Failed | 0 |
| Not Executed | 5 |

Dokumen ini merupakan rancangan pengujian,
bukan laporan hasil eksekusi pengujian.

## 13. Testing Restrictions

1. Tidak mengirim pesan AI pada produksi.
2. Tidak menggunakan data pribadi asli.
3. Tidak menghabiskan kuota AI pemilik aplikasi.
4. Tidak melakukan pengujian write tanpa izin.
5. Menggunakan staging atau sandbox yang disetujui.
6. Melakukan koordinasi dengan QA Lead.
7. Tidak mengubah keyword anggota lain tanpa izin.
8. Tidak mengklaim hasil Passed tanpa eksekusi.

## 14. Conclusion

Dokumen Consultation Keyword Test Cases
menghasilkan lima rancangan skenario pengujian
yang terdiri dari empat skenario positif dan
satu skenario negatif.

Rancangan mengacu pada enam Domain Layer
Keywords yang telah disusun oleh Test
Automation Expert.

Sebagian skenario masih membutuhkan
penyempurnaan keyword, validasi requirement,
dan persetujuan lingkungan pengujian.

Dokumen ini mendukung koordinasi antara
Domain Expert (D.2), Test Designer (D.3),
dan Test Automation Expert (D.4).

Seluruh skenario belum dieksekusi terhadap SUT.

## 15. Revision History

| Version | Date | Description | Author |
|---|---|---|---|
| 1.0 | 04-12-2026 | Initial Consultation KTC Draft | Fiyado Yudha Witama |
