# Test Case Specification

## 1. Identitas Dokumen

| Informasi         | Keterangan                                  |
| ----------------- | ------------------------------------------- |
| Nama Dokumen      | Test Case Specification                     |
| Sistem yang Diuji | Wave Projects Center.ID                     |
| URL SUT           | https://wave-projects-center-id.vercel.app/ |
| Standar Acuan     | ISO/IEC/IEEE 29119-5:2024                   |
| Hari              | Day 4                                       |
| Penyusun          | Fitrah Gisma Ripan                          |
| Peran             | Test Designer (D.3)                         |
| Versi             | 0.1                                         |
| Status            | Draft untuk review                          |

## 2. Tujuan

Dokumen ini mendefinisikan test case berdasarkan Functional Requirements (FR), Non-Functional Requirements (NFR), Acceptance Criteria (AC), dan Test Conditions (TCN) yang telah diidentifikasi sebelumnya.

Test case digunakan sebagai dasar pelaksanaan pengujian manual dan pengembangan keyword-driven testing.

## 3. Ruang Lingkup

Test case mencakup:

1. Homepage dan navigasi.
2. Portofolio dan informasi layanan.
3. Informasi dan pemilihan paket.
4. Konsultasi AI.
5. Checkout dan validasi formulir.
6. Autentikasi pengguna.
7. Pembayaran.
8. Pembatasan hak akses portal.
9. Pengujian nonfungsional.

Pengujian yang memerlukan akun khusus, akses internal, transaksi, atau lingkungan terbatas hanya dilakukan setelah memperoleh izin.

## 4. Konvensi Penulisan

| Elemen              | Konvensi                                     |
| ------------------- | -------------------------------------------- |
| Test Case ID        | TC-001, TC-002, dan seterusnya               |
| Requirement ID      | FR-001 sampai FR-016, NFR-001 sampai NFR-008 |
| Test Condition ID   | TCN-011 sampai TCN-034                       |
| Acceptance Criteria | AC-001 sampai AC-017                         |
| Prioritas           | High, Medium, Low                            |
| Status awal         | Not Executed                                 |

## 5. Spesifikasi Test Case

Test case disusun berdasarkan kebutuhan, kondisi pengujian, dan acceptance criteria. Hasil aktual serta status akhir hanya diisi setelah test case benar-benar dieksekusi.

### 5.1 Test Case Fungsional

| Test Case ID | Requirement ID | Test Condition ID | Acceptance Criteria | Tujuan                                                                 | Prioritas | Status       |
| ------------ | -------------- | ----------------- | ------------------- | ---------------------------------------------------------------------- | --------- | ------------ |
| TC-001       | FR-001         | TCN-011           | AC-001              | Memastikan homepage dapat diakses dan informasi utama ditampilkan.     | Medium    | Not Executed |
| TC-002       | FR-002         | TCN-012           | AC-002              | Memastikan halaman portofolio dapat dibuka.                            | Medium    | Not Executed |
| TC-003       | FR-003         | TCN-013           | AC-003              | Memastikan informasi layanan dapat ditampilkan.                        | Medium    | Not Executed |
| TC-004       | FR-004         | TCN-014           | AC-004              | Memastikan nama dan harga paket ditampilkan.                           | High      | Not Executed |
| TC-005       | FR-005         | TCN-015           | AC-005              | Memastikan pengguna dapat memilih paket.                               | High      | Not Executed |
| TC-006       | FR-006         | TCN-016           | AC-006              | Memastikan kolom konsultasi menerima pesan valid.                      | High      | Not Executed |
| TC-007       | FR-006         | TCN-016           | AC-007              | Memastikan sistem mencegah pengiriman pesan kosong.                    | High      | Not Executed |
| TC-008       | FR-007         | TCN-017           | AC-006              | Memastikan sistem memberikan respons setelah pesan konsultasi dikirim. | High      | Not Executed |
| TC-009       | FR-008         | TCN-018           | AC-008              | Memastikan formulir checkout dapat diakses.                            | High      | Not Executed |
| TC-010       | FR-009         | TCN-019           | AC-008              | Memastikan seluruh kolom data pemesanan tersedia.                      | High      | Not Executed |
| TC-011       | FR-009, FR-010  | TCN-019, TCN-020  | AC-009              | Memastikan formulir menerima data wajib yang lengkap.                  | High      | Not Executed |
| TC-012       | FR-010         | TCN-020           | AC-010              | Memastikan formulir menolak data wajib yang kosong.                    | High      | Not Executed |
| TC-013       | FR-011         | TCN-021           | AC-011              | Memastikan email dengan format tidak valid ditolak.                    | High      | Not Executed |
| TC-014       | FR-011         | TCN-021           | AC-012              | Memastikan nomor WhatsApp dengan format tidak valid ditolak.           | High      | Not Executed |
| TC-015       | FR-012         | TCN-022           | AC-013              | Memastikan halaman login menampilkan kolom email dan password.         | High      | Not Executed |
| TC-016       | FR-013         | TCN-023           | AC-014              | Memastikan login menggunakan kredensial valid berhasil.                | High      | Not Executed |
| TC-017       | FR-014         | TCN-024           | AC-015              | Memastikan login dengan kredensial tidak valid ditolak.                | High      | Not Executed |
| TC-018       | FR-015         | TCN-025           | AC-016              | Memastikan simulasi pembayaran menghasilkan status sesuai proses.      | High      | Blocked      |
| TC-019       | FR-016         | TCN-026           | AC-017              | Memastikan pengguna tanpa hak akses ditolak dari portal.               | High      | Blocked      |

