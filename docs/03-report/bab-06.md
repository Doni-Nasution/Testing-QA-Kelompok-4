# BAB 06

# KEYWORD LIBRARY DAN DATA-DRIVEN TESTING

## 6.1 Tujuan

Bab ini menjelaskan rancangan keyword library dan pendekatan data-driven testing yang digunakan dalam proyek Testing & QA Kelompok 4.

Keyword library digunakan untuk memisahkan langkah pengujian dari detail implementasi teknis sehingga test case dapat disusun menggunakan keyword yang lebih mudah dipahami dan digunakan kembali.

Data-driven testing digunakan untuk menjalankan skenario pengujian dengan variasi data input dan expected result tanpa harus membuat ulang struktur pengujian untuk setiap variasi.

## 6.2 Pendekatan Keyword-Driven Testing

Proyek menggunakan pendekatan Keyword-Driven Testing (KDT), yaitu metode pengujian yang merepresentasikan langkah pengujian melalui keyword yang memiliki fungsi tertentu.

Setiap keyword mewakili tindakan atau verifikasi yang dapat digunakan dalam satu atau beberapa test case.

Pendekatan ini memiliki beberapa tujuan:

1. Meningkatkan penggunaan kembali langkah pengujian.
2. Memisahkan logika bisnis dari interaksi teknis.
3. Menyederhanakan penyusunan test case.
4. Mempermudah pemeliharaan otomasi.
5. Menjaga konsistensi langkah pengujian.

Implementasi otomasi menggunakan Robot Framework dengan resource file sebagai tempat penyimpanan keyword.

## 6.3 Struktur Keyword Library

Keyword library proyek disusun berdasarkan fungsi dan lapisan implementasinya.

Struktur dokumentasi keyword library meliputi:

- `keyword-library/keyword-library.md`
- `keyword-library/domain/`
- `keyword-library/interface/`
- `keyword-library/annexg-mapping.json`

Dokumentasi keyword dibagi menjadi Domain Layer dan Test Interface Layer.

### 6.3.1 Domain Layer

Domain Layer berisi keyword yang merepresentasikan tindakan atau verifikasi berdasarkan kebutuhan bisnis aplikasi.

Contohnya meliputi:

- Konsultasi melalui AI Chat.
- Pengisian pesan konsultasi.
- Verifikasi tampilan halaman konsultasi.
- Interaksi pemesanan.
- Validasi data pemesanan.
- Verifikasi alur order.

Dokumentasi domain yang tersedia meliputi:

| Dokumen                    | Cakupan                |
| -------------------------- | ---------------------- |
| `domain/auth`              | Autentikasi            |
| `domain/consultation.md`   | Konsultasi dan AI Chat |
| `domain/order.md`          | Pemesanan              |
| `domain/route-contract.md` | Kontrak endpoint API   |

Keyword domain dirancang agar test case dapat menggunakan istilah yang menggambarkan tujuan bisnis, bukan detail teknis antarmuka.

Tidak seluruh keyword domain telah diimplementasikan sebagai resource Robot Framework. Resource autentikasi dan route contract telah tersedia, sedangkan resource khusus consultation dan order masih menjadi pekerjaan lanjutan.

### 6.3.2 Test Interface Layer

Test Interface Layer berisi keyword yang berhubungan langsung dengan interaksi teknis terhadap sistem.

Lapisan ini mencakup:

| Resource                       | Fungsi                                         |
| ------------------------------ | ---------------------------------------------- |
| `interface/web.resource`       | Interaksi dan verifikasi melalui browser       |
| `interface/api.resource`       | Pengiriman request dan pemeriksaan respons API |
| `interface/reporting.resource` | Dukungan pelaporan hasil pengujian             |

Resource interface digunakan oleh lapisan pengujian yang lebih tinggi untuk menjalankan tindakan teknis.

Pemisahan tersebut bertujuan agar detail interaksi browser atau API tidak perlu ditulis berulang kali dalam setiap test case.

### 6.3.3 Resource Konfigurasi dan Locator

Selain Domain Layer dan Test Interface Layer, terdapat resource pendukung:

| File                                                  | Fungsi                                            |
| ----------------------------------------------------- | ------------------------------------------------- |
| `automation/resources/config.resource`                | Konfigurasi URL, timeout, dan parameter pengujian |
| `automation/resources/locators.resource`              | Penyimpanan locator elemen antarmuka              |
| `automation/resources/domain/auth.resource`           | Keyword domain autentikasi                        |
| `automation/resources/domain/route_contract.resource` | Keyword pemeriksaan kontrak route API             |

