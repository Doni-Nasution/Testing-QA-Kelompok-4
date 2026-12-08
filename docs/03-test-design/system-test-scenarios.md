# System Test Scenarios

**Versi**: 0.1
**Status**: Draft / Early Preparation
**Tanggal**: 03 Desember 2026
**Penyusun**: Fitrah Gisma Ripan
**Peran**: Test Designer (D.3)
**Tahap**: D07 (Persiapan awal untuk aktivitas Test Design & Implementation)
**Reviewer**: Doni Nasution (QA Lead, menunggu review)

## 1. Tujuan

Dokumen ini berisi skenario pengujian sistem (_System Test Scenarios_) untuk mengevaluasi kesesuaian fungsi dan karakteristik kualitas website Wave Projects Center berdasarkan requirement inventory, test conditions, dan test cases yang telah disusun.

Dokumen ini disiapkan lebih awal sebagai inisiatif Test Designer. Penetapan dan persetujuan final tetap memerlukan review QA Lead dan koordinasi dengan anggota tim terkait.

## 2. Ruang Lingkup

Pengujian sistem mencakup:

1. Halaman utama dan navigasi website.
2. Informasi portofolio dan layanan.
3. Informasi paket dan harga.
4. Pemilihan paket layanan.
5. Fitur AI Chat.
6. Formulir pemesanan atau checkout.
7. Halaman login dan pembatasan akses.
8. Karakteristik nonfungsional website.

Pengujian pembayaran, keamanan, performa, dan akses portal yang memerlukan akun atau lingkungan khusus mengikuti batasan serta izin pengujian yang berlaku.

## 3. Referensi

| Referensi | Dokumen                                               |
| --------- | ----------------------------------------------------- |
| REF-001   | `docs/02-design/requirements-inventory.md`            |
| REF-002   | `docs/02-design/test-conditions.md`                   |
| REF-003   | `docs/03-test-design/test-cases.md`                   |
| REF-004   | `test-cases/keyword-test-cases/keyword-test-cases.md` |
| REF-005   | `docs/01-planning/stlc-mapping.md`                    |
| REF-006   | `docs/01-planning/tailored-conformance.md`            |

## 4. Lingkungan Pengujian

| Atribut           | Detail                                     |
| ----------------- | ------------------------------------------ |
| System Under Test | Wave Projects Center                       |
| URL               | https://wave-projects-center-id.vercel.app |
| Jenis Pengujian   | System Testing                             |
| Pendekatan        | Black-box Testing                          |
| Browser           | Belum ditetapkan                           |
| Akun Pengujian    | Menunggu ketersediaan akun resmi           |
| Payment Sandbox   | Menunggu konfirmasi dan akses              |
| Status Lingkungan | Perlu verifikasi sebelum eksekusi          |

## 5. System Test Scenarios

### 5.1 Skenario Fungsional

