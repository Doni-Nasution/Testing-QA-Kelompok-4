# Keyword Library

## 1. Identitas Dokumen

| Atribut | Keterangan |
|---|---|
| Nama Dokumen | Keyword Library |
| Hari / Pertemuan | D19 / P16 |
| Penyusun | Fitrah |
| Referensi | ISO/IEC/IEEE 29119-5:2024, Cl.7.2.8, Cl.7.3.2, Annex A, Tabel F.1 |
| Sumber | `keyword-library/domain/` dan `keyword-library/interface/` |
| Implementasi | `automation/resources/domain/` dan `automation/resources/interface/` |
| Status | Konsolidasi dokumentasi dan pemeriksaan implementasi |

## 2. Tujuan

Dokumen ini menggabungkan daftar keyword Domain Layer dan Test Interface Layer ke dalam satu katalog.

Keyword dibagi berdasarkan tanggung jawab:
- **Navigation:** melakukan aksi terhadap SUT.
- **Verification:** memeriksa hasil atau kondisi SUT.
- **Reporting:** mencatat hasil dan bukti pengujian.
- **Composite:** menggabungkan beberapa keyword untuk menjalankan alur pengujian domain.

Format tabel mengikuti struktur Tabel F.1 pada dokumen sumber: ID, Keyword, Tipe, Parameter (default), dan Deskripsi.

## 3. Domain Layer

### 3.1 Authentication

Sumber: `automation/resources/domain/auth.resource`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| DK-AUTH-01 | Open Login Page | Navigation | `login_url` (wajib) | Membuka halaman autentikasi pengguna. |
| DK-AUTH-02 | Enter Login Credentials | Navigation | `email_locator`, `password_locator`, `email`, `password` (semua wajib) | Mengisi email dan password tanpa melakukan submit. |
| DK-AUTH-03 | Submit Login | Navigation | `submit_locator` (wajib); `allow_auth` (`FALSE`) | Mengirim formulir login hanya jika izin autentikasi diberikan. |
| DK-AUTH-04 | Verify Login Page Is Displayed | Verification | `expected_url`, `email_locator`, `password_locator`, `submit_locator` (semua wajib) | Memastikan URL dan komponen halaman login tersedia. |
| DK-AUTH-05 | Verify Login Is Successful | Verification | `expected_url`, `portal_locator` (wajib) | Memastikan halaman portal dan indikator autentikasi tersedia. |
| DK-AUTH-06 | Verify Login Is Rejected | Verification | `login_url`, `error_locator`, `expected_message` (wajib) | Memastikan halaman login dan pesan penolakan ditampilkan. |

Catatan:
- Keyword Authentication telah tersedia dalam resource, tetapi belum memiliki dokumen Markdown per-layer tersendiri.
- `Submit Login` memiliki pengaman `allow_auth=${FALSE}`. Pengiriman login memerlukan izin eksplisit.
- Pemilik implementasi: Fiyado Yudha Witama (FY).

### 3.2 Consultation

Sumber: `keyword-library/domain/consultation.md`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| DK-CON-01 | Open Consultation Chat | Navigation | `entry` (`nav`; opsi `nav` / `cta`) | Membuka halaman AI chat melalui menu navigasi atau tombol konsultasi. |
| DK-CON-02 | Enter Consultation Message | Navigation | `message` (wajib) | Mengetik pesan pada kolom chat tanpa mengirim. |
| DK-CON-03 | Send Consultation Message | Navigation | `message` (wajib) | Mengetik dan mengirim pesan; membutuhkan izin atau staging karena menggunakan kuota AI. |
| DK-CON-04 | Verify Consultation Page Is Displayed | Verification | `timeout` (`30s`) | Memastikan URL memuat `/chat` dan kolom input terlihat. |
| DK-CON-05 | Verify Consultation Message Is Entered | Verification | `expected_message` (wajib) | Memastikan kolom chat berisi teks yang diketik. |
| DK-CON-06 | Verify Consultation Response Is Displayed | Verification | `timeout` (`30s`); `min_length` (`1`) | Memastikan area respons AI berisi teks tanpa membandingkan isi secara persis. |