Konfigurasi pengujian juga menerapkan pembatasan tindakan yang dapat mengubah data. Pengaturan `ALLOW_WRITE` secara default bernilai `FALSE`, sehingga pengujian yang melakukan perubahan data tidak diaktifkan secara otomatis.

## 6.4 Keyword Test Cases

Keyword Test Cases (KTC) merupakan rancangan kasus pengujian yang menggunakan keyword sebagai representasi langkah-langkah pengujian.

Dokumentasi KTC disimpan pada:

- `test-cases/keyword-test-cases/keyword-test-cases.md`
- `test-cases/keyword-test-cases/consultation-ktc.md`
- `test-cases/keyword-test-cases/order-ktc.md`

KTC yang telah didokumentasikan berjumlah 27 kasus, dengan pembagian:

| Kelompok          | Jumlah |
| ----------------- | -----: |
| KTC fungsional    |     19 |
| KTC nonfungsional |      8 |
| Total             |     27 |

KTC digunakan untuk menghubungkan tujuan pengujian dengan keyword yang diperlukan.

Sebelum digunakan dalam eksekusi, setiap KTC perlu diperiksa kesesuaian keyword, prasyarat, data pengujian, dan hasil yang diharapkan.

## 6.5 Pemetaan Keyword dan Test Case

Pemetaan keyword bertujuan memastikan setiap langkah dalam test case memiliki keyword yang sesuai.

Hubungan antarartefak pengujian dapat dijelaskan sebagai berikut:

`Requirement → Test Case → Keyword Test Case → Keyword Library → Robot Framework Resource`

Requirement menjadi dasar kebutuhan pengujian. Test case menjelaskan kondisi dan hasil yang diharapkan. KTC menerjemahkan langkah pengujian menjadi keyword yang dapat digunakan dalam otomasi.

Keyword library kemudian menyediakan definisi keyword, sedangkan resource Robot Framework menyediakan implementasi teknisnya.

Pemetaan ini membantu mengidentifikasi keyword yang telah tersedia, keyword yang masih perlu dibuat, serta kebutuhan sinkronisasi antara dokumentasi dan implementasi.

## 6.6 Data-Driven Testing

### 6.6.1 Konsep

Data-driven testing merupakan pendekatan pengujian yang memisahkan struktur test dari data yang digunakan.

Satu struktur pengujian dapat dijalankan menggunakan beberapa variasi data sehingga pengujian tidak harus ditulis ulang untuk setiap kombinasi input.

Data pengujian dapat mencakup:

- Input valid.
- Input tidak valid.
- Input kosong.
- Variasi parameter endpoint.
- Variasi expected status code.
- Variasi expected response.

### 6.6.2 Sumber Data Pengujian

Sumber data yang digunakan dalam proyek meliputi:

| File atau Direktori                | Tujuan                                     |
| ---------------------------------- | ------------------------------------------ |
| `test-data/uat/`                   | Menyimpan data pengujian UAT               |
| `test-data/api_routes.csv`         | Menyediakan data route API                 |
| `test-data/api_json_endpoints.csv` | Menyediakan daftar endpoint API JSON       |
| `test-data/boundary_checkout.csv`  | Menyediakan variasi data boundary checkout |

Setiap dataset digunakan sesuai kebutuhan skenario pengujian dan batasan akses yang berlaku.

### 6.6.3 Penerapan pada API Testing

Pada pengujian API, data endpoint dapat dibaca dari file CSV sehingga satu struktur test dapat digunakan untuk memeriksa beberapa endpoint.

Data pengujian dapat memuat informasi seperti:

- Nama endpoint.
- HTTP method.
- Path.
- Expected status code.
- Expected content type.
- Expected response.

Pengujian API JSON menggunakan Robot Framework dan data endpoint yang disimpan dalam CSV.

Pendekatan tersebut membantu menjaga konsistensi pemeriksaan endpoint dan memudahkan penambahan variasi data.

### 6.6.4 Penerapan pada Boundary Testing

Dataset `boundary_checkout.csv` disiapkan untuk mendukung pengujian variasi input checkout.

Variasi data boundary dapat digunakan untuk memeriksa:

1. Input pada batas minimum.
2. Input pada batas maksimum.
3. Input di bawah batas minimum.
4. Input di atas batas maksimum.
5. Format input yang tidak valid.
6. Field wajib yang kosong.

