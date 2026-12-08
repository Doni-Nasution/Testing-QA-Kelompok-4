# Change Impact Analysis

## 1. Document Information

| Attribute      | Description                          |
| -------------- | ------------------------------------ |
| Document ID    | CIA-D12-FG                           |
| Document Title | Change Impact Analysis               |
| Project        | Testing QA - Wave Projects Center.ID |
| Author         | Fitrah Gisma Ripan                   |
| Member Code    | FG                                   |
| Task           | D12 - P11                            |
| Version        | 1.0                                  |
| Date           | 2026-12-07                           |
| Status         | Draft - Pending Review               |

## 2. Introduction

### 2.1 Background

Perubahan dan penambahan Business Rules and Test Data Specification pada D08 memerlukan analisis dampak terhadap test case dan cakupan regression testing.

Analisis ini dilakukan untuk mengidentifikasi test case yang berpotensi terdampak oleh aturan bisnis, kebutuhan fungsional, dan dataset baru yang telah disusun oleh Domain Expert.

### 2.2 Objectives

1. Mengidentifikasi area sistem yang terdampak oleh perubahan baseline aturan bisnis dan test data.
2. Memetakan hubungan antara requirement, business rule, test case, dan regression dataset.
3. Menentukan prioritas regression testing.
4. Mengidentifikasi risiko dan test case yang masih memerlukan validasi.
5. Menyediakan dataset regression testing yang terstruktur.

### 2.3 Scope

Analisis mencakup:

- Informasi dan pemilihan paket.
- AI Consultation.
- Formulir checkout.
- Validasi nama, email, dan WhatsApp.
- Validasi tujuan proyek.
- Regression test data berdasarkan dataset D08 dan boundary dataset D11.

Analisis ini berfokus pada dampak terhadap rancangan pengujian, bukan perubahan implementasi aplikasi.

## 3. Reference Documents

| Reference                                      | Description                               |
| ---------------------------------------------- | ----------------------------------------- |
| D05 Business Rules Reference Model             | Referensi aturan bisnis lokal             |
| D08 Business Rules and Test Data Specification | Spesifikasi aturan bisnis dan dataset     |
| D07 Test Case Specification                    | Referensi test case fungsional            |
| D11 Negative and Boundary Data-Driven Suite    | Referensi pengujian negative dan boundary |
| test-data/domain/order-test-data.csv           | Dataset order D08                         |
| test-data/domain/consultation-test-data.csv    | Dataset consultation D08                  |
| test-data/boundary_checkout.csv                | Dataset boundary checkout D11             |

## 4. Change Summary

Perubahan yang dianalisis berasal dari penambahan spesifikasi business rules dan test data D08 serta integrasinya dengan cakupan boundary testing D11.

| Change ID | Change Description                                   | Affected Area             |
| --------- | ---------------------------------------------------- | ------------------------- |
| CHG-001   | Penambahan aturan validasi data pelanggan            | Checkout                  |
| CHG-002   | Penambahan referensi validasi email                  | Checkout                  |
| CHG-003   | Penambahan referensi validasi WhatsApp               | Checkout                  |
| CHG-004   | Penambahan aturan informasi dan pemilihan paket      | Package                   |
| CHG-005   | Penambahan aturan akses dan input konsultasi         | AI Consultation           |
| CHG-006   | Penambahan dataset negative dan boundary             | Checkout and Consultation |
| CHG-007   | Penambahan traceability test data terhadap test case | Test Design               |

Tidak terdapat bukti bahwa perubahan tersebut merupakan modifikasi kode atau implementasi pada SUT.

## 5. Impact Analysis

### 5.1 Package Information and Selection

| Attribute       | Impact                   |
| --------------- | ------------------------ |
| Requirements    | FR-004, FR-005           |
| Business Rules  | BR-04, BR-05, BR-06      |
| Test Cases      | TC-004, TC-005           |
| Regression Data | REG-ORD-003, REG-ORD-004 |
| Priority        | HIGH                     |
| Readiness       | PENDING_BASELINE         |

Dampak:

- Informasi nama dan harga paket perlu diverifikasi.
- Pemilihan paket perlu memastikan indikator pilihan ditampilkan.
- Validitas ID dan status paket perlu diperiksa terhadap baseline yang disetujui.

Catatan: Harga paket pada D08 berasal dari snapshot historis dan harus diperbarui sebelum digunakan sebagai expected result aktual.

### 5.2 AI Consultation