### 5.1.1 Detail Test Case Fungsional

#### TC-001 - Akses Homepage

| Atribut             | Detail                                                |
| ------------------- | ----------------------------------------------------- |
| Requirement         | FR-001                                                |
| Test Condition      | TCN-011                                               |
| Acceptance Criteria | AC-001                                                |
| Prioritas           | Medium                                                |
| Preconditions       | Perangkat terhubung ke internet dan browser tersedia. |
| Test Data           | URL SUT: https://wave-projects-center-id.vercel.app/  |

**Test Steps:**

1. Buka browser.
2. Masukkan URL SUT.
3. Tekan Enter.
4. Tunggu sampai halaman selesai dimuat.
5. Amati halaman utama dan menu navigasi.

**Expected Result:**

- Website berhasil dibuka.
- Halaman utama ditampilkan.
- Menu navigasi tersedia.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-002 - Akses Portofolio

| Atribut             | Detail                    |
| ------------------- | ------------------------- |
| Requirement         | FR-002                    |
| Test Condition      | TCN-012                   |
| Acceptance Criteria | AC-002                    |
| Prioritas           | Medium                    |
| Preconditions       | Homepage berhasil dibuka. |
| Test Data           | Menu Portofolio.          |

**Test Steps:**

1. Buka homepage.
2. Cari menu Portofolio.
3. Klik menu Portofolio.
4. Amati halaman atau bagian yang ditampilkan.

**Expected Result:**

- Navigasi menuju portofolio berhasil.
- Informasi portofolio ditampilkan.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-003 - Akses Informasi Layanan

| Atribut             | Detail                    |
| ------------------- | ------------------------- |
| Requirement         | FR-003                    |
| Test Condition      | TCN-013                   |
| Acceptance Criteria | AC-003                    |
| Prioritas           | Medium                    |
| Preconditions       | Homepage berhasil dibuka. |
| Test Data           | Menu Layanan.             |

**Test Steps:**

1. Buka homepage.
2. Cari menu Layanan.
3. Klik menu Layanan.
4. Amati informasi yang ditampilkan.

**Expected Result:**

- Navigasi menuju bagian layanan berhasil.
- Informasi layanan tersedia dan dapat dilihat.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-004 - Informasi Paket dan Harga

| Atribut             | Detail                   |
| ------------------- | ------------------------ |
| Requirement         | FR-004                   |
| Test Condition      | TCN-014                  |
| Acceptance Criteria | AC-004                   |
| Prioritas           | High                     |
| Preconditions       | Website berhasil dibuka. |
| Test Data           | Bagian informasi paket.  |

**Test Steps:**

1. Buka homepage.
2. Navigasikan halaman menuju bagian paket.
3. Amati setiap pilihan paket.
4. Periksa nama dan harga yang ditampilkan.

