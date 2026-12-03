# Integration Test Design

**Versi:** 0.1

**Tanggal:** 03 Desember 2026

**Penanggung Jawab:** Fitrah Gisma Ripan (Test Designer D.3)

**Reviewer:** Doni Nasution (QA Lead)

**Hari:** D06

**Pertemuan:** P6

**Status:** Draft untuk Review

---

## 1. Pendahuluan

### 1.1 Tujuan

Dokumen ini mendefinisikan rancangan pengujian integrasi pada aplikasi Wave Projects Center. Pengujian difokuskan pada pemeriksaan interaksi antara endpoint API, server aplikasi, halaman web, dan aset statis yang disajikan kepada pengguna.

Dokumen ini menjadi acuan bagi Test Automation Expert dalam menyelaraskan skenario pengujian integrasi dengan implementasi automation menggunakan pytest.

### 1.2 Ruang Lingkup

Pengujian integrasi mencakup:

1. Pemeriksaan respons endpoint API publik.
2. Pemeriksaan akses halaman utama.
3. Pemeriksaan akses halaman AI Chat.
4. Pemeriksaan akses halaman checkout.
5. Pemeriksaan respons untuk URL yang tidak tersedia.
6. Pemeriksaan ketersediaan aset statis frontend.

Pengujian menggunakan pendekatan black-box melalui HTTP request ke SUT.

### 1.3 Objek Pengujian

| Atribut             | Keterangan                                 |
| ------------------- | ------------------------------------------ |
| Nama aplikasi       | Wave Projects Center                       |
| Base URL            | https://wave-projects-center-id.vercel.app |
| Jenis aplikasi      | Web application                            |
| Arsitektur frontend | Next.js                                    |
| Endpoint API        | REST API                                   |
| Database            | TiDB, berdasarkan dokumentasi proyek       |
| Metode pengujian    | Black-box integration testing              |
| Tools automation    | pytest dan Requests                        |

---

## 2. Strategi Pengujian

### 2.1 Pendekatan

Pengujian dilakukan melalui HTTP GET request terhadap endpoint API dan halaman web.

Pemeriksaan dilakukan berdasarkan:

- HTTP status code.
- Content-Type response.
- Ketersediaan halaman HTML.
- Ketersediaan aset statis.
- Respons terhadap URL yang tidak dikenal.

### 2.2 Batasan Eksekusi

1. Pengujian menggunakan endpoint publik dan bersifat read-only.
2. Request diberi jeda minimal satu detik sesuai konfigurasi automation.
3. Pengujian tidak melakukan perubahan data.
4. Pengujian tidak melakukan POST ke endpoint `/chat`.
5. Pengujian tidak melakukan transaksi atau submission pada `/checkout`.
6. Pengujian tidak mengakses database secara langsung.
7. Pengujian performance resmi dilakukan pada aktivitas pengujian tersendiri.

### 2.3 Lingkungan Pengujian

| Komponen       | Konfigurasi                                      |
| -------------- | ------------------------------------------------ |
| SUT            | Wave Projects Center                             |
| Environment    | Production/public deployment                     |
| Protocol       | HTTPS                                            |
| HTTP client    | Python Requests                                  |
| Test runner    | pytest                                           |
| Test data      | `unit-integration/integration/api_endpoints.csv` |
| Execution mode | Read-only                                        |
| Timeout        | 15 detik                                         |

---

## 3. Daftar Skenario Pengujian Integrasi

### 3.1 Ringkasan Skenario

| ID     | Nama Skenario                      | Jenis     | Prioritas |
| ------ | ---------------------------------- | --------- | --------- |
| IT-001 | Pemeriksaan API Portfolio          | API       | High      |
| IT-002 | Pemeriksaan API Settings           | API       | Medium    |
| IT-003 | Pemeriksaan API Packages           | API       | High      |
| IT-004 | Pemeriksaan Route Homepage         | Web Route | High      |
| IT-005 | Pemeriksaan Route AI Chat          | Web Route | High      |
| IT-006 | Pemeriksaan Route Checkout         | Web Route | High      |
| IT-007 | Pemeriksaan Invalid Route          | Web Route | Medium    |
| IT-008 | Pemeriksaan Static Assets Homepage | Web Asset | Medium    |