| Attribute       | Impact                         |
| --------------- | ------------------------------ |
| Requirements    | FR-006, FR-007                 |
| Business Rules  | BR-CON-01 sampai BR-CON-05     |
| Test Cases      | TC-006, TC-007, TC-008         |
| Regression Data | REG-CON-001 sampai REG-CON-006 |
| Priority        | HIGH                           |
| Readiness       | MIXED                          |

Dampak:

- Akses halaman konsultasi perlu dipastikan.
- Input pesan valid perlu diuji.
- Penanganan pesan kosong dan whitespace memerlukan konfirmasi.
- Respons AI membutuhkan lingkungan pengujian yang diizinkan.

TC-008 berstatus blocked untuk pengujian aktual sampai tersedia izin dan lingkungan yang sesuai.

### 5.3 Checkout Form and Customer Data

| Attribute       | Impact                                      |
| --------------- | ------------------------------------------- |
| Requirements    | FR-008, FR-009, FR-010                      |
| Business Rules  | BR-01, BR-08                                |
| Test Cases      | TC-009, TC-010, TC-011, TC-012              |
| Regression Data | REG-ORD-002, REG-ORD-005 sampai REG-ORD-008 |
| Priority        | HIGH                                        |
| Readiness       | MIXED                                       |

Dampak:

- Akses formulir checkout perlu diverifikasi.
- Ketersediaan seluruh kolom wajib perlu diperiksa.
- Data pelanggan valid dan tidak lengkap perlu diuji.
- Supporting test case untuk email kosong dan WhatsApp kosong masih memerlukan koordinasi.

Pengujian pengiriman order aktual hanya dilakukan pada lingkungan yang telah mendapat izin.

### 5.4 Email Validation

| Attribute       | Impact             |
| --------------- | ------------------ |
| Requirements    | FR-011             |
| Business Rules  | BR-02              |
| Test Cases      | TC-013             |
| Regression Data | REG-ORD-009        |
| Priority        | HIGH               |
| Readiness       | PENDING_VALIDATION |

Dampak:

- Format email tidak valid harus ditolak oleh mekanisme validasi.
- Expected result perlu dikonfirmasi terhadap perilaku SUT.

### 5.5 WhatsApp Validation

| Attribute       | Impact                         |
| --------------- | ------------------------------ |
| Requirements    | FR-011                         |
| Business Rules  | BR-03                          |
| Test Cases      | TC-014                         |
| Regression Data | REG-ORD-010 sampai REG-ORD-014 |
| Priority        | HIGH                           |
| Readiness       | PENDING_VALIDATION             |

Dampak:

- Input karakter alfabet perlu diuji.
- Batas minimum dan maksimum perlu diuji.
- Nilai valid pada batas minimum dan maksimum perlu diuji.

Aturan WhatsApp pada reference model D05 belum dikonfirmasi identik dengan implementasi SUT.

### 5.6 Project Description Validation

| Attribute       | Impact                   |
| --------------- | ------------------------ |
| Requirements    | FR-009, FR-010           |
| Business Rules  | BR-07                    |
| Test Cases      | TC-011, TC-012           |
| Regression Data | REG-ORD-015, REG-ORD-016 |
| Priority        | MEDIUM                   |
| Readiness       | PENDING_VALIDATION       |

Dampak:

- Input deskripsi kosong perlu diperiksa.
- Input deskripsi dengan panjang berbeda dapat digunakan untuk pengujian tambahan.
- Supporting KTC untuk validasi deskripsi masih perlu dikonfirmasi.

## 6. Regression Test Priority

| Priority | Criteria                                           | Test Coverage                                          |
| -------- | -------------------------------------------------- | ------------------------------------------------------ |
| HIGH     | Fitur utama dan validasi data kritis               | Package, consultation, checkout, email, WhatsApp       |
| MEDIUM   | Aturan tambahan atau belum memiliki supporting KTC | Empty field extension, project description, whitespace |
| LOW      | Tidak ditemukan dampak langsung dari perubahan D08 | Login, payment simulation, unauthorized portal         |

Prioritas menunjukkan tingkat kepentingan regression testing, bukan status keberhasilan pengujian.

## 7. Regression Test Data Mapping

