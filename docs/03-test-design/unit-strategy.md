# Strategi Unit Testing

**Versi**: 0.1
**Tanggal**: 03 Desember 2026
**Penyusun**: Fitrah Gisma Ripan (FG)
**Reviewer**: Doni Nasution (DN)
**Kolaborator teknis**: Ghatfani Muhammad Ilham (GI)

## 1. Tujuan

Dokumen ini menjelaskan strategi pengujian unit dalam proyek Testing & QA Kelompok 4. Strategi disusun untuk memastikan pengujian pada level unit dapat dilakukan secara terstruktur, terukur, dan sesuai dengan ketersediaan kode sumber serta lingkungan pengujian.

## 2. Ruang Lingkup

Pengujian unit direncanakan untuk memeriksa perilaku komponen atau fungsi secara terisolasi tanpa mengakses jaringan maupun aplikasi SUT secara langsung.

Ruang lingkup mencakup:

- Pemeriksaan kesiapan lingkungan pengujian.
- Identifikasi unit atau fungsi yang dapat diuji.
- Penentuan kriteria dan pendekatan pengujian unit.
- Pengukuran code coverage apabila source code tersedia.
- Dokumentasi hasil dan keterbatasan pengujian.

## 3. Kondisi Saat Ini

Berdasarkan pemeriksaan repositori, kondisi unit testing adalah sebagai berikut:

| Komponen                   | Kondisi                         |
| -------------------------- | ------------------------------- |
| Framework                  | Pytest                          |
| Bahasa runner              | Python                          |
| Versi minimum Python       | 3.10                            |
| Direktori unit test        | `unit-integration/unit/`        |
| Direktori integration test | `unit-integration/integration/` |
| Konfigurasi pytest         | `unit-integration/pytest.ini`   |
| Konfigurasi coverage       | `unit-integration/.coveragerc`  |
| Source code SUT            | Tidak tersedia di repositori    |
| Baseline coverage          | Belum tersedia                  |
| Target coverage            | Belum ditetapkan                |

SUT berupa aplikasi web Next.js yang berada di luar repositori pengujian. Oleh karena itu, pengujian unit terhadap fungsi internal aplikasi belum dapat dilakukan berdasarkan source code saat ini.

## 4. Strategi Pengujian

### 4.1 Pemeriksaan Kesiapan Lingkungan

Pengujian awal dilakukan untuk memastikan lingkungan dan dependency pengujian tersedia.

Pemeriksaan yang sudah terdapat pada `test_sanity.py`:

| ID         | Pengujian                | Tujuan                                      |
| ---------- | ------------------------ | ------------------------------------------- |
| UT-SAN-001 | Python version supported | Memastikan Python minimal versi 3.10        |
| UT-SAN-002 | Pytest is available      | Memastikan framework Pytest dapat digunakan |
| UT-SAN-003 | Requests importable      | Memastikan library Requests tersedia        |

Ketiga pengujian tersebut merupakan sanity test terhadap lingkungan, bukan unit test terhadap fitur aplikasi SUT.

### 4.2 Pengujian Unit Fitur

Apabila source code komponen atau fungsi SUT tersedia dan dapat diakses, pengujian unit dapat dirancang dengan ketentuan:

- Satu pengujian memeriksa satu perilaku utama.
- Setiap pengujian memiliki input dan expected result yang jelas.
- Komponen diuji secara terisolasi.
- Dependency eksternal dapat menggunakan mock atau stub.
- Pengujian tidak melakukan request ke SUT live.
- Nama fungsi pengujian menggunakan pola `test_<nama_perilaku>`.

### 4.3 Pemisahan Unit dan Integration Test

Unit test dan integration test dipisahkan berdasarkan kebutuhan aksesnya.

| Aspek          | Unit Test                           | Integration Test                   |
| -------------- | ----------------------------------- | ---------------------------------- |
| Tujuan         | Memeriksa unit secara terisolasi    | Memeriksa interaksi antar komponen |
| Akses jaringan | Tidak diperbolehkan                 | Diperbolehkan                      |
| Direktori      | `unit/`                             | `integration/`                     |
| Marker         | Tidak memerlukan marker integration | `integration`                      |
| Akses SUT live | Tidak                               | Ya, sesuai izin dan batasan        |

## 5. Strategi Code Coverage

Code coverage digunakan untuk mengetahui bagian kode yang telah dieksekusi selama pengujian.

Konfigurasi coverage saat ini menggunakan:

- Branch coverage.
- Laporan terminal.
- Laporan HTML.
- Laporan XML.

Namun, pengukuran coverage terhadap kode aplikasi belum dapat dilakukan karena source code SUT tidak tersedia di repositori.

Target coverage dan nilai `fail_under` belum ditetapkan. Penetapan ambang coverage perlu menunggu ketersediaan source code, baseline, serta kesepakatan tim.

## 6. Kriteria Pengujian

Pengujian unit yang dikembangkan selanjutnya diharapkan memenuhi kriteria berikut:

1. Pengujian dapat dijalankan menggunakan Pytest.
2. Setiap test memiliki tujuan dan expected result yang jelas.
3. Test tidak mengakses jaringan atau SUT live.
4. Test dapat dijalankan secara independen.
5. Hasil pengujian dapat ditelusuri melalui laporan.
6. Kegagalan test harus menghasilkan informasi yang dapat digunakan untuk investigasi.

## 7. Pembagian Tanggung Jawab

| Anggota                      | Peran                  | Tanggung Jawab                                               |
| ---------------------------- | ---------------------- | ------------------------------------------------------------ |
| Doni Nasution (DN)           | QA Lead / Test Manager | Bertanggung jawab atas koordinasi dan persetujuan strategi   |
| Fitrah Gisma Ripan (FG)      | Test Designer          | Menyusun rancangan strategi dan kriteria pengujian           |
| Ghatfani Muhammad Ilham (GI) | Test Automation Expert | Menangani implementasi teknis, runner, dan otomasi unit test |
| Fiyado Yudha Witama (FY)     | Domain Expert          | Memberikan konsultasi terkait kebutuhan dan domain           |

Pembagian tersebut mengikuti matriks RACI proyek.

## 8. Risiko dan Keterbatasan

| Risiko/Keterbatasan              | Dampak                                                | Penanganan                                               |
| -------------------------------- | ----------------------------------------------------- | -------------------------------------------------------- |
| Source code SUT tidak tersedia   | Unit test fitur belum dapat dirancang secara spesifik | Meminta akses source code atau komponen yang dapat diuji |
| Baseline coverage belum tersedia | Cakupan pengujian belum dapat dinilai                 | Menunggu source code dan pengukuran awal                 |
| Target coverage belum ditentukan | Belum ada ambang kelulusan coverage                   | Menetapkan target melalui kesepakatan tim                |
| Ketergantungan pada environment  | Test dapat gagal akibat konfigurasi lingkungan        | Mempertahankan sanity test                               |

## 9. Rekomendasi

1. Mempertahankan sanity test sebagai pemeriksaan kesiapan runner.
2. Mengidentifikasi kemungkinan akses terhadap source code SUT.
3. Menambahkan unit test fitur apabila source code tersedia.
4. Menentukan baseline dan target coverage setelah kode yang dapat diuji tersedia.
5. Memastikan unit test tetap terpisah dari integration test.

## 10. Status Dokumen

Dokumen ini merupakan rancangan strategi unit testing versi 0.1. Strategi dapat diperbarui setelah koordinasi dengan QA Lead dan Test Automation Expert serta setelah ketersediaan source code SUT dikonfirmasi.