Status implementasi: Belum ditemukan definisi keyword domain Consultation dalam resource yang diperiksa.

Catatan keamanan: Pengiriman pesan yang menggunakan kuota AI pemilik tidak boleh dilakukan di produksi tanpa izin atau staging.

### 3.3 Order

Sumber: `keyword-library/domain/order.md`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| DK-ORD-01 | Open Service Packages Section | Navigation | - | Menuju bagian layanan melalui tautan atau tombol layanan di beranda. |
| DK-ORD-02 | Open Order Page | Navigation | - | Membuka halaman pemesanan melalui menu Pesan. |
| DK-ORD-03 | Fill Order Form | Navigation | `nama`, `email`, `whatsapp` (wajib); `paket` (`Starter / Landing Page`) | Mengisi field formulir pemesanan. |
| DK-ORD-04 | Submit Order | Navigation | - | Mengirim pemesanan; hanya untuk staging atau sandbox dengan izin. |
| DK-ORD-05 | Verify Service Packages Section Is Displayed | Verification | - | Memastikan URL memuat anchor `#features` dan bagian layanan terlihat. |
| DK-ORD-06 | Verify Order Page Is Displayed | Verification | `timeout` (`30s`) | Memastikan URL memuat `/checkout` dan formulir pemesanan terlihat. |
| DK-ORD-07 | Verify Order Field Has Value | Verification | `field` (wajib); `expected` (wajib) | Memastikan field nama, email, atau WhatsApp berisi nilai yang diharapkan. |
| DK-ORD-08 | Verify Order Validation Message Is Displayed | Verification | `expected_message` (wajib) | Memeriksa validasi sisi klien untuk input tidak valid. |

Status implementasi: Belum ditemukan definisi keyword domain Order dalam resource yang diperiksa.

Catatan keamanan:
- `Submit Order` tidak boleh dijalankan pada SUT produksi karena dapat memicu transaksi atau pembayaran.
- Pembayaran Midtrans berada di luar cakupan eksekusi produksi.
- Validasi formulir menggunakan mekanisme HTML5 native.

### 3.4 Route Contract

Sumber: `keyword-library/domain/route-contract.md`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| DK-RTC-01 | Verify Route Contract | Composite | `method`, `path`, `expected_status`, `content_type`, `max_seconds` (wajib) | Mengirim request ke rute dan memeriksa status, tipe konten jika diisi, serta waktu respons. |
| DK-RTC-02 | Verify JSON Endpoint Contract | Composite | `path`, `expected_status`, `required_key` (wajib) | Mengirim GET ke endpoint JSON dan memeriksa status, tipe konten JSON, serta key wajib jika diisi. |

Status implementasi: Tersedia dalam `automation/resources/domain/route_contract.resource`.

Catatan:
- Kedua keyword menggabungkan aksi request dan verifikasi untuk kebutuhan data-driven testing.
- Method yang mengubah data tetap dilindungi oleh `ALLOW_WRITE`.
- Pengecualian pemisahan Navigation dan Verification dicatat dalam dokumen tailored conformance.

## 4. Test Interface Layer

### 4.1 Web

