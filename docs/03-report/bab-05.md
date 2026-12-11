# BAB 05

# DESAIN PENGUJIAN

## 5.1 Tujuan Desain Pengujian

Desain pengujian disusun untuk menentukan pendekatan, kondisi, skenario, dan kasus uji yang digunakan dalam mengevaluasi kualitas website Wave Projects Center.

Desain ini mencakup pengujian unit dan pengujian sistem. Penyusunannya mengacu pada requirement inventory, test conditions, test cases, serta strategi pengujian yang telah disiapkan oleh tim.

Pengujian dirancang agar setiap kebutuhan yang diuji memiliki hasil yang diharapkan, kriteria evaluasi, dan hubungan keterlacakan terhadap requirement terkait.

## 5.2 Ruang Lingkup

Ruang lingkup desain pengujian meliputi:

1. Strategi unit testing.
2. Desain system testing.
3. Identifikasi test conditions.
4. Penyusunan system test scenarios.
5. Penyusunan test cases.
6. Pemetaan requirement terhadap artefak pengujian.
7. Penetapan prioritas dan kriteria kelulusan.
8. Identifikasi risiko serta keterbatasan pengujian.

Pengujian mencakup fungsi utama website, seperti navigasi, informasi layanan, portofolio, paket layanan, AI Chat, checkout, autentikasi, pembayaran, dan pembatasan akses. Pengujian nonfungsional juga direncanakan untuk mengevaluasi usability, performance, security, compatibility, responsiveness, reliability, availability, dan data integrity.

## 5.3 Strategi Unit Testing

### 5.3.1 Pendekatan Pengujian Unit

Unit testing dirancang untuk memeriksa perilaku komponen atau fungsi secara terisolasi tanpa mengakses jaringan maupun aplikasi SUT secara langsung.

Framework yang digunakan adalah Pytest dengan Python minimal versi 3.10.

Struktur pengujian unit menggunakan direktori `unit-integration/unit/`, sedangkan integration testing ditempatkan pada `unit-integration/integration/`.

Konfigurasi pengujian menggunakan:

- `unit-integration/pytest.ini`
- `unit-integration/.coveragerc`

### 5.3.2 Kondisi Ketersediaan Source Code

SUT merupakan aplikasi web berbasis Next.js yang source code-nya tidak tersedia di repositori pengujian.

Kondisi tersebut menyebabkan pengujian unit terhadap fungsi internal aplikasi belum dapat dilakukan. Oleh karena itu, aktivitas awal difokuskan pada pemeriksaan kesiapan lingkungan pengujian.

Terdapat tiga sanity test yang dirancang:

| ID         | Pengujian                | Tujuan                                    |
| ---------- | ------------------------ | ----------------------------------------- |
| UT-SAN-001 | Python version supported | Memastikan versi Python minimal 3.10      |
| UT-SAN-002 | Pytest is available      | Memastikan Pytest tersedia                |
| UT-SAN-003 | Requests importable      | Memastikan library Requests dapat diimpor |

Ketiga pengujian tersebut merupakan pemeriksaan kesiapan lingkungan, bukan pengujian unit terhadap fitur SUT.

### 5.3.3 Kriteria Unit Testing

Unit test fitur yang dikembangkan selanjutnya harus memenuhi ketentuan berikut:

1. Satu test memeriksa satu perilaku utama.
2. Input dan expected result ditentukan secara jelas.
3. Komponen diuji secara terisolasi.
4. Dependency eksternal dapat menggunakan mock atau stub.
5. Pengujian tidak mengakses SUT live.
6. Pengujian dapat dijalankan secara independen.
7. Nama fungsi menggunakan pola `test_<nama_perilaku>`.

### 5.3.4 Code Coverage

Code coverage direncanakan untuk mengukur bagian kode yang dieksekusi selama pengujian.

Konfigurasi coverage mencakup branch coverage dan laporan dalam format terminal, HTML, serta XML.

Pengukuran coverage terhadap source code aplikasi belum dapat dilakukan karena source code SUT tidak tersedia. Baseline, target coverage, dan nilai `fail_under` juga belum ditetapkan.

Penentuan target coverage menunggu ketersediaan kode yang dapat diuji dan kesepakatan tim.

### 5.3.5 Pemisahan Unit dan Integration Testing

| Aspek          | Unit Testing                        | Integration Testing             |
| -------------- | ----------------------------------- | ------------------------------- |
| Tujuan         | Menguji unit secara terisolasi      | Menguji interaksi antarkomponen |
| Akses jaringan | Tidak diperbolehkan                 | Diperbolehkan sesuai kebutuhan  |
| Direktori      | `unit/`                             | `integration/`                  |
| Marker         | Tidak memerlukan marker integration | `integration`                   |
| Akses SUT live | Tidak                               | Sesuai izin dan batasan         |

Pemisahan tersebut bertujuan menjaga agar pengujian unit tetap terisolasi dan tidak bergantung pada ketersediaan layanan eksternal.

