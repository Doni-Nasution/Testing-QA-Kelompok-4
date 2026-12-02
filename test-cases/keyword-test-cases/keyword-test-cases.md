# Keyword Test Cases (KTC)

## 1. Identitas Dokumen

| Atribut          | Keterangan                |
| ---------------- | ------------------------- |
| Nama Dokumen     | Keyword Test Cases        |
| Hari / Pertemuan | D05 / P5                  |
| Penyusun         | Fitrah Gisma Ripan        |
| Peran            | Test Designer (D.3)       |
| Standar Acuan    | ISO/IEC/IEEE 29119-5:2024 |
| SUT              | Wave Projects Center      |
| Versi            | 0.1                       |
| Status           | Draft                     |

## 2. Tujuan

Dokumen ini mendefinisikan Keyword Test Cases (KTC) berdasarkan test case fungsional dan nonfungsional yang telah disusun pada D04.

KTC dirancang menggunakan pendekatan Keyword-Driven Testing (KDT), dengan memisahkan langkah pengujian dari implementasi teknis keyword. Setiap KTC mengacu pada kebutuhan, test condition, dan test case yang telah diidentifikasi sebelumnya.

Dokumen ini menjadi spesifikasi penggunaan keyword untuk mendukung implementasi dan eksekusi pengujian oleh Test Automation Expert (D.4).

## 3. Referensi

1. `docs/02-design/requirements-inventory.md`
2. `docs/02-design/traceability-matrix.csv`
3. `docs/02-design/test-conditions.md`
4. `docs/03-test-design/test-cases.md`
5. `keyword-library/domain/consultation.md`
6. `keyword-library/domain/order.md`
7. `automation/resources/interface/web.resource`
8. ISO/IEC/IEEE 29119-5:2024, Keyword-Driven Testing.

## 4. Konvensi Penulisan

| Elemen           | Keterangan                         |
| ---------------- | ---------------------------------- |
| KTC ID           | Identitas unik Keyword Test Case   |
| Referensi TC     | Test case D04 yang menjadi dasar   |
| Tujuan           | Sasaran pengujian                  |
| Requirement      | Requirement yang diuji             |
| Test Condition   | Kondisi pengujian terkait          |
| Keyword          | Nama keyword yang digunakan        |
| Parameter        | Data yang diberikan kepada keyword |
| Expected Result  | Hasil yang diharapkan              |
| Execution Status | Status pelaksanaan KTC             |

Ketentuan desain:

1. Menggunakan nama keyword yang telah didokumentasikan pada Domain Layer.
2. Tidak menuliskan locator teknis secara langsung dalam langkah KTC apabila sudah dikelola oleh keyword.
3. Memisahkan keyword Navigation dan Verification.
4. Tidak menjalankan operasi yang dapat memicu transaksi atau menghabiskan kuota AI pada lingkungan produksi.
5. Keyword yang belum tersedia dicatat sebagai kebutuhan pengembangan dan tidak dianggap sudah dapat dieksekusi.
6. Pengujian nonfungsional dapat menggunakan prosedur atau alat khusus di luar keyword antarmuka web.

## 5. Keyword Test Cases Fungsional

### 5.1 Navigasi dan Informasi Website

#### KTC-001 - Akses Homepage

| Elemen           | Deskripsi                                  |
| ---------------- | ------------------------------------------ |
| Referensi TC     | TC-001                                     |
| Tujuan           | Memastikan homepage dapat diakses          |
| Requirement      | FR-001                                     |
| Test Condition   | TCN-011                                    |
| Prioritas        | Medium                                     |
| Keyword          | `Open Page`                                |
| Parameter        | `url=${BASE_URL}`                          |
| Expected Result  | Homepage berhasil dimuat dan dapat diakses |
| Execution Status | Not Executed                               |

#### KTC-002 - Akses Portofolio