**Expected Result:**

- Pilihan paket ditampilkan.
- Setiap paket memiliki nama yang dapat diidentifikasi.
- Harga paket ditampilkan sesuai informasi pada website.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-005 - Pemilihan Paket

| Atribut             | Detail                                  |
| ------------------- | --------------------------------------- |
| Requirement         | FR-005                                  |
| Test Condition      | TCN-015                                 |
| Acceptance Criteria | AC-005                                  |
| Prioritas           | High                                    |
| Preconditions       | Bagian pemilihan paket berhasil dibuka. |
| Test Data           | Salah satu paket yang tersedia.         |

**Test Steps:**

1. Buka bagian paket.
2. Pilih salah satu paket.
3. Amati perubahan tampilan setelah paket dipilih.
4. Periksa apakah terdapat indikator pilihan paket.

**Expected Result:**

- Pengguna dapat memilih paket.
- Sistem menampilkan indikator bahwa paket telah dipilih.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-006 - Konsultasi AI dengan Pesan Valid

| Atribut             | Detail                                                              |
| ------------------- | ------------------------------------------------------------------- |
| Requirement         | FR-006                                                              |
| Test Condition      | TCN-016                                                             |
| Acceptance Criteria | AC-006                                                              |
| Prioritas           | High                                                                |
| Preconditions       | Halaman konsultasi AI dapat diakses.                                |
| Test Data           | Pesan: Saya ingin membuat website toko online untuk bisnis pakaian. |

**Test Steps:**

1. Buka halaman konsultasi AI.
2. Masukkan pesan pada kolom input.
3. Periksa pesan sebelum dikirim.
4. Klik tombol Kirim.
5. Amati percakapan yang ditampilkan.

**Expected Result:**

- Pesan berhasil dimasukkan.
- Pesan pengguna ditampilkan pada area percakapan.
- Sistem memproses pesan dan memberikan respons atau indikator pemrosesan.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-007 - Konsultasi AI dengan Pesan Kosong

| Atribut             | Detail                               |
| ------------------- | ------------------------------------ |
| Requirement         | FR-006                               |
| Test Condition      | TCN-016                              |
| Acceptance Criteria | AC-007                               |
| Prioritas           | High                                 |
| Preconditions       | Halaman konsultasi AI dapat diakses. |
| Test Data           | Kolom pesan kosong.                  |

**Test Steps:**

1. Buka halaman konsultasi AI.
2. Biarkan kolom pesan kosong.
3. Klik tombol Kirim atau lakukan tindakan pengiriman yang tersedia.
4. Amati respons sistem.

**Expected Result:**

- Sistem mencegah pengiriman pesan kosong.
- Pesan kosong tidak ditambahkan sebagai pesan pengguna pada percakapan.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-008 - Respons Konsultasi AI

| Atribut             | Detail                                                            |
| ------------------- | ----------------------------------------------------------------- |
| Requirement         | FR-007                                                            |
| Test Condition      | TCN-017                                                           |
| Acceptance Criteria | AC-006                                                            |
| Prioritas           | High                                                              |
| Preconditions       | Halaman konsultasi AI dapat diakses dan layanan AI tersedia.      |
| Test Data           | Pesan: Saya membutuhkan aplikasi untuk mengelola inventaris toko. |

**Test Steps:**

1. Buka halaman konsultasi AI.
2. Masukkan pesan kebutuhan proyek.
3. Klik tombol Kirim.
4. Tunggu proses respons.
5. Amati respons yang diberikan sistem.

**Expected Result:**

- Pesan pengguna berhasil dikirim.
- Sistem memberikan respons setelah pesan diproses.
- Respons ditampilkan pada area percakapan.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-009 - Akses Formulir Checkout

| Atribut             | Detail                  |
| ------------------- | ----------------------- |
| Requirement         | FR-008                  |
| Test Condition      | TCN-018                 |
| Acceptance Criteria | AC-008                  |
| Prioritas           | High                    |
| Preconditions       | Homepage dapat diakses. |
| Test Data           | Tombol Mulai Proyek.    |

**Test Steps:**

1. Buka homepage.
2. Cari tombol Mulai Proyek.
3. Klik tombol tersebut.
4. Amati halaman yang ditampilkan.