### 3.2 Detail Skenario

#### IT-001 - Pemeriksaan API Portfolio

**Tujuan:** Memastikan endpoint portfolio dapat memberikan respons JSON dengan status HTTP 200.

**Endpoint:** `GET /api/v1/portfolios`

**Preconditions:**

- SUT dapat diakses.
- Endpoint API tersedia.
- Koneksi internet aktif.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke `/api/v1/portfolios`.
2. Periksa status code response.
3. Periksa Content-Type response.

**Expected Result:**

- HTTP status code adalah 200.
- Content-Type menunjukkan `application/json`.

**Traceability:** FR-002 (hubungan perlu validasi lebih lanjut).

#### IT-002 - Pemeriksaan API Settings

**Tujuan:** Memastikan endpoint konfigurasi publik memberikan respons JSON.

**Endpoint:** `GET /api/v1/settings`

**Preconditions:**

- SUT dapat diakses.
- Endpoint API tersedia.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke `/api/v1/settings`.
2. Periksa status code response.
3. Periksa Content-Type response.

**Expected Result:**

- HTTP status code adalah 200.
- Content-Type menunjukkan `application/json`.

**Traceability:** Belum ditetapkan. Hubungan endpoint settings dengan requirement fungsional perlu dikonfirmasi oleh Domain Expert dan QA Lead.

#### IT-003 - Pemeriksaan API Packages

**Tujuan:** Memastikan endpoint katalog paket layanan memberikan respons JSON.

**Endpoint:** `GET /api/v1/packages`

**Preconditions:**

- SUT dapat diakses.
- Endpoint API tersedia.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke `/api/v1/packages`.
2. Periksa status code response.
3. Periksa Content-Type response.

**Expected Result:**

- HTTP status code adalah 200.
- Content-Type menunjukkan `application/json`.

**Traceability:** FR-004.

#### IT-004 - Pemeriksaan Route Homepage

**Tujuan:** Memastikan server dapat menyajikan halaman utama aplikasi.

**Endpoint:** `GET /`

**Preconditions:**

- SUT dapat diakses.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke root path `/`.
2. Periksa status code response.
3. Periksa Content-Type response.
4. Periksa waktu respons sebagai pemeriksaan dasar.

**Expected Result:**

- HTTP status code adalah 200.
- Content-Type mengandung `text/html`.
- Waktu respons kurang dari 10 detik sebagai sanity check, bukan kriteria performance resmi.

**Traceability:** FR-001.

#### IT-005 - Pemeriksaan Route AI Chat

**Tujuan:** Memastikan halaman AI Chat dapat diakses melalui server aplikasi.

**Endpoint:** `GET /chat`

**Preconditions:**

- SUT dapat diakses.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke `/chat`.
2. Periksa status code response.
3. Periksa Content-Type response.
4. Periksa waktu respons sebagai pemeriksaan dasar.

**Expected Result:**

- HTTP status code adalah 200.
- Content-Type mengandung `text/html`.
- Waktu respons kurang dari 10 detik sebagai sanity check.

**Traceability:** FR-006. Pengujian ini tidak memverifikasi respons AI.

#### IT-006 - Pemeriksaan Route Checkout

**Tujuan:** Memastikan halaman checkout dapat diakses melalui server aplikasi.

**Endpoint:** `GET /checkout`

**Preconditions:**

- SUT dapat diakses.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke `/checkout`.
2. Periksa status code response.
3. Periksa Content-Type response.
4. Periksa waktu respons sebagai pemeriksaan dasar.

**Expected Result:**

- HTTP status code adalah 200.
- Content-Type mengandung `text/html`.
- Waktu respons kurang dari 10 detik sebagai sanity check.