| Elemen           | Deskripsi                                                    |
| ---------------- | ------------------------------------------------------------ |
| Referensi TC     | TC-002                                                       |
| Tujuan           | Memastikan bagian portofolio dapat diakses                   |
| Requirement      | FR-002                                                       |
| Test Condition   | TCN-012                                                      |
| Prioritas        | Medium                                                       |
| Keyword          | Keyword navigasi portofolio belum tersedia                   |
| Expected Result  | Bagian portofolio dapat ditampilkan                          |
| Execution Status | Not Executed                                                 |
| Catatan          | Memerlukan keyword navigasi dan verifikasi bagian portofolio |

#### KTC-003 - Akses Informasi Layanan

| Elemen           | Deskripsi                                                                       |
| ---------------- | ------------------------------------------------------------------------------- |
| Referensi TC     | TC-003                                                                          |
| Tujuan           | Memastikan bagian layanan dapat diakses                                         |
| Requirement      | FR-003                                                                          |
| Test Condition   | TCN-013                                                                         |
| Prioritas        | Medium                                                                          |
| Keyword          | `Open Service Packages Section`; `Verify Service Packages Section Is Displayed` |
| Parameter        | Tidak ada                                                                       |
| Expected Result  | URL mengarah ke anchor `#features` dan bagian layanan tampil                    |
| Execution Status | Blocked                                                                         |
| Catatan          | Verifikasi elemen terlihat memerlukan interface keyword yang belum tersedia     |

#### KTC-004 - Informasi Paket dan Harga

| Elemen           | Deskripsi                                                       |
| ---------------- | --------------------------------------------------------------- |
| Referensi TC     | TC-004                                                          |
| Tujuan           | Memastikan informasi paket dan harga tersedia                   |
| Requirement      | FR-004                                                          |
| Test Condition   | TCN-014                                                         |
| Prioritas        | High                                                            |
| Keyword          | Keyword verifikasi konten paket dan harga belum tersedia        |
| Expected Result  | Informasi paket dan harga ditampilkan sesuai informasi pada SUT |
| Execution Status | Not Executed                                                    |
| Catatan          | Memerlukan keyword verifikasi teks atau konten                  |

#### KTC-005 - Pemilihan Paket

| Elemen           | Deskripsi                                                        |
| ---------------- | ---------------------------------------------------------------- |
| Referensi TC     | TC-005                                                           |
| Tujuan           | Memastikan pengguna dapat memilih paket layanan                  |
| Requirement      | FR-005                                                           |
| Test Condition   | TCN-015                                                          |
| Prioritas        | High                                                             |
| Keyword          | Keyword pemilihan paket belum tersedia                           |
| Expected Result  | Paket yang dipilih mengarah ke alur pemesanan yang sesuai        |
| Execution Status | Not Executed                                                     |
| Catatan          | Memerlukan keyword pemilihan paket dan verifikasi hasil navigasi |

### 5.2 Konsultasi AI

#### KTC-006 - Konsultasi AI dengan Pesan Valid

| Elemen           | Deskripsi                                                                                        |
| ---------------- | ------------------------------------------------------------------------------------------------ |
| Referensi TC     | TC-006                                                                                           |
| Tujuan           | Memastikan pesan konsultasi dapat dimasukkan                                                     |
| Requirement      | FR-006                                                                                           |
| Test Condition   | TCN-016                                                                                          |
| Prioritas        | High                                                                                             |
| Keyword          | `Open Consultation Chat`; `Enter Consultation Message`; `Verify Consultation Message Is Entered` |
| Parameter        | `entry=nav`; `message=Saya ingin membuat website portofolio`                                     |
| Expected Result  | Halaman konsultasi terbuka dan pesan tampil pada kolom input                                     |
| Execution Status | Not Executed                                                                                     |

#### KTC-007 - Konsultasi AI dengan Pesan Kosong

| Elemen           | Deskripsi                                                                                                                                 |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Referensi TC     | TC-007                                                                                                                                    |
| Tujuan           | Memastikan sistem menangani pengiriman pesan kosong                                                                                       |
| Requirement      | FR-006                                                                                                                                    |
| Test Condition   | TCN-016                                                                                                                                   |
| Prioritas        | Medium                                                                                                                                    |
| Keyword          | `Open Consultation Chat`; `Verify Consultation Page Is Displayed`                                                                         |
| Parameter        | `entry=nav`                                                                                                                               |
| Expected Result  | Sistem tidak mengirim pesan kosong                                                                                                        |
| Execution Status | Blocked                                                                                                                                   |
| Catatan          | Membutuhkan keyword untuk memverifikasi kondisi tombol kirim atau validasi input kosong. Tidak menjalankan pengiriman ke layanan produksi |

