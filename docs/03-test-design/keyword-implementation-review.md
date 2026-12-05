# Review Implementasi Keyword-Driven Testing

**Versi**: 0.1  
**Penulis**: Fitrah Gisma Ripan (Test Designer D.3)  
**Hari**: D10  
**Pertemuan**: P10  
**Status**: Draft

## 1. Tujuan

Dokumen ini bertujuan meninjau kesesuaian antara rancangan Keyword-Driven Testing (KDT) dengan dokumentasi keyword dan implementasi automation yang tersedia di repository proyek.

Review dilakukan untuk:

- Memeriksa keterlacakan Keyword Test Cases (KTC) terhadap keyword yang dirancang.
- Membandingkan dokumentasi Interface Layer dengan implementasi resource Robot Framework.
- Mengidentifikasi kesenjangan antara Domain Layer yang didokumentasikan dan implementasi automation.
- Mencatat kebutuhan pengembangan serta rekomendasi untuk tahap implementasi dan eksekusi pengujian.

## 2. Ruang Lingkup

Review mencakup:

1. **Keyword Test Cases** pada `test-cases/keyword-test-cases/keyword-test-cases.md`.
2. **Domain Layer** pada `keyword-library/domain/`.
3. **Interface Layer** pada `keyword-library/interface/`.
4. **Implementasi resource automation** pada `automation/resources/`.
5. **Smoke test suite** pada `automation/suites/smoke/smoke.robot`.
6. **Reporting dan teardown** pada `automation/resources/interface/reporting.resource`.

Review berfokus pada pemeriksaan dokumentasi dan struktur implementasi. Dokumen ini tidak menyatakan bahwa seluruh test case telah berhasil dieksekusi.

## 3. Referensi

| Referensi                    | Lokasi                                                |
| ---------------------------- | ----------------------------------------------------- |
| Keyword Test Cases           | `test-cases/keyword-test-cases/keyword-test-cases.md` |
| Domain Keyword: Consultation | `keyword-library/domain/consultation.md`              |
| Domain Keyword: Order        | `keyword-library/domain/order.md`                     |
| Interface Keyword: Web       | `keyword-library/interface/web.md`                    |
| Interface Resource: Web      | `automation/resources/interface/web.resource`         |
| Reporting Resource           | `automation/resources/interface/reporting.resource`   |
| Smoke Test Suite             | `automation/suites/smoke/smoke.robot`                 |
| Pemetaan STLC                | `docs/01-planning/stlc-mapping.md`                    |
| Strategi Unit Testing        | `docs/03-test-design/unit-strategy.md`                |
| Skenario System Testing      | `docs/03-test-design/system-test-scenarios.md`        |

## 4. Metodologi Review

Review dilakukan melalui pemeriksaan statis terhadap dokumen dan file automation yang tersedia di repository.

Aktivitas review meliputi:

1. Mengidentifikasi keyword yang digunakan oleh setiap KTC.
2. Memeriksa keberadaan keyword pada dokumentasi Domain Layer.
3. Memeriksa keberadaan keyword Interface Layer pada file resource.
4. Membandingkan status dokumentasi dengan implementasi yang ditemukan.
5. Mengidentifikasi kebutuhan keyword yang belum tersedia atau belum terintegrasi.
6. Menyusun rekomendasi berdasarkan kesenjangan yang ditemukan.

**Batasan:** Pemeriksaan statis tidak membuktikan bahwa keyword berjalan dengan benar saat eksekusi. Validasi runtime memerlukan pelaksanaan test suite dan pemeriksaan hasil eksekusi.

## 5. Hasil Pemeriksaan

### 5.1 Cakupan Keyword Test Cases

Dokumen KTC memiliki total 27 kasus pengujian:

| Jenis         | Rentang KTC                | Jumlah |
| ------------- | -------------------------- | -----: |
| Fungsional    | KTC-001 sampai KTC-019     |     19 |
| Nonfungsional | KTC-020 sampai KTC-027     |      8 |
| **Total**     | **KTC-001 sampai KTC-027** | **27** |

Pengujian nonfungsional tidak seluruhnya membutuhkan Domain Keyword karena beberapa pendekatan menggunakan alat ukur, observasi, konfigurasi lingkungan, dan prosedur khusus.