**Expected Result:**

- Pengguna diarahkan menuju halaman checkout.
- Formulir pemesanan ditampilkan.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-010 - Ketersediaan Kolom Formulir Checkout

| Atribut             | Detail                                          |
| ------------------- | ----------------------------------------------- |
| Requirement         | FR-009                                          |
| Test Condition      | TCN-019                                         |
| Acceptance Criteria | AC-008                                          |
| Prioritas           | High                                            |
| Preconditions       | Halaman checkout berhasil dibuka.              |
| Test Data           | Nama, email, WhatsApp, paket, dan tujuan proyek. |

**Test Steps:**

1. Buka halaman checkout.
2. Amati seluruh kolom formulir.
3. Identifikasi kolom nama.
4. Identifikasi kolom email.
5. Identifikasi kolom WhatsApp.
6. Identifikasi pilihan paket.
7. Identifikasi kolom tujuan proyek.

**Expected Result:**

- Kolom nama tersedia.
- Kolom email tersedia.
- Kolom WhatsApp tersedia.
- Pilihan paket tersedia.
- Kolom tujuan proyek tersedia.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-011 - Checkout dengan Data Valid

| Atribut             | Detail |
| ------------------- | ------ |
| Requirement         | FR-009, FR-010 |
| Test Condition      | TCN-019, TCN-020 |
| Acceptance Criteria | AC-009 |
| Prioritas           | High |
| Preconditions       | Checkout dapat diakses dan lingkungan pengujian diizinkan. |
| Test Data           | Nama: QA Tester; Email: qa.tester@example.com; WhatsApp: 081234567890; Paket: salah satu paket tersedia; Tujuan proyek: Membuat website toko online. |

**Test Steps:**

1. Buka halaman checkout.
2. Isi kolom nama dengan data valid.
3. Isi kolom email dengan format valid.
4. Isi nomor WhatsApp dengan format yang diterima sistem.
5. Pilih salah satu paket.
6. Isi tujuan proyek.
7. Periksa kembali seluruh data.
8. Klik tombol pengiriman formulir.
9. Amati respons sistem.

**Expected Result:**

- Sistem menerima input yang lengkap.
- Validasi formulir tidak menampilkan kesalahan untuk data yang valid.
- Sistem melanjutkan proses sesuai alur pemesanan yang tersedia.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-012 - Checkout dengan Data Kosong

| Atribut             | Detail                                |
| ------------------- | ------------------------------------- |
| Requirement         | FR-010                                |
| Test Condition      | TCN-020                               |
| Acceptance Criteria | AC-010                                |
| Prioritas           | High                                  |
| Preconditions       | Halaman checkout berhasil dibuka.     |
| Test Data           | Seluruh kolom wajib dibiarkan kosong. |

**Test Steps:**

1. Buka halaman checkout.
2. Biarkan seluruh kolom wajib kosong.
3. Klik tombol pengiriman formulir.
4. Amati respons validasi.

**Expected Result:**

- Sistem menolak pengiriman formulir.
- Sistem menampilkan informasi validasi.
- Data kosong tidak diproses sebagai pemesanan valid.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-013 - Validasi Format Email Tidak Valid

| Atribut             | Detail                            |
| ------------------- | --------------------------------- |
| Requirement         | FR-011                            |
| Test Condition      | TCN-021                           |
| Acceptance Criteria | AC-011                            |
| Prioritas           | High                              |
| Preconditions       | Halaman checkout berhasil dibuka. |
| Test Data           | Email: qa-tester-invalid.         |

**Test Steps:**

1. Buka halaman checkout.
2. Isi kolom nama dengan data valid.
3. Masukkan email dengan format tidak valid.
4. Isi kolom wajib lainnya menggunakan data yang sesuai.
5. Coba kirim formulir.
6. Amati respons validasi email.

**Expected Result:**

- Sistem mendeteksi format email yang tidak valid.
- Sistem menolak input atau menampilkan pesan validasi.
- Formulir tidak diproses sebagai pemesanan valid.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-014 - Validasi Format Nomor WhatsApp Tidak Valid