Sumber: `keyword-library/interface/web.md`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| IK-WEB-01 | Open Page | Navigation | `url` (`${BASE_URL}`); `browser` (`chromium`); `headless` (`${HEADLESS}`) | Membuka halaman dalam context baru dengan viewport 1280x720. |
| IK-WEB-02 | Input Text Into Field | Navigation | `locator`, `text` (wajib) | Mengosongkan lalu mengisi field tanpa melakukan submit. |
| IK-WEB-03 | Click Element | Navigation | `locator` (wajib) | Mengklik elemen berdasarkan locator. |
| IK-WEB-04 | Wait For Element | Navigation (sinkronisasi) | `locator` (wajib); `state` (`visible`); `timeout` (`${TIMEOUT}`) | Menunggu elemen mencapai state tertentu. |
| IK-WEB-05 | Verify URL Contains | Verification | `expected` (wajib) | Memastikan URL saat ini memuat teks yang diharapkan. |
| IK-WEB-06 | Verify Field Has Value | Verification | `locator`, `expected` (wajib) | Memastikan nilai field sama dengan nilai yang diharapkan. |
| IK-WEB-07 | Verify Element Is Visible | Verification | `locator` (wajib); `timeout` (`${TIMEOUT}`) | Memastikan elemen terlihat. |
| IK-WEB-08 | Verify Element Text Contains | Verification | `locator`, `expected` (wajib) | Memastikan teks elemen memuat potongan teks yang diharapkan. |
| IK-WEB-09 | Verify Element Text Is Not Empty | Verification | `locator` (wajib); `timeout` (`${TIMEOUT}`) | Memastikan elemen terlihat dan teksnya tidak kosong. |
| IK-WEB-10 | Close Page Context | Navigation (housekeeping) | - | Menutup context aktif untuk mengisolasi test berikutnya. |
| IK-WEB-11 | End Test Session | Navigation (housekeeping) | - | Menutup seluruh browser pada Suite Teardown. |

Status implementasi: Seluruh 11 keyword tersedia dalam `automation/resources/interface/web.resource`.

### 4.2 API

Sumber: `keyword-library/interface/api.md`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| IK-API-01 | Create API Session | Navigation | `alias` (`sut`); `base_url` (`${BASE_URL}`) | Membuat sesi HTTP dengan User-Agent teridentifikasi dan verifikasi TLS aktif. |
| IK-API-02 | Send API Request | Navigation | `method`, `path` (wajib); `alias` (`sut`); `params`, `body`, `headers` (kosong) | Mengirim request HTTP dan menyimpan respons terakhir. |
| IK-API-03 | Send GET Request | Navigation | `path` (wajib); `params` (kosong); `alias` (`sut`) | Mengirim request GET. |
| IK-API-04 | End API Session | Navigation (housekeeping) | - | Menutup seluruh sesi HTTP. |
| IK-API-05 | Verify Response Status Is | Verification | `expected` (wajib) | Memastikan kode status respons sama dengan nilai yang diharapkan. |
| IK-API-06 | Verify Response Header Contains | Verification | `header`, `expected` (wajib) | Memastikan header respons memuat teks yang diharapkan. |
| IK-API-07 | Verify Response Body Contains | Verification | `expected` (wajib) | Memastikan body respons memuat teks yang diharapkan. |
| IK-API-08 | Verify Response JSON Has Key | Verification | `key` (wajib) | Memastikan body JSON memuat key level atas. |
| IK-API-09 | Verify Response Time Is Below | Verification | `seconds` (wajib) | Memastikan waktu respons berada di bawah batas yang ditentukan. |
| IK-API-10 | Log Failed Response | Reporting | - | Mencatat status, header, dan 500 karakter pertama body ketika test gagal. |

Status implementasi: Seluruh 10 keyword publik tersedia dalam `automation/resources/interface/api.resource`.

Keyword internal yang tidak dimasukkan ke katalog publik:
- `Ensure Request Is Allowed`: memeriksa izin method HTTP melalui `ALLOW_WRITE` dan dipanggil otomatis oleh `Send API Request`.

Catatan keamanan:
- Method GET, HEAD, dan OPTIONS dikategorikan aman.
- Method yang mengubah data ditolak jika `ALLOW_WRITE` tidak aktif.
- Request diberi jeda sesuai `${API_THROTTLE}`.

### 4.3 Reporting

Sumber: `keyword-library/interface/reporting.md`.

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| IK-RPT-01 | Capture Failure Evidence | Reporting | - | Mengambil screenshot halaman penuh serta mencatat URL dan pesan kegagalan. |
| IK-RPT-02 | Finish Test With Evidence | Reporting | - | Menjalankan teardown standar, mengambil bukti jika test gagal, lalu menutup context. |

Status implementasi: Kedua keyword tersedia dalam `automation/resources/interface/reporting.resource`.

Catatan: Dokumen sumber sebelumnya mengklasifikasikan kedua keyword sebagai Navigation (housekeeping). Katalog ini menggunakan tipe Reporting sesuai dokumentasi implementasi resource.

