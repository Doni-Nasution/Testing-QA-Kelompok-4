# D05 – Business Rules Testing

## 1. General Information

| Item | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | fy |
| Role | Domain Expert |
| Day | D05 |
| Meeting | P5 |
| Framework | Pytest |
| Language | Python |
| Status | Draft - Pending Review |

## 2. Objective

Mengidentifikasi aturan bisnis pada Wave Projects
Center.ID sebagai dasar penyusunan skenario pengujian
dan model referensi pengujian tanpa akses jaringan.

## 3. Testing Scope

- Customer name validation.
- Email validation.
- WhatsApp number validation.
- Package selection.
- Package price consistency.
- Package active status.
- Project description validation.
- Required field validation.

## 4. Business Rules Inventory

| ID | Business Rule | Expected Behavior |
|---|---|---|
| BR-01 | Customer Name | Nama pelanggan tidak kosong |
| BR-02 | Email Address | Email memiliki format yang valid |
| BR-03 | WhatsApp Number | Nomor memiliki format yang valid |
| BR-04 | Package Selection | Paket harus tersedia |
| BR-05 | Package Price | Harga sesuai paket yang dipilih |
| BR-06 | Package Status | Paket yang dipilih berstatus aktif |
| BR-07 | Project Description | Deskripsi proyek tidak kosong |
| BR-08 | Required Fields | Seluruh kolom wajib harus diisi |

Aturan bisnis tersebut merupakan kandidat berdasarkan
observasi antarmuka dan API pada kegiatan sebelumnya.
Validasi requirement oleh domain owner masih diperlukan.

## 5. Package Reference Data

| ID | Package | Price (IDR) |
|---|---|---:|
| 3 | Starter / Landing Page | 750000 |
| 2 | Professional Web | 2500000 |
| 4 | E-Commerce / Toko Online | 3500000 |
| 1 | Custom Enterprise App | 25000000 |

Data harga merupakan snapshot hasil observasi D04,
bukan jaminan bahwa harga produksi tidak berubah.

## 6. Proposed Test Cases

| Test ID | Rule ID | Scenario | Expected Result |
|---|---|---|---|
| UT-BR-01 | BR-01 | Nama pelanggan valid | Accepted |
| UT-BR-02 | BR-01 | Nama pelanggan kosong | Rejected |
| UT-BR-03 | BR-02 | Format email valid | Accepted |
| UT-BR-04 | BR-02 | Format email tidak valid | Rejected |
| UT-BR-05 | BR-03 | Format WhatsApp valid | Accepted |
| UT-BR-06 | BR-03 | Format WhatsApp tidak valid | Rejected |
| UT-BR-07 | BR-04 | Paket tersedia | Accepted |
| UT-BR-08 | BR-04 | Paket tidak tersedia | Rejected |
| UT-BR-09 | BR-05 | Harga sesuai paket | Accepted |
| UT-BR-10 | BR-05 | Harga tidak sesuai paket | Rejected |
| UT-BR-11 | BR-06 | Paket aktif | Accepted |
| UT-BR-12 | BR-06 | Paket tidak aktif | Rejected |
| UT-BR-13 | BR-07 | Deskripsi proyek terisi | Accepted |
| UT-BR-14 | BR-07 | Deskripsi proyek kosong | Rejected |
| UT-BR-15 | BR-08 | Semua kolom wajib terisi | Accepted |
| UT-BR-16 | BR-08 | Kolom wajib tidak lengkap | Rejected |

Status seluruh skenario: PASSED (16/16) pada model referensi lokal.

## 7. Testing Environment

| Component | Version |
|---|---|
| Operating System | Windows |
| Python | 3.13.7 |
| Pytest | 9.2.0 |
| Pytest-cov | 7.1.0 |
| IDE | Visual Studio Code |

## 8. Sanity Test Results

| Test Case | Actual Result |
|---|---|
| test_python_version_supported | PASSED |
| test_pytest_is_available | PASSED |
| test_requests_importable | PASSED |