### 5.2 Pemeriksaan Domain Layer

Berdasarkan dokumentasi yang diperiksa, terdapat 14 Domain Keyword.

| Domain       | Jumlah Keyword | Status Dokumentasi |
| ------------ | -------------: | ------------------ |
| Consultation |              6 | Draft v0.1         |
| Order        |              8 | Draft v0.1         |
| **Total**    |         **14** | **Draft**          |

Kedua dokumen Domain Layer masih mencantumkan keterangan `TBD (menunggu KTC D07)` pada pemetaan keyword.

Padahal dokumen KTC sudah tersedia. Hal ini menunjukkan bahwa pemetaan Domain Keyword terhadap KTC perlu diperbarui dan divalidasi.

### 5.3 Pemeriksaan Implementasi Resource

Hasil pemeriksaan direktori `automation/resources/` menunjukkan empat file resource:

| File                           | Fungsi                                             |
| ------------------------------ | -------------------------------------------------- |
| `locators.resource`            | Penyimpanan locator elemen                         |
| `config.resource`              | Konfigurasi automation                             |
| `interface/web.resource`       | Implementasi Interface Keyword untuk interaksi web |
| `interface/reporting.resource` | Pengelolaan bukti dan teardown                     |

Belum ditemukan file resource khusus Domain Layer.

Dengan demikian, 14 Domain Keyword yang tercantum dalam dokumentasi belum dapat dikonfirmasi memiliki implementasi tersendiri berdasarkan struktur resource yang diperiksa.

### 5.4 Pemeriksaan Interface Layer

Dokumentasi `keyword-library/interface/web.md` memuat 11 Interface Keyword.

Seluruh 11 keyword tersebut telah ditemukan dalam implementasi `automation/resources/interface/web.resource`.

Hasil ini menunjukkan kesesuaian antara dokumentasi dan keberadaan keyword pada resource Interface Layer.

Namun, keberadaan keyword dalam file resource belum otomatis membuktikan seluruh fungsi berjalan sesuai ekspektasi. Pengujian runtime tetap diperlukan.

### 5.5 Pemeriksaan Smoke Test

Smoke Test memiliki lima test case:

| ID       | Skenario                         | Temuan                                                    |
| -------- | -------------------------------- | --------------------------------------------------------- |
| SMOKE-01 | Homepage ditampilkan             | Menggunakan Interface Keyword; tag KTC/REQ masih TODO     |
| SMOKE-02 | Halaman konsultasi dapat diakses | Menggunakan Interface Keyword; belum memiliki tag KTC/REQ |
| SMOKE-03 | Halaman pemesanan dapat diakses  | Menggunakan Interface Keyword; belum memiliki tag KTC/REQ |
| SMOKE-04 | Bagian layanan dapat diakses     | Menggunakan Interface Keyword; belum memiliki tag KTC/REQ |
| SMOKE-05 | Input konsultasi menerima teks   | Menggunakan Interface Keyword; belum memiliki tag KTC/REQ |

Smoke Test menggunakan Interface Keyword secara langsung, seperti:

- `Open Page`
- `Click Element`
- `Verify Element Is Visible`
- `Verify URL Contains`
- `Input Text Into Field`
- `Verify Field Has Value`

Belum ditemukan pemanggilan Domain Keyword seperti `Open Consultation Chat` atau `Open Order Page`.

Smoke Test juga menggunakan pendekatan read-only. Pesan konsultasi hanya diketik dan tidak dikirim, sedangkan formulir pemesanan tidak disubmit.

### 5.6 Pemeriksaan Reporting dan Teardown

File `automation/resources/interface/reporting.resource` menyediakan mekanisme pengelolaan bukti kegagalan melalui screenshot dan pencatatan informasi terkait.

Smoke Test menggunakan:

- `Finish Test With Evidence` sebagai Test Teardown.
- `End Test Session` sebagai Suite Teardown.

Mekanisme ini menunjukkan adanya pengelolaan bukti kegagalan dan pembersihan konteks browser setelah pengujian.

## 6. Analisis Kesenjangan Implementasi

Berdasarkan hasil pemeriksaan, ditemukan beberapa kesenjangan berikut.