| Regression ID | Related Test | Requirement    | Priority |
| ------------- | ------------ | -------------- | -------- |
| REG-ORD-001   | TC-003       | FR-003         | MEDIUM   |
| REG-ORD-002   | TC-009       | FR-008         | HIGH     |
| REG-ORD-003   | TC-004       | FR-004         | HIGH     |
| REG-ORD-004   | TC-005       | FR-005         | HIGH     |
| REG-ORD-005   | TC-011       | FR-009, FR-010 | HIGH     |
| REG-ORD-006   | TC-012       | FR-010         | HIGH     |
| REG-ORD-007   | PROPOSED     | FR-010         | MEDIUM   |
| REG-ORD-008   | PROPOSED     | FR-010         | MEDIUM   |
| REG-ORD-009   | TC-013       | FR-011         | HIGH     |
| REG-ORD-010   | TC-014       | FR-011         | HIGH     |
| REG-ORD-011   | TC-014       | FR-011         | HIGH     |
| REG-ORD-012   | TC-014       | FR-011         | HIGH     |
| REG-ORD-013   | TCN-008      | FR-011         | HIGH     |
| REG-ORD-014   | TCN-009      | FR-011         | HIGH     |
| REG-ORD-015   | TCN-014      | FR-009, FR-010 | MEDIUM   |
| REG-ORD-016   | TCN-015      | FR-009, FR-010 | MEDIUM   |
| REG-CON-001   | TC-006       | FR-006         | HIGH     |
| REG-CON-002   | TC-006       | FR-006         | HIGH     |
| REG-CON-003   | TC-006       | FR-006         | HIGH     |
| REG-CON-004   | TC-007       | FR-006         | MEDIUM   |
| REG-CON-005   | TC-007       | FR-006         | MEDIUM   |
| REG-CON-006   | TC-008       | FR-007         | HIGH     |

## 8. Risk and Constraints

| Risk ID | Description                                       | Mitigation                                  |
| ------- | ------------------------------------------------- | ------------------------------------------- |
| RSK-001 | Reference model belum tentu identik dengan SUT    | Konfirmasi aturan bersama QA Lead           |
| RSK-002 | Harga paket menggunakan snapshot historis         | Perbarui baseline harga                     |
| RSK-003 | Validasi WhatsApp belum dikonfirmasi              | Lakukan review aturan SUT                   |
| RSK-004 | Penanganan pesan kosong belum diverifikasi        | Konfirmasi expected behavior                |
| RSK-005 | Respons AI memerlukan izin                        | Gunakan staging atau mock yang disetujui    |
| RSK-006 | Supporting KTC belum tersedia untuk beberapa data | Koordinasikan perluasan test case           |
| RSK-007 | Pengujian order dapat menimbulkan transaksi       | Gunakan lingkungan pengujian yang diizinkan |

## 9. Regression Execution Strategy

Urutan regression testing yang direkomendasikan:

1. Verifikasi akses halaman dan komponen utama.
2. Verifikasi informasi dan pemilihan paket.
3. Verifikasi ketersediaan formulir checkout.
4. Verifikasi input pelanggan valid.
5. Verifikasi input pelanggan tidak valid.
6. Verifikasi email dan WhatsApp.
7. Verifikasi boundary data.
8. Verifikasi konsultasi AI pada lingkungan yang diizinkan.

Seluruh dataset pada dokumen ini masih berstatus NOT_RUN. Pengujian aktual hanya boleh dilakukan setelah readiness, expected result, dan izin lingkungan dikonfirmasi.

## 10. Exit Criteria

Regression testing dapat dinyatakan selesai apabila:

- Seluruh test case yang disetujui telah dieksekusi.
- Actual result telah dicatat.
- Status PASS, FAIL, atau BLOCKED telah ditetapkan.
- Temuan defect telah didokumentasikan.
- Tidak terdapat test case kritis yang belum memiliki keputusan.
- Hasil pengujian telah direview oleh pihak yang berwenang.

## 11. Conclusion

Change Impact Analysis mengidentifikasi dampak penambahan spesifikasi business rules dan test data terhadap area package, AI consultation, checkout, email, WhatsApp, dan project description.

Dataset regression terdiri dari 16 data order dan 6 data consultation, dengan total 22 data regression.

Beberapa skenario masih membutuhkan validasi terhadap SUT, supporting test case, pembaruan baseline, atau izin lingkungan pengujian.

Dokumen ini menjadi dasar pemilihan regression test dan tidak menyatakan bahwa seluruh skenario telah dieksekusi atau bahwa terdapat defect SUT yang terkonfirmasi.

## 12. Revision History

| Version | Date       | Author             | Description                    |
| ------- | ---------- | ------------------ | ------------------------------ |
| 1.0     | 2026-12-07 | Fitrah Gisma Ripan | Initial Change Impact Analysis |