**Traceability:** FR-008.

#### IT-007 - Pemeriksaan Invalid Route

**Tujuan:** Memastikan server memberikan respons yang sesuai ketika pengguna mengakses URL yang tidak tersedia.

**Endpoint:** `GET /halaman-tidak-ada-qa-kelompok4`

**Preconditions:**

- SUT dapat diakses.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke URL yang tidak dikenal.
2. Periksa status code response.

**Expected Result:**

- HTTP status code adalah 404.

**Traceability:** Belum memiliki requirement fungsional khusus. Skenario ini merupakan pemeriksaan perilaku penanganan route yang tidak tersedia.

#### IT-008 - Pemeriksaan Static Assets Homepage

**Tujuan:** Memastikan aset statis frontend yang direferensikan halaman utama dapat diakses.

**Endpoint Awal:** `GET /`

**Objek Pemeriksaan:** Aset JavaScript dan CSS pada path `/_next/static/`.

**Preconditions:**

- Homepage dapat diakses.
- HTML homepage memuat referensi aset statis.

**Langkah Pengujian:**

1. Kirim HTTP GET request ke homepage.
2. Ambil referensi file JavaScript dan CSS dari HTML.
3. Pilih maksimal dua referensi aset.
4. Kirim HTTP GET request ke masing-masing aset.
5. Periksa status code setiap response.

**Expected Result:**

- HTML homepage memiliki referensi aset statis.
- Aset yang diperiksa memberikan HTTP status code 200.

**Traceability:** Mendukung FR-001 sebagai pemeriksaan pendukung penyajian halaman.

---

## 4. Kebutuhan Test Data

| ID        | Data                              | Keterangan                       |
| --------- | --------------------------------- | -------------------------------- |
| TD-IT-001 | `/api/v1/portfolios`              | Endpoint portfolio               |
| TD-IT-002 | `/api/v1/settings`                | Endpoint konfigurasi publik      |
| TD-IT-003 | `/api/v1/packages`                | Endpoint katalog paket           |
| TD-IT-004 | `/`                               | Homepage                         |
| TD-IT-005 | `/chat`                           | Halaman AI Chat                  |
| TD-IT-006 | `/checkout`                       | Halaman checkout                 |
| TD-IT-007 | `/halaman-tidak-ada-qa-kelompok4` | URL tidak dikenal                |
| TD-IT-008 | Referensi aset `/_next/static/`   | Aset frontend dari HTML homepage |

Seluruh test data menggunakan data publik dan tidak memerlukan perubahan data pada sistem.

---

## 5. Traceability Matrix

Matriks berikut menunjukkan keterkaitan antara skenario pengujian integrasi, requirement, dan test case fungsional yang telah disusun pada dokumen Test Case Specification.

| Integration Test ID | Objek Pengujian | Requirement ID     | Test Case Referensi              |
| ------------------- | --------------- | ------------------ | -------------------------------- |
| IT-001              | API Portfolio   | FR-002             | TC-002 (terkait, perlu validasi) |
| IT-002              | API Settings    | TBD                | N/A                              |
| IT-003              | API Packages    | FR-004             | TC-004                           |
| IT-004              | Homepage        | FR-001             | TC-001                           |
| IT-005              | AI Chat Route   | FR-006 (terkait)   | N/A (route availability only)    |
| IT-006              | Checkout Route  | FR-008             | TC-009                           |
| IT-007              | Invalid Route   | N/A                | N/A                              |
| IT-008              | Static Assets   | FR-001 (pendukung) | N/A (asset availability only)    |

### 5.1 Catatan Traceability

