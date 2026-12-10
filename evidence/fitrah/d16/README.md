# D16 - Manual Security Testing Evidence

## 1. Informasi
- Tester: Fitrah
- Project: Testing QA Kelompok 4
- Project ID: P14
- SUT: Wave Projects Center.ID
- Pengujian: Manual Input Validation Security Testing
- Referensi rancangan: security-tests/manual/input-validation.md

## 2. Status Lingkungan
- Target pengujian: Local Wave sandbox
- Local sandbox: Belum tersedia pada workstation penguji
- Production security testing: Tidak dilakukan
- Alasan: Pengujian aktif pada produksi membutuhkan izin tertulis.

## 3. Status Test Case

| Test ID | Pengujian | Status | Evidence |
|---|---|---|---|
| FG-SEC-01 | Cross-Site Scripting (XSS) | NOT RUN | Belum tersedia |
| FG-SEC-02 | SQL Injection | NOT RUN | Belum tersedia |
| FG-SEC-03 | HTTP Security Headers | NOT RUN | Belum tersedia |
| FG-SEC-04 | Cookie Security | NOT RUN | Belum tersedia |
| FG-SEC-05 | JWT Validation | NOT RUN | Belum tersedia |

## 4. Referensi Observasi
Inventarisasi fitur dan endpoint mengacu pada:
- evidence/ghatfani/d03/sut-observation.md
- docs/01-planning/sut-evaluation.md

Observasi D03 merupakan observasi pasif dan tidak dianggap sebagai hasil pengujian keamanan.

## 5. Catatan
Seluruh test case telah dirancang, tetapi belum dieksekusi karena sandbox Wave belum tersedia secara lokal.

Tidak ada klaim kerentanan ditemukan maupun klaim bahwa sistem aman sebelum pengujian dilaksanakan.

Evidence teknis akan ditambahkan setelah lingkungan pengujian tersedia dan pengujian dilakukan secara sah.