Pelaksanaan pengujian yang dapat mengirim atau mengubah data checkout tetap harus mengikuti pembatasan izin dan konfigurasi lingkungan.

### 6.6.5 Pengelolaan Data Pengujian

Data pengujian perlu dikelola agar hasil dapat ditelusuri dan direproduksi.

Prinsip pengelolaannya meliputi:

1. Data memiliki struktur yang konsisten.
2. Setiap variasi memiliki tujuan pengujian.
3. Expected result ditentukan sebelum eksekusi.
4. Data sensitif tidak digunakan tanpa izin.
5. Data yang dapat menyebabkan perubahan pada sistem produksi harus dibatasi.
6. Perubahan dataset perlu didokumentasikan.

## 6.7 Hubungan dengan Robot Framework

Robot Framework digunakan sebagai test automation framework untuk menjalankan test suite berdasarkan keyword.

Resource file menyediakan keyword yang dapat dipanggil dari test suite. Dataset menyediakan variasi input untuk pengujian yang menggunakan pendekatan data-driven.

Secara konseptual, alur otomasi adalah:

1. Test suite memanggil keyword.
2. Keyword menggunakan resource yang sesuai.
3. Resource menjalankan interaksi browser atau API.
4. Data pengujian menyediakan variasi input.
5. Hasil aktual dibandingkan dengan expected result.
6. Robot Framework menghasilkan laporan eksekusi.

Implementasi dan hasil eksekusi otomasi dibahas lebih lanjut pada Bab 08.

## 6.8 Kesenjangan Dokumentasi dan Implementasi

Berdasarkan dokumentasi keyword library dan struktur resource automation, masih terdapat beberapa kesenjangan yang perlu diperhatikan.

| Area                     | Kondisi                                              | Tindak Lanjut                                              |
| ------------------------ | ---------------------------------------------------- | ---------------------------------------------------------- |
| Domain Authentication    | Resource tersedia                                    | Sinkronisasi dokumentasi dan implementasi                  |
| Domain Route Contract    | Resource tersedia                                    | Mempertahankan pemeriksaan kontrak API                     |
| Domain Consultation      | Dokumentasi tersedia, resource khusus belum tersedia | Implementasi setelah izin dan kebutuhan dikonfirmasi       |
| Domain Order             | Dokumentasi tersedia, resource khusus belum tersedia | Implementasi setelah lingkungan aman tersedia              |
| Test Interface Web       | Resource tersedia                                    | Pemeliharaan locator dan keyword                           |
| Test Interface API       | Resource tersedia                                    | Pemeliharaan request dan validasi respons                  |
| Test Interface Reporting | Resource tersedia                                    | Pemeliharaan pelaporan                                     |
| Data-driven API          | Dataset dan suite tersedia                           | Menjaga konsistensi dataset dan test suite                 |
| Boundary Checkout        | Dataset tersedia                                     | Memastikan pengujian mengikuti izin dan batasan lingkungan |

Kesenjangan tersebut menunjukkan bahwa dokumentasi keyword dan implementasi resource tidak selalu memiliki tingkat penyelesaian yang sama.

Oleh karena itu, status implementasi harus dibedakan dari status dokumentasi. Keyword yang telah didokumentasikan tidak otomatis berarti telah tersedia dan dapat dieksekusi melalui Robot Framework.

## 6.9 Batasan dan Pertimbangan

Penerapan keyword-driven dan data-driven testing memiliki beberapa batasan:

1. Implementasi keyword bergantung pada ketersediaan resource dan locator yang sesuai.
2. Beberapa keyword domain masih memerlukan implementasi.
3. Pengujian yang memerlukan perubahan data harus mengikuti izin dan pembatasan lingkungan.
4. Dataset harus disesuaikan dengan kondisi aktual SUT.
5. Data-driven testing tidak menjamin validitas hasil apabila expected result tidak didefinisikan dengan benar.
6. Dokumentasi dan implementasi perlu diperbarui secara konsisten.

## 6.10 Kesimpulan

Keyword library dan data-driven testing digunakan untuk meningkatkan keteraturan, penggunaan kembali, dan pemeliharaan otomasi pengujian.

Keyword library memisahkan kebutuhan bisnis dari detail teknis interaksi sistem, sedangkan data-driven testing memungkinkan satu struktur pengujian digunakan dengan beberapa variasi input.

Keduanya menjadi bagian dari rancangan otomasi proyek yang menggunakan Robot Framework. Status implementasi, hasil eksekusi, serta evaluasi regresi dijelaskan lebih lanjut pada Bab 08.