| Scenario ID | Nama Skenario                            | Kondisi Awal                             | Langkah Utama                                | Hasil yang Diharapkan                                                                    | Requirement                    | Test Case |
| ----------- | ---------------------------------------- | ---------------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------ | --------- |
| STS-001     | Akses halaman utama                      | Website dapat diakses                    | Buka URL utama website                       | Halaman utama tampil tanpa kesalahan kritis                                              | FR-001                         | TC-001    |
| STS-002     | Melihat informasi portofolio             | Halaman utama tersedia                   | Buka bagian portofolio                       | Informasi portofolio dapat ditampilkan                                                   | FR-002                         | TC-002    |
| STS-003     | Melihat informasi layanan                | Website dapat diakses                    | Buka bagian layanan                          | Informasi layanan ditampilkan                                                            | FR-003                         | TC-003    |
| STS-004     | Melihat paket dan harga                  | Website dapat diakses                    | Buka bagian paket                            | Daftar paket dan informasi harga ditampilkan                                             | FR-004                         | TC-004    |
| STS-005     | Memilih paket layanan                    | Daftar paket tersedia                    | Pilih salah satu paket                       | Sistem menampilkan atau meneruskan pilihan paket sesuai alur yang tersedia               | FR-005                         | TC-005    |
| STS-006     | Mengirim pesan melalui AI Chat           | Fitur AI Chat tersedia                   | Masukkan pesan dan kirim                     | Sistem menerima input pesan                                                              | FR-006                         | TC-006    |
| STS-007     | Mengirim input kosong pada AI Chat       | Fitur AI Chat tersedia                   | Kirim pesan tanpa mengisi input              | Sistem menangani input kosong sesuai aturan validasi                                     | FR-006                         | TC-007    |
| STS-008     | Menerima respons AI Chat                 | Fitur AI Chat tersedia                   | Kirim pesan yang valid dan amati respons     | Sistem menampilkan respons atau informasi kegagalan yang sesuai                          | FR-007                         | TC-008    |
| STS-009     | Membuka formulir checkout                | Website dan alur pemesanan tersedia      | Pilih paket dan buka checkout                | Formulir checkout dapat ditampilkan                                                      | FR-008                         | TC-009    |
| STS-010     | Memeriksa ketersediaan field checkout    | Formulir checkout tampil                 | Periksa seluruh field formulir               | Field yang dibutuhkan tersedia                                                           | FR-009                         | TC-010    |
| STS-011     | Mengisi checkout dengan data valid       | Formulir tersedia dan data uji disiapkan | Isi seluruh field dengan data uji yang valid | Sistem menerima data sesuai alur pemesanan dan memvalidasi kelengkapan serta format data | FR-008, FR-009, FR-010, FR-011 | TC-011    |
| STS-012     | Mengirim checkout dengan field kosong    | Formulir checkout tersedia               | Kosongkan field wajib dan kirim              | Sistem menampilkan validasi yang sesuai                                                  | FR-010                         | TC-012    |
| STS-013     | Mengisi email tidak valid                | Formulir checkout tersedia               | Masukkan format email tidak valid            | Sistem menolak atau memberikan validasi pada email                                       | FR-011                         | TC-013    |
| STS-014     | Mengisi nomor WhatsApp tidak valid       | Formulir checkout tersedia               | Masukkan format nomor tidak valid            | Sistem memberikan validasi nomor WhatsApp                                                | FR-011                         | TC-014    |
| STS-015     | Membuka halaman login                    | Website dapat diakses                    | Akses halaman login                          | Halaman login ditampilkan                                                                | FR-012                         | TC-015    |
| STS-016     | Login menggunakan kredensial valid       | Akun uji resmi tersedia                  | Masukkan kredensial valid dan login          | Sistem mengizinkan autentikasi sesuai hak akses                                          | FR-013                         | TC-016    |
| STS-017     | Login menggunakan kredensial tidak valid | Halaman login tersedia                   | Masukkan kredensial tidak valid              | Sistem menolak autentikasi                                                               | FR-014                         | TC-017    |
| STS-018     | Menjalankan simulasi pembayaran          | Payment sandbox dan izin tersedia        | Jalankan alur pembayaran uji                 | Sistem memproses hasil pembayaran sesuai respons sandbox                                 | FR-015                         | TC-018    |
| STS-019     | Mengakses portal tanpa hak akses         | Akun tanpa izin dan URL portal tersedia  | Akses halaman portal tanpa hak akses         | Sistem membatasi akses yang tidak diizinkan                                              | FR-016                         | TC-019    |

### 5.2 Skenario Nonfungsional

| Scenario ID | Nama Skenario                 | Pendekatan Pengujian                                                | Hasil yang Diharapkan                                                   | Requirement                                                                     | Test Case |
| ----------- | ----------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------- | --------- | ------ |
| STS-020     | Evaluasi kemudahan penggunaan | Evaluasi navigasi, keterbacaan, dan konsistensi antarmuka           | Antarmuka dapat digunakan sesuai kriteria usability yang disepakati     | NFR-001                                                                         | TC-020    |
| STS-021     | Evaluasi performa             | Pengukuran waktu respons pada lingkungan dan kondisi yang disetujui | Ukur dan catat waktu respons sistem                                     | Hasil pengukuran dibandingkan dengan ambang batas NFR-002 yang telah disepakati | NFR-002   | TC-021 |
| STS-022     | Evaluasi keamanan             | Pengujian keamanan terbatas dengan izin resmi                       | Lakukan pengujian berdasarkan ruang lingkup dan kriteria yang disetujui | Hasil pengujian dievaluasi dan seluruh temuan didokumentasikan                  | NFR-003   | TC-022 |
| STS-023     | Evaluasi kompatibilitas       | Pengujian pada browser dan perangkat yang ditentukan                | Fungsi utama berjalan konsisten pada lingkungan yang didukung           | NFR-004                                                                         | TC-023    |
| STS-024     | Evaluasi responsivitas        | Pengujian tampilan pada ukuran layar berbeda                        | Tata letak dan fungsi tetap dapat digunakan                             | NFR-005                                                                         | TC-024    |
| STS-025     | Evaluasi reliabilitas         | Pengamatan kestabilan fungsi melalui pengulangan pengujian          | Sistem beroperasi konsisten selama periode pengujian                    | NFR-006                                                                         | TC-025    |
| STS-026     | Evaluasi ketersediaan         | Pemantauan akses website pada periode yang ditentukan               | Website tersedia sesuai target ketersediaan yang disepakati             | NFR-007                                                                         | TC-026    |
| STS-027     | Evaluasi integritas data      | Pemeriksaan konsistensi data pada alur yang memiliki akses dan izin | Data tidak berubah atau hilang secara tidak semestinya                  | NFR-008                                                                         | TC-027    |