| Atribut             | Detail                            |
| ------------------- | --------------------------------- |
| Requirement         | FR-011                            |
| Test Condition      | TCN-021                           |
| Acceptance Criteria | AC-012                            |
| Prioritas           | High                              |
| Preconditions       | Halaman checkout berhasil dibuka. |
| Test Data           | Nomor WhatsApp: abc123.           |

**Test Steps:**

1. Buka halaman checkout.
2. Isi kolom nama menggunakan data valid.
3. Isi email dengan format valid.
4. Masukkan `abc123` pada kolom WhatsApp.
5. Lengkapi kolom wajib lainnya.
6. Coba kirim formulir.
7. Amati respons validasi nomor WhatsApp.

**Expected Result:**

- Sistem mendeteksi nomor WhatsApp yang tidak sesuai format.
- Sistem menampilkan informasi kesalahan.
- Formulir tidak diproses sebagai pemesanan valid.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-015 - Akses Halaman Login

| Atribut             | Detail                                         |
| ------------------- | ---------------------------------------------- |
| Requirement         | FR-012                                         |
| Test Condition      | TCN-022                                        |
| Acceptance Criteria | AC-013                                         |
| Prioritas           | High                                           |
| Preconditions       | URL halaman login diketahui dan dapat diakses. |
| Test Data           | URL halaman login.                             |

**Test Steps:**

1. Buka browser.
2. Akses halaman login melalui navigasi atau URL yang tersedia.
3. Tunggu halaman selesai dimuat.
4. Amati komponen formulir login.

**Expected Result:**

- Halaman login berhasil ditampilkan.
- Kolom email tersedia.
- Kolom password tersedia.
- Tombol Masuk tersedia.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

### 5.1.2 Detail Test Case Fungsional (Lanjutan)

#### TC-016 - Login dengan Kredensial Valid

| Atribut             | Detail                                                |
| ------------------- | ----------------------------------------------------- |
| Requirement         | FR-013                                                |
| Test Condition      | TCN-023                                               |
| Acceptance Criteria | AC-014                                                |
| Prioritas           | High                                                  |
| Preconditions       | Tersedia akun pengujian valid dan izin penggunaannya. |
| Test Data           | Email dan password akun pengujian valid.              |

**Test Steps:**

1. Buka halaman login.
2. Masukkan email akun pengujian.
3. Masukkan password yang sesuai.
4. Klik tombol Masuk.
5. Amati respons autentikasi.
6. Periksa halaman tujuan setelah login.

**Expected Result:**

- Sistem menerima kredensial valid.
- Pengguna berhasil diautentikasi.
- Pengguna diarahkan ke portal sesuai hak akses.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-017 - Login dengan Kredensial Tidak Valid

| Atribut             | Detail                                         |
| ------------------- | ---------------------------------------------- |
| Requirement         | FR-014                                         |
| Test Condition      | TCN-024                                        |
| Acceptance Criteria | AC-015                                         |
| Prioritas           | High                                           |
| Preconditions       | Halaman login dapat diakses.                   |
| Test Data           | Email dan password pengujian yang tidak valid. |

**Test Steps:**

1. Buka halaman login.
2. Masukkan email yang tidak valid untuk akun pengujian.
3. Masukkan password yang salah.
4. Klik tombol Masuk.
5. Amati respons sistem.

**Expected Result:**

- Sistem menolak autentikasi.
- Sistem menampilkan informasi kesalahan sesuai rancangan.
- Pengguna tidak memperoleh akses ke portal.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-018 - Simulasi Pembayaran

| Atribut             | Detail                                                        |
| ------------------- | ------------------------------------------------------------- |
| Requirement         | FR-015                                                        |
| Test Condition      | TCN-025                                                       |
| Acceptance Criteria | AC-016                                                        |
| Prioritas           | High                                                          |
| Preconditions       | Alur pembayaran dikonfirmasi dan lingkungan sandbox tersedia. |
| Test Data           | Pemesanan pengujian dan metode pembayaran sandbox.            |

**Test Steps:**

1. Pastikan lingkungan sandbox telah disediakan.
2. Gunakan pemesanan pengujian yang valid.
3. Buka proses pembayaran.
4. Jalankan prosedur pembayaran simulasi.
5. Amati respons sistem.
6. Periksa status pembayaran.