1. IT-001 memiliki keterkaitan dengan FR-002 karena endpoint menyediakan data portfolio. Kesesuaian data API dengan informasi portfolio pada antarmuka perlu divalidasi lebih lanjut.
2. IT-002 belum dipetakan ke requirement karena fungsi endpoint settings belum memiliki requirement spesifik dalam inventaris kebutuhan.
3. IT-003 memiliki keterkaitan dengan FR-004 karena endpoint menyediakan data katalog paket layanan.
4. IT-004 berkaitan langsung dengan FR-001 dan TC-001 karena memeriksa ketersediaan halaman utama.
5. IT-005 berkaitan dengan FR-006 karena memeriksa ketersediaan halaman AI Chat. Pengujian ini tidak mencakup pengiriman pesan maupun verifikasi respons AI.
6. IT-006 berkaitan dengan FR-008 dan TC-009 karena memeriksa ketersediaan halaman checkout, bukan proses pengiriman pesanan.
7. IT-007 merupakan pengujian teknis terhadap penanganan URL yang tidak tersedia dan belum memiliki requirement fungsional khusus.
8. IT-008 merupakan pemeriksaan pendukung untuk memastikan aset frontend homepage dapat diakses. Pengujian ini tidak menggantikan pengujian fungsional homepage.

**Catatan:** Pemetaan requirement yang masih bersifat sementara harus dikonfirmasi bersama Domain Expert dan QA Lead sebelum ditetapkan sebagai traceability final.

## 6. Kriteria Kelulusan

Skenario dinyatakan PASS apabila seluruh expected result pada skenario terkait terpenuhi.

Skenario dinyatakan FAIL apabila hasil aktual tidak memenuhi expected result.

Skenario dinyatakan BLOCKED apabila pengujian tidak dapat dilakukan akibat keterbatasan akses, lingkungan, atau dependensi eksternal.

Kriteria kelulusan keseluruhan:

- Seluruh skenario yang diaktifkan dapat dieksekusi.
- Tidak terdapat kegagalan yang belum dianalisis.
- Hasil aktual dan bukti pengujian dicatat.
- Ketidaksesuaian requirement dan automation disampaikan kepada QA Lead.

---

## 7. Batasan dan Risiko Pengujian

1. Pengujian endpoint API hanya memeriksa status HTTP dan Content-Type.
2. Pemeriksaan struktur JSON belum diterapkan karena kolom `required_json_keys` pada data endpoint masih kosong.
3. Tidak ada akses langsung ke database TiDB.
4. Keberhasilan HTTP response tidak membuktikan integritas data database.
5. Pemeriksaan aset hanya mencakup maksimal dua aset yang ditemukan pada homepage.
6. Pengujian waktu respons kurang dari 10 detik hanya merupakan sanity check.
7. Pengujian tidak melakukan transaksi, pengiriman pesan AI, atau perubahan data.
8. Pengujian menggunakan production/public deployment sehingga hasil dapat dipengaruhi kondisi jaringan dan layanan eksternal.

---

## 8. Sinkronisasi dengan Automation

Implementasi automation terdapat pada:

- `unit-integration/integration/test_api_contract.py`
- `unit-integration/integration/test_routes.py`
- `unit-integration/integration/api_endpoints.csv`
- `unit-integration/integration/conftest.py`

ID integrasi pada automation perlu diselaraskan dengan skenario dalam dokumen ini.

Pemetaan yang disepakati harus dikomunikasikan kepada Test Automation Expert sebelum perubahan dilakukan pada file automation.

---

## 9. Kesimpulan

Rancangan pengujian integrasi ini mencakup delapan skenario yang terdiri dari tiga pemeriksaan endpoint API, tiga pemeriksaan route halaman, satu pemeriksaan invalid route, dan satu pemeriksaan aset statis.

Rancangan ini menjadi dasar sinkronisasi antara dokumentasi desain pengujian D.3 dan implementasi automation D.4.

Validasi requirement, struktur response API, serta keterbatasan akses database tetap menjadi perhatian dalam proses review.

---

## 10. Riwayat Perubahan

| Versi | Tanggal    | Perubahan                            | Penulis            |
| ----- | ---------- | ------------------------------------ | ------------------ |
| 0.1   | 03-12-2026 | Draf awal desain pengujian integrasi | Fitrah Gisma Ripan |