#### KTC-008 - Respons Konsultasi AI

| Elemen           | Deskripsi                                                                                                                                           |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Referensi TC     | TC-008                                                                                                                                              |
| Tujuan           | Memastikan respons AI ditampilkan setelah pesan dikirim                                                                                             |
| Requirement      | FR-007                                                                                                                                              |
| Test Condition   | TCN-017                                                                                                                                             |
| Prioritas        | High                                                                                                                                                |
| Keyword          | `Send Consultation Message`; `Verify Consultation Response Is Displayed`                                                                            |
| Parameter        | `message=Saya ingin membuat website portofolio`                                                                                                     |
| Expected Result  | Area respons AI menampilkan teks yang tidak kosong                                                                                                  |
| Execution Status | Blocked                                                                                                                                             |
| Catatan          | Memerlukan staging atau izin eksplisit karena pengiriman pesan menggunakan kuota AI. Keyword verifikasi respons juga menunggu interface keyword D08 |

### 5.3 Formulir Pemesanan

#### KTC-009 - Akses Formulir Checkout

| Elemen           | Deskripsi                                                                             |
| ---------------- | ------------------------------------------------------------------------------------- |
| Referensi TC     | TC-009                                                                                |
| Tujuan           | Memastikan halaman checkout dapat diakses                                             |
| Requirement      | FR-008                                                                                |
| Test Condition   | TCN-018                                                                               |
| Prioritas        | High                                                                                  |
| Keyword          | `Open Order Page`; `Verify Order Page Is Displayed`                                   |
| Expected Result  | URL mengarah ke `/checkout` dan formulir pemesanan tampil                             |
| Execution Status | Blocked                                                                               |
| Catatan          | Verifikasi tampilan formulir membutuhkan interface keyword verifikasi elemen terlihat |

#### KTC-010 - Ketersediaan Kolom Formulir Checkout

| Elemen           | Deskripsi                                              |
| ---------------- | ------------------------------------------------------ |
| Referensi TC     | TC-010                                                 |
| Tujuan           | Memastikan kolom formulir pemesanan tersedia           |
| Requirement      | FR-009                                                 |
| Test Condition   | TCN-019                                                |
| Prioritas        | High                                                   |
| Keyword          | `Open Order Page`                                      |
| Expected Result  | Kolom nama, email, dan WhatsApp tersedia               |
| Execution Status | Not Executed                                           |
| Catatan          | Memerlukan keyword verifikasi visibilitas setiap kolom |

#### KTC-011 - Checkout dengan Data Valid

| Elemen           | Deskripsi                                                                                                       |
| ---------------- | --------------------------------------------------------------------------------------------------------------- |
| Referensi TC     | TC-011                                                                                                          |
| Tujuan           | Memastikan data valid dapat dimasukkan ke formulir                                                              |
| Requirement      | FR-009, FR-010                                                                                                  |
| Test Condition   | TCN-019, TCN-020                                                                                                |
| Prioritas        | High                                                                                                            |
| Keyword          | `Open Order Page`; `Fill Order Form`; `Verify Order Field Has Value`                                            |
| Parameter        | `nama=Fitrah Testing`; `email=fitrah.test@example.com`; `whatsapp=081234567890`; `paket=Starter / Landing Page` |
| Expected Result  | Seluruh kolom formulir terisi sesuai data pengujian                                                             |
| Execution Status | Not Executed                                                                                                    |
| Catatan          | Tidak menjalankan Submit Order pada produksi                                                                    |

#### KTC-012 - Checkout dengan Data Kosong