- Total Tests: 3
- Passed: 3
- Failed: 0
- Pass Rate: 100%
- Execution Time: 0.19 seconds

Hasil tersebut menunjukkan kesiapan environment
pengujian dan bukan hasil pengujian fungsi bisnis SUT.

## 9. Testing Limitations

- Source code asli SUT tidak tersedia.
- Unit test terhadap fungsi internal SUT belum dapat dilakukan.
- Code coverage terhadap SUT tidak dapat diukur.
- Pengujian unit tidak boleh mengakses jaringan.
- Tidak melakukan transaksi pembayaran nyata.
- Model referensi memerlukan persetujuan QA Lead.
- Skenario Business Rules telah dieksekusi terhadap model referensi lokal, bukan implementasi asli SUT.

## 10. Evidence

- ../../evidence/fy/d05/01-sanity-test.jpg

## 11. Conclusion

Environment pengujian Python dan Pytest telah berhasil
dipersiapkan dengan hasil tiga sanity test berstatus PASSED.

Delapan kandidat aturan bisnis dan enam belas rancangan
test case telah disusun sebagai dasar pengujian lanjutan.

Pengujian model referensi tidak dapat dianggap sebagai
pengujian langsung terhadap implementasi internal SUT.

## 12. Review Status

- Author: Fiyado Yudha Witama (fy)
- Reviewer: QA Lead
- Status: Pending Review
## 13. Business Rules Reference Test Results

| Test ID | Test Scenario | Actual Result |
|---|---|---|
| UT-BR-01 | Valid customer name | PASSED |
| UT-BR-02 | Empty customer name | PASSED |
| UT-BR-03 | Valid email | PASSED |
| UT-BR-04 | Invalid email | PASSED |
| UT-BR-05 | Valid WhatsApp number | PASSED |
| UT-BR-06 | Invalid WhatsApp number | PASSED |
| UT-BR-07 | Available package | PASSED |
| UT-BR-08 | Unavailable package | PASSED |
| UT-BR-09 | Correct package price | PASSED |
| UT-BR-10 | Incorrect package price | PASSED |
| UT-BR-11 | Active package | PASSED |
| UT-BR-12 | Inactive package | PASSED |
| UT-BR-13 | Valid project description | PASSED |
| UT-BR-14 | Empty project description | PASSED |
| UT-BR-15 | Complete required fields | PASSED |
| UT-BR-16 | Incomplete required fields | PASSED |

## 14. Test Execution Summary

| Test Suite | Total | Passed | Failed |
|---|---:|---:|---:|
| Sanity Test | 3 | 3 | 0 |
| Business Rules Reference Test | 16 | 16 | 0 |
| Total | 19 | 19 | 0 |

- Business Rules Execution Time: 0.20 seconds
- Overall Execution Time: 0.33 seconds
- Pass Rate: 100%
- Network Access: Not Required
- SUT Code Coverage: N/A

## 15. Implementation Files

- unit-integration/unit/business_rules_reference.py
- unit-integration/unit/test_business_rules.py

## 16. Evidence Inventory

| No | Evidence File | Description |
|---|---|---|
| 01 | 01-sanity-test.jpg | Sanity test execution |
| 02 | 02-business-rules-test.jpg | Reference model test execution |
| 03 | 03-test-summary.jpg | Overall unit test summary |

Evidence Directory: evidence/fy/d05/

## 17. Final Evaluation

Seluruh 16 skenario Business Rules Reference Testing
berhasil dijalankan menggunakan Pytest.

Pengujian keseluruhan menghasilkan 19 passed dan
0 failed, dengan tingkat keberhasilan 100%.

Hasil tersebut menunjukkan bahwa model referensi lokal
memenuhi skenario pengujian yang telah dirancang.

Hasil ini tidak membuktikan bahwa implementasi asli
Wave Projects Center.ID telah memenuhi seluruh aturan
bisnis karena source code SUT tidak tersedia.

Model referensi dan asumsi aturan bisnis masih
memerlukan validasi serta persetujuan QA Lead.