## 5. Rekapitulasi Keyword

| Kelompok | Jumlah | Status |
|---|---:|---|
| Domain Authentication | 6 | Terimplementasi |
| Domain Consultation | 6 | Dokumentasi domain |
| Domain Order | 8 | Dokumentasi domain |
| Domain Route Contract | 2 | Terimplementasi |
| Interface Web | 11 | Terimplementasi |
| Interface API | 10 | Terimplementasi |
| Interface Reporting | 2 | Terimplementasi |
| **Total katalog** | **45** | |

Ringkasan implementasi:
- 31 keyword publik ditemukan dalam resource.
- 14 keyword Consultation dan Order belum ditemukan implementasinya.
- 1 keyword internal, `Ensure Request Is Allowed`, tidak dimasukkan ke katalog publik.

## 6. Pemeriksaan Kesesuaian Tabel F.1

Pemeriksaan dilakukan terhadap struktur tabel pada dokumen per-layer dan definisi keyword pada resource.

| Aspek | Hasil |
|---|---|
| ID keyword | Dipertahankan dari dokumen sumber |
| Nama keyword | Dicocokkan dengan definisi resource jika tersedia |
| Tipe keyword | Dikelompokkan menjadi Navigation, Verification, Reporting, atau Composite |
| Parameter | Disalin dari dokumentasi dan diperiksa terhadap `[Arguments]` |
| Deskripsi | Dirangkum dari dokumentasi dan implementasi |
| Annex A | Nama keyword menggunakan bentuk kata kerja imperatif |

Catatan temuan:
1. Authentication sudah diimplementasikan tetapi belum memiliki dokumen Markdown per-layer.
2. Consultation dan Order telah didokumentasikan, tetapi implementasi domain belum ditemukan pada resource yang diperiksa.
3. Dokumen Consultation dan Order masih menyebut beberapa keyword Web sebagai rencana D08, padahal keyword tersebut sudah tersedia.
4. Klasifikasi Reporting pada dokumen `reporting.md` perlu diselaraskan dengan implementasi `reporting.resource`.
5. Katalog ini merupakan konsolidasi berdasarkan dokumen dan resource repository. Kesesuaian akhir dengan standar resmi tetap memerlukan pemeriksaan terhadap naskah standar Tabel F.1.

## 7. Pemeriksaan Tabel F.4

Tabel F.4 berkaitan dengan dokumentasi Test Procedure yang terpisah dari dataset pengujian.

Hasil pemeriksaan repository:
- Dokumen KTC tersedia dalam `test-cases/keyword-test-cases/`.
- Dataset tersedia dalam `test-data/`.
- Direktori `test-cases/test-procedures/` beserta dokumen TP-001 dan seterusnya belum ditemukan pada repository saat pemeriksaan.

Status Tabel F.4: **Belum dapat dinyatakan terpenuhi.**

Tindak lanjut:
1. Konfirmasi daftar Test Procedure yang seharusnya tersedia berdasarkan KTC.
2. Buat atau lengkapi dokumen TP sesuai format yang ditentukan.
3. Pastikan dataset tetap terpisah dari prosedur.
4. Periksa keterlacakan TP terhadap KTC dan requirement.

## 8. Batasan Penggunaan

1. Pengujian pada SUT produksi dibatasi pada request baca seperti GET, HEAD, dan OPTIONS.
2. Login, pengiriman konsultasi AI, submit order, dan transaksi tidak boleh dijalankan tanpa izin eksplisit atau lingkungan staging/sandbox.
3. Respons AI diperiksa berdasarkan keberadaan dan struktur, bukan kecocokan isi secara persis.
4. Keyword yang baru terdokumentasi tidak boleh dianggap sudah terimplementasi sebelum definisinya tersedia dalam resource.
5. Keyword internal tidak digunakan langsung oleh test case.

## 9. Riwayat Revisi

| Versi | Tanggal | Perubahan | Penyusun |
|---|---|---|---|
| 1.0 | 2026-12-11 | Konsolidasi keyword Domain dan Test Interface Layer serta pemeriksaan Tabel F.1 dan F.4 | Fitrah |