## 5.4 Desain System Testing

### 5.4.1 Pendekatan Pengujian

System testing menggunakan pendekatan black-box testing untuk mengevaluasi perilaku website berdasarkan input dan output yang dapat diamati dari sisi pengguna.

Pengujian dirancang berdasarkan functional requirement dan non-functional requirement yang terdapat pada requirement inventory.

Sistem yang menjadi objek pengujian adalah Wave Projects Center dengan alamat:

`https://wave-projects-center-id.vercel.app`

Lingkungan pengujian memerlukan verifikasi sebelum eksekusi. Browser, akun resmi pengujian, serta payment sandbox masih memerlukan konfirmasi.

### 5.4.2 Skenario Pengujian Fungsional

Sebanyak 19 skenario fungsional telah disusun dengan identitas STS-001 sampai STS-019.

| ID      | Skenario                                 | Requirement                    | Test Case |
| ------- | ---------------------------------------- | ------------------------------ | --------- |
| STS-001 | Akses halaman utama                      | FR-001                         | TC-001    |
| STS-002 | Melihat informasi portofolio             | FR-002                         | TC-002    |
| STS-003 | Melihat informasi layanan                | FR-003                         | TC-003    |
| STS-004 | Melihat paket dan harga                  | FR-004                         | TC-004    |
| STS-005 | Memilih paket layanan                    | FR-005                         | TC-005    |
| STS-006 | Mengirim pesan melalui AI Chat           | FR-006                         | TC-006    |
| STS-007 | Mengirim input kosong pada AI Chat       | FR-006                         | TC-007    |
| STS-008 | Menerima respons AI Chat                 | FR-007                         | TC-008    |
| STS-009 | Membuka formulir checkout                | FR-008                         | TC-009    |
| STS-010 | Memeriksa field checkout                 | FR-009                         | TC-010    |
| STS-011 | Mengisi checkout dengan data valid       | FR-008, FR-009, FR-010, FR-011 | TC-011    |
| STS-012 | Mengirim checkout dengan field kosong    | FR-010                         | TC-012    |
| STS-013 | Mengisi email tidak valid                | FR-011                         | TC-013    |
| STS-014 | Mengisi nomor WhatsApp tidak valid       | FR-011                         | TC-014    |
| STS-015 | Membuka halaman login                    | FR-012                         | TC-015    |
| STS-016 | Login menggunakan kredensial valid       | FR-013                         | TC-016    |
| STS-017 | Login menggunakan kredensial tidak valid | FR-014                         | TC-017    |
| STS-018 | Menjalankan simulasi pembayaran          | FR-015                         | TC-018    |
| STS-019 | Mengakses portal tanpa hak akses         | FR-016                         | TC-019    |

Skenario tersebut mencakup navigasi, informasi layanan, interaksi AI Chat, pemesanan, autentikasi, pembayaran, dan pembatasan akses.

Skenario yang melibatkan pengiriman pesan, checkout, autentikasi, atau pembayaran harus memperhatikan izin dan ketersediaan lingkungan pengujian sebelum dieksekusi.

### 5.4.3 Skenario Pengujian Nonfungsional

Sebanyak delapan skenario nonfungsional disusun dengan identitas STS-020 sampai STS-027.

| ID      | Skenario                      | Requirement | Test Case |
| ------- | ----------------------------- | ----------- | --------- |
| STS-020 | Evaluasi kemudahan penggunaan | NFR-001     | TC-020    |
| STS-021 | Evaluasi performa             | NFR-002     | TC-021    |
| STS-022 | Evaluasi keamanan             | NFR-003     | TC-022    |
| STS-023 | Evaluasi kompatibilitas       | NFR-004     | TC-023    |
| STS-024 | Evaluasi responsivitas        | NFR-005     | TC-024    |
| STS-025 | Evaluasi reliabilitas         | NFR-006     | TC-025    |
| STS-026 | Evaluasi ketersediaan         | NFR-007     | TC-026    |
| STS-027 | Evaluasi integritas data      | NFR-008     | TC-027    |

Pengujian nonfungsional menggunakan pendekatan yang disesuaikan dengan karakteristik masing-masing requirement.

Pengujian performa membutuhkan lingkungan dan ambang batas yang disepakati. Pengujian keamanan membutuhkan izin resmi dan ruang lingkup yang jelas. Pengujian kompatibilitas membutuhkan daftar browser dan perangkat yang ditentukan. Sementara itu, pengujian ketersediaan dan integritas data membutuhkan kriteria pengukuran serta akses yang sesuai.

## 5.5 Test Conditions dan Test Cases

Test conditions digunakan untuk mengidentifikasi kondisi yang perlu diperiksa berdasarkan requirement. Kondisi tersebut kemudian dikembangkan menjadi test cases yang memiliki input, langkah pengujian, dan expected result.