| Elemen           | Deskripsi                                                                                                         |
| ---------------- | ----------------------------------------------------------------------------------------------------------------- |
| Referensi TC     | TC-012                                                                                                            |
| Tujuan           | Memastikan formulir menangani data kosong                                                                         |
| Requirement      | FR-010                                                                                                            |
| Test Condition   | TCN-020                                                                                                           |
| Prioritas        | High                                                                                                              |
| Keyword          | `Open Order Page`; keyword verifikasi validasi belum tersedia                                                     |
| Expected Result  | Formulir menolak pengiriman ketika field wajib kosong                                                             |
| Execution Status | Not Executed                                                                                                      |
| Catatan          | Validasi native HTML5 perlu diperiksa menggunakan interface keyword yang sesuai. Tidak melakukan submit transaksi |

#### KTC-013 - Validasi Format Email Tidak Valid

| Elemen           | Deskripsi                                                                   |
| ---------------- | --------------------------------------------------------------------------- |
| Referensi TC     | TC-013                                                                      |
| Tujuan           | Memastikan format email tidak valid ditolak                                 |
| Requirement      | FR-011                                                                      |
| Test Condition   | TCN-021                                                                     |
| Prioritas        | High                                                                        |
| Keyword          | `Open Order Page`; `Fill Order Form`                                        |
| Parameter        | `email=alamat-tidak-valid`                                                  |
| Expected Result  | Browser menolak format email yang tidak valid melalui validasi native HTML5 |
| Execution Status | Not Executed                                                                |
| Catatan          | Verifikasi validasi native memerlukan keyword tambahan                      |

#### KTC-014 - Validasi Format Nomor WhatsApp Tidak Valid

| Elemen           | Deskripsi                                                    |
| ---------------- | ------------------------------------------------------------ |
| Referensi TC     | TC-014                                                       |
| Tujuan           | Memastikan format nomor WhatsApp tidak valid ditolak         |
| Requirement      | FR-011                                                       |
| Test Condition   | TCN-021                                                      |
| Prioritas        | High                                                         |
| Keyword          | `Open Order Page`; `Fill Order Form`                         |
| Parameter        | `whatsapp=abc123`                                            |
| Expected Result  | Browser menolak format nomor yang tidak sesuai pola validasi |
| Execution Status | Not Executed                                                 |
| Catatan          | Verifikasi native HTML5 memerlukan keyword tambahan          |

### 5.4 Login, Pembayaran, dan Hak Akses

#### KTC-015 - Akses Halaman Login

| Elemen           | Deskripsi                                              |
| ---------------- | ------------------------------------------------------ |
| Referensi TC     | TC-015                                                 |
| Tujuan           | Memastikan halaman login dapat diakses                 |
| Requirement      | FR-012                                                 |
| Test Condition   | TCN-022                                                |
| Prioritas        | High                                                   |
| Keyword          | Keyword navigasi halaman login belum tersedia          |
| Expected Result  | Halaman login dapat diakses                            |
| Execution Status | Not Executed                                           |
| Catatan          | Memerlukan locator dan keyword navigasi hasil inspeksi |

#### KTC-016 - Login dengan Kredensial Valid

| Elemen           | Deskripsi                                               |
| ---------------- | ------------------------------------------------------- |
| Referensi TC     | TC-016                                                  |
| Tujuan           | Memastikan login berhasil dengan kredensial valid       |
| Requirement      | FR-013                                                  |
| Test Condition   | TCN-023                                                 |
| Prioritas        | High                                                    |
| Keyword          | Keyword login dan verifikasi autentikasi belum tersedia |
| Expected Result  | Pengguna berhasil masuk ke portal                       |
| Execution Status | Blocked                                                 |
| Catatan          | Memerlukan akun pengujian resmi dan keyword autentikasi |

#### KTC-017 - Login dengan Kredensial Tidak Valid

| Elemen           | Deskripsi                                                    |
| ---------------- | ------------------------------------------------------------ |
| Referensi TC     | TC-017                                                       |
| Tujuan           | Memastikan kredensial tidak valid ditolak                    |
| Requirement      | FR-014                                                       |
| Test Condition   | TCN-024                                                      |
| Prioritas        | High                                                         |
| Keyword          | Keyword login dan verifikasi pesan kesalahan belum tersedia  |
| Expected Result  | Sistem menolak autentikasi dan menampilkan respons kesalahan |
| Execution Status | Not Executed                                                 |
| Catatan          | Memerlukan keyword autentikasi dan verifikasi pesan          |