**Expected Result:**

- Simulasi pembayaran berjalan sesuai prosedur.
- Sistem menampilkan status pembayaran sesuai hasil simulasi.
- Tidak terjadi transaksi menggunakan dana sungguhan.

**Actual Result:** Belum diisi.

**Status:** Blocked.

#### TC-019 - Pembatasan Hak Akses Portal

| Atribut             | Detail                                                                      |
| ------------------- | --------------------------------------------------------------------------- |
| Requirement         | FR-016                                                                      |
| Test Condition      | TCN-026                                                                     |
| Acceptance Criteria | AC-017                                                                      |
| Prioritas           | High                                                                        |
| Preconditions       | Tersedia akun pengujian tanpa hak akses dan halaman portal yang dilindungi. |
| Test Data           | Akun pengujian tanpa hak akses dan URL halaman portal.                      |

**Test Steps:**

1. Pastikan akun pengujian tidak memiliki hak akses.
2. Akses halaman portal menggunakan akun tersebut.
3. Coba membuka URL halaman yang dilindungi.
4. Amati respons sistem.

**Expected Result:**

- Sistem menolak akses pengguna yang tidak berwenang.
- Informasi yang dilindungi tidak ditampilkan.
- Sistem memberikan respons penolakan atau pengalihan sesuai rancangan.

**Actual Result:** Belum diisi.

**Status:** Blocked.

### 5.2 Test Case Non-Fungsional

| Test Case ID | Requirement ID | Test Condition ID | Jenis Pengujian | Tujuan                                                                                  | Prioritas | Status       |
| ------------ | -------------- | ----------------- | --------------- | --------------------------------------------------------------------------------------- | --------- | ------------ |
| TC-020       | NFR-001        | TCN-027           | Usability       | Mengevaluasi kemudahan navigasi dan penggunaan formulir.                                | High      | Not Executed |
| TC-021       | NFR-002        | TCN-028           | Performance     | Mengukur waktu respons fitur utama berdasarkan target yang disepakati.                  | High      | Blocked      |
| TC-022       | NFR-003        | TCN-029           | Security        | Memeriksa perlindungan data dan kredensial pengguna dalam ruang lingkup yang diizinkan. | High      | Blocked      |
| TC-023       | NFR-004        | TCN-030           | Compatibility   | Memeriksa tampilan dan fungsi pada browser yang disepakati.                             | Medium    | Not Executed |
| TC-024       | NFR-005        | TCN-031           | Responsiveness  | Memeriksa tampilan pada viewport desktop dan mobile.                                    | Medium    | Not Executed |
| TC-025       | NFR-006        | TCN-032           | Reliability     | Memeriksa penanganan kesalahan sistem dalam skenario yang disepakati.                   | High      | Blocked      |
| TC-026       | NFR-007        | TCN-033           | Availability    | Memeriksa ketersediaan sistem pada periode pengujian yang disepakati.                   | High      | Blocked      |
| TC-027       | NFR-008        | TCN-034           | Data Integrity  | Memeriksa konsistensi data pemesanan pada lingkungan yang diizinkan.                    | High      | Blocked      |

### 5.2.1 Detail Test Case Non-Fungsional

#### TC-020 - Evaluasi Usability

| Atribut | Detail |
|---|---|
| Requirement | NFR-001 |
| Test Condition | TCN-027 |
| Prioritas | High |
| Preconditions | Website dapat diakses melalui browser. |
| Test Data | Skenario navigasi halaman utama, layanan, dan pemesanan. |

**Test Steps:**

1. Buka halaman utama website.
2. Amati susunan menu navigasi.
3. Akses bagian layanan.
4. Akses bagian pemesanan.
5. Amati kejelasan informasi dan kemudahan menemukan fitur.
6. Catat kendala penggunaan yang ditemukan.

**Expected Result:**

- Menu navigasi dapat dikenali dan digunakan.
- Informasi utama mudah ditemukan.
- Alur penggunaan dapat dipahami.
- Tidak ditemukan hambatan penggunaan yang menghalangi tugas utama.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-021 - Pengujian Performance