Artefak desain yang telah disusun meliputi:

- `docs/02-design/test-conditions.md`
- `docs/03-test-design/test-cases.md`
- `docs/03-test-design/system-test-scenarios.md`
- `docs/03-test-design/unit-strategy.md`

Test conditions mencakup 24 kondisi yang terdiri dari 16 kondisi fungsional dan 8 kondisi nonfungsional.

Test cases mencakup 27 kasus yang terdiri dari 19 kasus fungsional dan 8 kasus nonfungsional.

Setiap test case memiliki keterkaitan terhadap requirement dan test condition yang relevan.

Status aktual dan bukti eksekusi harus dicatat secara terpisah. Test case yang belum dijalankan tidak boleh dinyatakan lulus.

## 5.6 Traceability Pengujian

Traceability digunakan untuk menjaga keterhubungan antara kebutuhan sistem dan aktivitas pengujian.

Alur keterlacakan yang digunakan adalah:

`Requirement → Test Condition → Test Case → System Test Scenario`

Pemetaan tersebut membantu tim memastikan bahwa requirement yang menjadi ruang lingkup pengujian memiliki kondisi dan kasus uji yang sesuai.

Dokumen requirement inventory, test conditions, test cases, dan system test scenarios menjadi sumber utama dalam proses keterlacakan.

Pemetaan yang masih berupa draft perlu direview dan divalidasi oleh Domain Expert serta QA Lead sebelum ditetapkan sebagai pemetaan final.

## 5.7 Prioritas Pengujian

Prioritas skenario ditentukan berdasarkan kepentingan fungsi dan risiko terhadap sistem.

| Prioritas | Skenario                           | Pertimbangan                                                   |
| --------- | ---------------------------------- | -------------------------------------------------------------- |
| High      | STS-001 sampai STS-014             | Mencakup fungsi utama website dan alur pemesanan               |
| High      | STS-016 sampai STS-019             | Berkaitan dengan autentikasi, pembayaran, dan pembatasan akses |
| High      | STS-022                            | Berkaitan dengan risiko keamanan                               |
| Medium    | STS-020, STS-023, STS-024          | Berkaitan dengan usability dan kompatibilitas                  |
| Medium    | STS-021, STS-025, STS-026, STS-027 | Membutuhkan alat, lingkungan, atau kriteria pengukuran khusus  |

Prioritas tersebut merupakan usulan awal dan masih memerlukan persetujuan QA Lead.

## 5.8 Kriteria Kelulusan

Skenario pengujian dapat dinyatakan lulus apabila:

1. Hasil aktual memenuhi expected result.
2. Tidak terdapat kegagalan kritis yang belum ditangani.
3. Bukti pengujian dicatat sesuai prosedur tim.
4. Status pengujian diperbarui berdasarkan hasil eksekusi.
5. Seluruh prasyarat pengujian telah dipenuhi.

Skenario yang belum dapat dijalankan karena keterbatasan akun, sandbox, izin, atau lingkungan harus diberi status Blocked atau Not Executed.

## 5.9 Risiko dan Keterbatasan

Beberapa keterbatasan yang memengaruhi desain pengujian meliputi:

| Risiko/Keterbatasan                                 | Dampak                                                                                | Penanganan                                                    |
| --------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Source code SUT tidak tersedia                      | Unit test fitur belum dapat dilakukan                                                 | Mengupayakan akses source code atau komponen yang dapat diuji |
| Akun resmi belum tersedia                           | Pengujian autentikasi dan portal terbatas                                             | Meminta akun pengujian yang sah                               |
| Payment sandbox belum tersedia                      | Pengujian pembayaran belum dapat dilakukan                                            | Menunggu konfirmasi sandbox dan izin                          |
| Kriteria NFR belum kuantitatif                      | Hasil evaluasi belum memiliki ambang kelulusan yang pasti                             | Menyepakati kriteria dengan tim                               |
| Lingkungan pengujian belum sepenuhnya terverifikasi | Hasil pengujian dapat dipengaruhi kondisi lingkungan                                  | Melakukan verifikasi sebelum eksekusi                         |
| Pengujian pada sistem produksi memiliki batasan     | Pengujian yang mengubah data atau mengirim transaksi tidak dapat dilakukan tanpa izin | Menggunakan lingkungan dan data uji yang disetujui            |

## 5.10 Status Desain Pengujian

Desain pengujian pada bab ini merupakan dasar pelaksanaan aktivitas testing. Dokumen strategi unit testing dan system test scenarios masih berstatus draft dan memerlukan review.

Penyusunan desain dilakukan oleh Test Designer, dengan koordinasi QA Lead, Domain Expert, dan Test Automation Expert sesuai pembagian tanggung jawab proyek.

Hasil implementasi otomasi dan eksekusi pengujian dibahas pada Bab 08, sedangkan pembahasan pengujian API, performa, dan keamanan dibahas pada Bab 09.