#### KTC-018 - Simulasi Pembayaran

| Elemen           | Deskripsi                                                                         |
| ---------------- | --------------------------------------------------------------------------------- |
| Referensi TC     | TC-018                                                                            |
| Tujuan           | Memastikan alur simulasi pembayaran berjalan pada lingkungan sandbox              |
| Requirement      | FR-015                                                                            |
| Test Condition   | TCN-025                                                                           |
| Prioritas        | High                                                                              |
| Keyword          | Keyword pembayaran belum tersedia                                                 |
| Expected Result  | Simulasi pembayaran menghasilkan status sesuai skenario                           |
| Execution Status | Blocked                                                                           |
| Catatan          | Menunggu integrasi dan izin sandbox pembayaran. Tidak menggunakan transaksi nyata |

#### KTC-019 - Pembatasan Hak Akses Portal

| Elemen           | Deskripsi                                                                  |
| ---------------- | -------------------------------------------------------------------------- |
| Referensi TC     | TC-019                                                                     |
| Tujuan           | Memastikan pengguna tanpa hak akses tidak dapat membuka portal terlindungi |
| Requirement      | FR-016                                                                     |
| Test Condition   | TCN-026                                                                    |
| Prioritas        | High                                                                       |
| Keyword          | Keyword verifikasi akses dan autentikasi belum tersedia                    |
| Expected Result  | Akses ditolak atau pengguna diarahkan ke halaman autentikasi               |
| Execution Status | Blocked                                                                    |
| Catatan          | Memerlukan akun dengan hak akses terbatas dan URL portal terlindungi       |

## 6. Keyword Test Cases Nonfungsional

Pengujian nonfungsional tidak seluruhnya direpresentasikan sebagai rangkaian keyword antarmuka. Pelaksanaan membutuhkan alat ukur, lingkungan, konfigurasi, dan prosedur khusus.

| KTC ID  | Referensi TC | Tujuan                   | Requirement | Test Condition | Pendekatan                         | Status       |
| ------- | ------------ | ------------------------ | ----------- | -------------- | ---------------------------------- | ------------ |
| KTC-020 | TC-020       | Evaluasi usability       | NFR-001     | TCN-027        | Observasi dan evaluasi pengguna    | Not Executed |
| KTC-021 | TC-021       | Pengujian performance    | NFR-002     | TCN-028        | Pengukuran waktu respons dan beban | Blocked      |
| KTC-022 | TC-022       | Pengujian security       | NFR-003     | TCN-029        | Pengujian keamanan dengan izin     | Blocked      |
| KTC-023 | TC-023       | Pengujian compatibility  | NFR-004     | TCN-030        | Pengujian lintas browser           | Not Executed |
| KTC-024 | TC-024       | Pengujian responsiveness | NFR-005     | TCN-031        | Pengujian beberapa ukuran viewport | Not Executed |
| KTC-025 | TC-025       | Pengujian reliability    | NFR-006     | TCN-032        | Pengamatan kestabilan operasi      | Blocked      |
| KTC-026 | TC-026       | Pengujian availability   | NFR-007     | TCN-033        | Pemantauan ketersediaan layanan    | Blocked      |
| KTC-027 | TC-027       | Pengujian data integrity | NFR-008     | TCN-034        | Pemeriksaan konsistensi data       | Blocked      |

## 7. Pemetaan KTC terhadap TC

Setiap KTC mempunyai hubungan satu-ke-satu dengan test case D04 untuk menjaga keterlacakan desain.