## 6. Prioritas Skenario

Prioritas berikut merupakan usulan awal dan belum menjadi keputusan final tim.

| Prioritas | Skenario                           | Alasan                                                                     |
| --------- | ---------------------------------- | -------------------------------------------------------------------------- |
| High      | STS-001 sampai STS-014             | Mencakup fungsi utama website dan alur pemesanan                           |
| High      | STS-016 sampai STS-019             | Berkaitan dengan autentikasi, pembayaran, dan pembatasan akses             |
| Medium    | STS-020, STS-023, STS-024          | Berkaitan dengan kemudahan penggunaan dan kompatibilitas                   |
| Medium    | STS-021, STS-025, STS-026, STS-027 | Memerlukan lingkungan, alat, atau kriteria pengukuran khusus               |
| High      | STS-022                            | Berkaitan dengan risiko keamanan, tetapi pelaksanaan memerlukan izin resmi |

## 7. Kriteria Kelulusan

Skenario dapat dinyatakan lulus apabila:

1. Hasil aktual memenuhi hasil yang diharapkan.
2. Tidak terdapat kegagalan kritis yang belum ditangani.
3. Bukti pengujian dicatat sesuai prosedur tim.
4. Status pengujian diperbarui berdasarkan hasil eksekusi.
5. Pengujian yang membutuhkan akun, sandbox, atau izin khusus hanya dijalankan setelah prasyarat terpenuhi.

Skenario yang belum dapat dijalankan harus diberi status _Blocked_ atau _Not Executed_, bukan dianggap lulus.

## 8. Batasan dan Asumsi

1. Dokumen ini masih berupa draft dan belum mendapatkan persetujuan QA Lead.
2. Pemetaan requirement dan test case merupakan pemetaan awal yang perlu direview.
3. Ketersediaan fitur pada antarmuka tidak otomatis membuktikan seluruh proses backend berjalan benar.
4. Respons AI belum dinilai berdasarkan kebenaran semantik tanpa kriteria evaluasi yang disepakati.
5. Pengujian pembayaran membutuhkan sandbox dan izin resmi.
6. Pengujian keamanan dan performa pada sistem produksi tidak dilakukan tanpa persetujuan.
7. Pengujian login dan portal memerlukan akun uji yang sah.
8. Kriteria kuantitatif NFR masih perlu ditetapkan bersama QA Lead.

## 9. Review dan Validasi

| Pihak                   | Tanggung Jawab                             | Status                |
| ----------------------- | ------------------------------------------ | --------------------- |
| Fitrah Gisma Ripan      | Penyusunan draft skenario                  | Draft disusun         |
| Doni Nasution           | Review dan persetujuan QA                  | Menunggu review       |
| Fiyado Yudha Witama     | Validasi kebutuhan domain                  | Menunggu validasi     |
| Ghatfani Muhammad Ilham | Review kesesuaian dengan otomasi integrasi | Menunggu sinkronisasi |

## 10. Riwayat Perubahan

| Versi | Tanggal    | Perubahan                             | Penyusun           |
| ----- | ---------- | ------------------------------------- | ------------------ |
| 0.1   | 03-12-2026 | Penyusunan awal system test scenarios | Fitrah Gisma Ripan |