| ID     | Temuan                                                                | Dampak                                                           | Prioritas |
| ------ | --------------------------------------------------------------------- | ---------------------------------------------------------------- | --------- |
| GAP-01 | Pemetaan Domain Keyword masih berstatus TBD                           | Keterlacakan KTC terhadap Domain Keyword belum lengkap           | Tinggi    |
| GAP-02 | Belum ditemukan resource khusus Domain Layer                          | Rancangan Domain Keyword belum terbukti terimplementasi          | Tinggi    |
| GAP-03 | Smoke Test menggunakan Interface Keyword secara langsung              | Integrasi dua lapisan KDT belum terlihat                         | Sedang    |
| GAP-04 | Tag KTC/REQ belum lengkap pada Smoke Test                             | Traceability automation terhadap kebutuhan belum memadai         | Sedang    |
| GAP-05 | Beberapa KTC membutuhkan keyword atau fasilitas tambahan              | Sebagian skenario belum siap dieksekusi                          | Sedang    |
| GAP-06 | Status dokumentasi Domain Layer belum diselaraskan dengan KTC terbaru | Dokumentasi berpotensi tidak mencerminkan kondisi proyek terkini | Sedang    |

Catatan:

- GAP-05 tidak berarti seluruh KTC harus memiliki Domain Keyword. KTC nonfungsional dapat menggunakan pendekatan dan alat pengujian khusus.
- Status Blocked atau Not Executed pada KTC tidak diubah berdasarkan pemeriksaan statis ini.
- Temuan GAP-01 dan GAP-02 perlu dikonfirmasi bersama pemilik implementasi sebelum dilakukan perubahan.

## 7. Rekomendasi

Rekomendasi perbaikan berdasarkan hasil review:

1. Memperbarui pemetaan Domain Keyword terhadap KTC yang relevan.
2. Memastikan implementasi Domain Layer tersedia dan sesuai dengan dokumentasi keyword.
3. Mengintegrasikan Domain Keyword ke dalam test suite secara bertahap.
4. Melengkapi tag KTC dan Requirement pada Smoke Test berdasarkan hasil validasi Test Designer dan QA Lead.
5. Memisahkan kebutuhan keyword automation dari kebutuhan pengujian nonfungsional yang menggunakan alat ukur eksternal.
6. Memvalidasi keyword melalui pengujian runtime sebelum menyatakan implementasi selesai.
7. Memperbarui status KTC setelah terdapat bukti eksekusi yang dapat diverifikasi.

Perubahan pada resource automation dan dokumentasi Domain Layer perlu dikoordinasikan dengan Test Automation Expert dan QA Lead.

## 8. Batasan Review

Review ini memiliki beberapa batasan:

- Pemeriksaan dilakukan terhadap file yang tersedia di repository pada saat review.
- Tidak semua Domain Keyword telah dibuktikan melalui eksekusi.
- Pemeriksaan statis tidak menggantikan pengujian fungsional.
- KTC yang membutuhkan akun khusus, izin, staging, atau transaksi sandbox tidak boleh dianggap siap dieksekusi tanpa prasyarat.
- Pengujian yang menggunakan kuota AI atau transaksi pembayaran tidak dilakukan dalam review ini.

## 9. Kesimpulan

Hasil review menunjukkan bahwa dokumentasi Keyword-Driven Testing telah mencakup 27 Keyword Test Cases, 14 Domain Keyword, dan 11 Interface Keyword.

Implementasi Interface Layer telah ditemukan pada resource automation. Namun, belum ditemukan resource khusus Domain Layer sehingga integrasi antara Domain Layer dan Interface Layer belum dapat dikonfirmasi.

Smoke Test telah menggunakan Interface Keyword secara langsung dan menyediakan mekanisme reporting serta teardown. Akan tetapi, keterlacakan terhadap KTC dan Requirement masih perlu dilengkapi.

Dengan demikian, implementasi KDT telah memiliki fondasi Interface Layer, tetapi masih memerlukan penyelarasan dokumentasi, implementasi Domain Layer, dan traceability sebelum cakupan automation dapat dinyatakan lengkap.

**Status akhir review: Draft, menunggu validasi dan tindak lanjut dari tim.**