| KTC     | TC     | Kelompok      |
| ------- | ------ | ------------- |
| KTC-001 | TC-001 | Fungsional    |
| KTC-002 | TC-002 | Fungsional    |
| KTC-003 | TC-003 | Fungsional    |
| KTC-004 | TC-004 | Fungsional    |
| KTC-005 | TC-005 | Fungsional    |
| KTC-006 | TC-006 | Fungsional    |
| KTC-007 | TC-007 | Fungsional    |
| KTC-008 | TC-008 | Fungsional    |
| KTC-009 | TC-009 | Fungsional    |
| KTC-010 | TC-010 | Fungsional    |
| KTC-011 | TC-011 | Fungsional    |
| KTC-012 | TC-012 | Fungsional    |
| KTC-013 | TC-013 | Fungsional    |
| KTC-014 | TC-014 | Fungsional    |
| KTC-015 | TC-015 | Fungsional    |
| KTC-016 | TC-016 | Fungsional    |
| KTC-017 | TC-017 | Fungsional    |
| KTC-018 | TC-018 | Fungsional    |
| KTC-019 | TC-019 | Fungsional    |
| KTC-020 | TC-020 | Nonfungsional |
| KTC-021 | TC-021 | Nonfungsional |
| KTC-022 | TC-022 | Nonfungsional |
| KTC-023 | TC-023 | Nonfungsional |
| KTC-024 | TC-024 | Nonfungsional |
| KTC-025 | TC-025 | Nonfungsional |
| KTC-026 | TC-026 | Nonfungsional |
| KTC-027 | TC-027 | Nonfungsional |

## 8. Kebutuhan Pengembangan Keyword

| No. | Kebutuhan                                  | Alasan                                    | Penanggung Jawab |
| --- | ------------------------------------------ | ----------------------------------------- | ---------------- |
| 1   | Keyword navigasi dan verifikasi portofolio | Mendukung TC-002                          | D.4              |
| 2   | Keyword verifikasi elemen terlihat         | Mendukung verifikasi layanan dan formulir | D.4              |
| 3   | Keyword verifikasi konten paket dan harga  | Mendukung TC-004                          | D.4              |
| 4   | Keyword pemilihan paket                    | Mendukung TC-005                          | D.4              |
| 5   | Keyword verifikasi validasi input          | Mendukung TC-007 dan TC-012 sampai TC-014 | D.4              |
| 6   | Keyword login dan verifikasi autentikasi   | Mendukung TC-015 sampai TC-017            | D.4              |
| 7   | Keyword pembayaran sandbox                 | Mendukung TC-018                          | D.4              |
| 8   | Keyword verifikasi hak akses               | Mendukung TC-019                          | D.4              |
| 9   | Keyword pengukuran nonfungsional           | Mendukung TC-020 sampai TC-027            | D.4              |

## 9. Batasan dan Asumsi

1. Keyword Domain Layer pada dokumen ini mengacu pada dokumentasi draf v0.1.
2. Ketersediaan keyword pada dokumentasi tidak otomatis berarti keyword telah diimplementasikan dan dapat dieksekusi.
3. Pengujian yang menggunakan kuota AI atau dapat memicu transaksi tidak dijalankan pada produksi tanpa izin.
4. Pengujian login membutuhkan akun pengujian yang disetujui.
5. Pengujian pembayaran membutuhkan sandbox yang telah dikonfigurasi.
6. Pengujian nonfungsional membutuhkan kriteria penerimaan dan lingkungan pengujian yang disepakati.
7. Respons AI dievaluasi berdasarkan keberadaan dan struktur respons, bukan kebenaran semantik secara otomatis.
8. Status Blocked menunjukkan adanya prasyarat atau dependensi yang belum tersedia, bukan hasil pengujian gagal.

## 10. Kesimpulan

Dokumen ini mendefinisikan 27 Keyword Test Cases yang diturunkan dari 27 test case D04, terdiri atas 19 KTC fungsional dan 8 KTC nonfungsional.

Sebagian KTC telah dipetakan ke keyword Domain Layer yang terdokumentasi. Beberapa lainnya masih membutuhkan pengembangan keyword, validasi domain, atau prasyarat lingkungan sebelum dapat dieksekusi.

Dokumen ini menjadi dasar koordinasi antara Test Designer (D.3), Domain Expert (D.2), dan Test Automation Expert (D.4) dalam tahap pengembangan dan eksekusi pengujian berikutnya.