| Atribut | Detail |
|---|---|
| Requirement | NFR-002 |
| Test Condition | TCN-028 |
| Prioritas | High |
| Preconditions | Lingkungan pengujian dan target waktu respons telah disepakati. |
| Test Data | URL halaman utama, layanan, AI Chat, dan pemesanan. |

**Test Steps:**

1. Pastikan lingkungan pengujian telah disiapkan.
2. Tentukan halaman dan tindakan yang akan diukur.
3. Jalankan pengukuran waktu respons.
4. Catat hasil setiap pengukuran.
5. Bandingkan hasil dengan target waktu respons yang telah disepakati.

**Expected Result:**

- Waktu respons tercatat untuk setiap skenario.
- Hasil pengukuran memenuhi target yang telah disepakati.
- Tidak terjadi kegagalan layanan selama pengujian.

**Actual Result:** Belum diisi.

**Status:** Blocked.

#### TC-022 - Pengujian Security

| Atribut | Detail |
|---|---|
| Requirement | NFR-003 |
| Test Condition | TCN-029 |
| Prioritas | High |
| Preconditions | Ruang lingkup, izin pengujian, dan lingkungan pengujian telah disetujui. |
| Test Data | Akun pengujian dan skenario pemeriksaan keamanan yang disetujui. |

**Test Steps:**

1. Pastikan pengujian telah memperoleh izin.
2. Periksa mekanisme autentikasi pada halaman login.
3. Periksa apakah informasi sensitif ditampilkan secara tidak semestinya.
4. Periksa pembatasan akses berdasarkan hak pengguna.
5. Dokumentasikan temuan tanpa melakukan tindakan di luar ruang lingkup izin.

**Expected Result:**

- Mekanisme autentikasi berjalan sesuai rancangan.
- Informasi sensitif tidak terekspos secara tidak semestinya.
- Akses terhadap halaman terlindungi dibatasi sesuai hak pengguna.
- Tidak ditemukan pelanggaran keamanan dalam skenario yang diuji.

**Actual Result:** Belum diisi.

**Status:** Blocked.

#### TC-023 - Pengujian Compatibility

| Atribut | Detail |
|---|---|
| Requirement | NFR-004 |
| Test Condition | TCN-030 |
| Prioritas | Medium |
| Preconditions | Daftar browser dan versinya telah disepakati. |
| Test Data | Browser yang termasuk dalam cakupan pengujian. |

**Test Steps:**

1. Buka website menggunakan browser pertama yang disepakati.
2. Periksa tampilan halaman utama.
3. Periksa navigasi dan fitur utama.
4. Ulangi langkah yang sama pada browser lain dalam cakupan.
5. Bandingkan tampilan dan perilaku website.

**Expected Result:**

- Website dapat diakses pada seluruh browser dalam cakupan.
- Tampilan utama konsisten dan dapat digunakan.
- Fitur utama berjalan sesuai hasil yang diharapkan.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-024 - Pengujian Responsiveness

| Atribut | Detail |
|---|---|
| Requirement | NFR-005 |
| Test Condition | TCN-031 |
| Prioritas | Medium |
| Preconditions | Browser menyediakan fitur pengaturan viewport. |
| Test Data | Viewport desktop dan mobile sesuai ukuran yang disepakati. |

**Test Steps:**

1. Buka website menggunakan viewport desktop.
2. Periksa tata letak, navigasi, dan konten.
3. Ubah viewport ke ukuran mobile.
4. Periksa kembali tata letak dan navigasi.
5. Amati apakah terdapat elemen yang terpotong atau saling bertumpuk.

**Expected Result:**

- Tata letak menyesuaikan ukuran viewport.
- Konten tetap terbaca.
- Navigasi dan fitur utama tetap dapat digunakan.
- Tidak terdapat elemen penting yang terpotong atau bertumpuk secara tidak semestinya.

**Actual Result:** Belum diisi.

**Status:** Not Executed.

#### TC-025 - Pengujian Reliability

| Atribut | Detail |
|---|---|
| Requirement | NFR-006 |
| Test Condition | TCN-032 |
| Prioritas | High |
| Preconditions | Skenario penanganan kesalahan telah disepakati dan lingkungan pengujian tersedia. |
| Test Data | Skenario input tidak valid atau kondisi kesalahan yang telah ditentukan. |

**Test Steps:**

1. Buka fitur yang menjadi cakupan pengujian.
2. Jalankan skenario kesalahan yang telah disepakati.
3. Amati respons sistem.
4. Periksa apakah sistem menampilkan informasi kesalahan yang sesuai.
5. Periksa apakah sistem tetap dapat digunakan setelah kondisi kesalahan.

**Expected Result:**

- Sistem menangani kondisi kesalahan secara terkendali.
- Informasi kesalahan ditampilkan secara sesuai.
- Sistem tidak mengalami kegagalan yang tidak semestinya.
- Fitur dapat digunakan kembali sesuai rancangan.

**Actual Result:** Belum diisi.

**Status:** Blocked.

#### TC-026 - Pengujian Availability

| Atribut | Detail |
|---|---|
| Requirement | NFR-007 |
| Test Condition | TCN-033 |
| Prioritas | High |
| Preconditions | Periode pengamatan dan target ketersediaan telah disepakati. |
| Test Data | URL website dan jadwal pengamatan. |

**Test Steps:**

1. Tentukan periode pengamatan yang telah disepakati.
2. Akses website pada interval pengamatan yang ditentukan.
3. Catat apakah website dapat diakses.
4. Catat waktu terjadinya gangguan apabila ditemukan.
5. Bandingkan hasil pengamatan dengan target ketersediaan.

**Expected Result:**

- Status ketersediaan tercatat selama periode pengamatan.
- Gangguan akses terdokumentasi.
- Hasil pengamatan memenuhi target ketersediaan yang telah disepakati.

**Actual Result:** Belum diisi.

**Status:** Blocked.

#### TC-027 - Pengujian Data Integrity

| Atribut | Detail |
|---|---|
| Requirement | NFR-008 |
| Test Condition | TCN-034 |
| Prioritas | High |
| Preconditions | Lingkungan pengujian, akses data, dan izin pemeriksaan telah tersedia. |
| Test Data | Data pemesanan pengujian yang disetujui. |

**Test Steps:**

1. Siapkan data pemesanan pengujian.
2. Masukkan data melalui formulir pemesanan.
3. Jalankan proses penyimpanan pada lingkungan pengujian yang diizinkan.
4. Periksa data yang tersimpan melalui mekanisme yang disediakan.
5. Bandingkan data masukan dengan data yang tersimpan.

**Expected Result:**

- Data yang tersimpan sesuai dengan data masukan.
- Tidak terjadi perubahan data yang tidak diharapkan.
- Informasi pemesanan tetap konsisten selama proses yang diuji.

**Actual Result:** Belum diisi.

**Status:** Blocked.

## 6. Catatan Status Pengujian

- Not Executed: Test case belum dijalankan.
- Blocked: Pelaksanaan belum dapat dilakukan karena prasyarat, izin, lingkungan, atau kriteria pengujian belum tersedia.
- Passed: Hasil aktual memenuhi expected result.
- Failed: Hasil aktual tidak memenuhi expected result.

## 7. Asumsi dan Keterbatasan

1. Test case diturunkan dari Requirements Inventory dan Test Conditions yang masih berstatus draft.
2. Prioritas mengikuti rancangan prioritas requirement.
3. Kriteria kuantitatif NFR belum ditetapkan.
4. Pembayaran membutuhkan konfirmasi sandbox atau simulasi.
5. Pengujian portal membutuhkan akun dan izin akses.
6. Pengujian security dan performance memerlukan persetujuan ruang lingkup serta lingkungan.
7. Test case AI menilai respons dan perilaku sistem sesuai kriteria yang disepakati, bukan menjamin kebenaran seluruh isi jawaban AI.

## 8. Review dan Persetujuan

Dokumen ini memerlukan review dari QA Lead dan konsultasi Domain Expert sebelum ditetapkan sebagai spesifikasi test case final.

## 9. Kesimpulan

Dokumen ini memuat 19 test case fungsional dan 8 test case nonfungsional, dengan total 27 test case rancangan awal.

Seluruh test case masih memerlukan review dan validasi. Status Blocked menunjukkan bahwa pengujian belum dapat dilakukan sampai prasyaratnya terpenuhi.