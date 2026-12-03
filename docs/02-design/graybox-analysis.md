# D04 – Gray Box Analysis

## 1. Informasi Dokumen

| Keterangan | Informasi |
|---|---|
| Project | Testing & QA Kelompok 4 |
| SUT | Wave Projects Center.ID |
| Author | Fiyado Yudha Witama |
| Member Code | fy |
| Role | Domain Expert |
| Day | D04 |
| Activity | Gray Box Analysis |
| Status | Ready for Review |

## 2. Pendahuluan

Gray Box Analysis merupakan pendekatan pengujian perangkat lunak
yang menggabungkan observasi dari sisi pengguna dengan pengetahuan
terbatas mengenai mekanisme internal sistem.

Analisis dilakukan terhadap Wave Projects Center.ID menggunakan
Chrome Developer Tools untuk mengamati komunikasi jaringan,
HTTP Request, HTTP Response, endpoint API, struktur data JSON,
dan konsistensi informasi antara API dengan antarmuka pengguna.

## 3. Tujuan Analisis

1. Mengidentifikasi komunikasi antara frontend dan API.
2. Mengidentifikasi endpoint dan HTTP Method.
3. Menganalisis struktur data HTTP Response.
4. Memeriksa konsistensi data API dengan antarmuka pengguna.
5. Mengidentifikasi potensi risiko keamanan informasi.
6. Menyusun rekomendasi untuk pengujian berikutnya.

## 4. System Under Test (SUT)

- Nama: Wave Projects Center.ID
- URL: https://wave-projects-center-id.vercel.app/
- Platform: Web Application
- Hosting yang teramati: Vercel
- Browser: Google Chrome
- Tools: Chrome Developer Tools
- Network Filter: Fetch/XHR
- Keep Log: Enabled
- Disable Cache: Enabled
- Network Throttling: No Throttling

## 5. Ruang Lingkup Analisis

| No | Modul | Fokus Analisis |
|---|---|---|
| 1 | Homepage | Network activity |
| 2 | Packages | API request dan response |
| 3 | AI Consultation | Komunikasi API dan konsistensi jawaban |
| 4 | Checkout | Pengambilan data paket |
| 5 | Form Validation | Validasi input wajib |
| 6 | Login | Observasi halaman autentikasi |

## 6. Hasil Observasi Network

### 6.1 Homepage Network

| Parameter | Actual Result |
|---|---|
| Total Requests | 41 |
| Transferred | 1.7 MB |
| Resources | 2.2 MB |
| Finish Time | 1.98 seconds |
| DOMContentLoaded | 418 ms |
| HTTP Status yang terlihat | 200 OK |

Hasil tersebut merupakan pengukuran pada satu sesi observasi,
bukan hasil pengujian performa secara menyeluruh.

Evidence:
../../evidence/fy/d04/01-devtools-network.jpg

### 6.2 Package Network

| Request | Status | Type | Size | Time |
|---|---|---|---|---|
| portfolios | 200 | fetch | 1.1 kB | 2.72 s |
| packages | 200 | fetch | 1.4 kB | 2.31 s |
| settings | 200 | fetch | 2.2 kB | 2.72 s |
| packages (checkout) | 200 | fetch | 1.4 kB | 535 ms |

Evidence:
../../evidence/fy/d04/02-package-network.jpg

## 7. API Endpoint Analysis

| ID | Endpoint | Method | Status | Format |
|---|---|---|---|---|
| API-01 | /api/v1/packages | GET | 200 OK | JSON |
| API-02 | /api/v1/chat/send | POST | 200 OK | JSON |

Endpoint lainnya belum dikonfirmasi secara lengkap.

### 7.1 API Packages

- Endpoint: /api/v1/packages
- Method: GET
- Status Code: 200 OK
- Content-Type: application/json
- Server: Vercel
- Response Success: true
- Total Packages: 4
- Active Packages: 4

Evidence:
- ../../evidence/fy/d04/07-package-api-headers.jpg
- ../../evidence/fy/d04/08-package-api-response.jpg

### 7.2 Struktur Data API Packages

| Field | Data Type | Description |
|---|---|---|
| success | Boolean | Status keberhasilan respons |
| data | Array | Kumpulan data paket |
| id | Integer | Identitas paket |
| name | String | Nama paket |
| price | Integer | Harga paket |
| is_active | Integer | Status aktif paket |
| code | Array | Daftar rincian fitur |
| created_at | String | Waktu pembuatan |
| updated_at | String | Waktu pembaruan |
| tag | String | Kategori paket |
| desc | String | Deskripsi paket |
| popular | Integer | Indikator popularitas |
| estimated_days | Integer | Estimasi pengerjaan |
| features | Array | Daftar fitur paket |

### 7.3 Validasi Konsistensi API dan UI

| Package | API Price | UI Price | Result |
|---|---|---|---|
| Starter / Landing Page | 750000 | 750000 | Match |
| Professional Web | 2500000 | 2500000 | Match |
| E-Commerce / Toko Online | 3500000 | 3500000 | Match |
| Custom Enterprise App | 25000000 | 25000000 | Match |

Total Compared: 4
Total Match: 4
Price Consistency: 100%

Persentase tersebut hanya berlaku untuk empat harga paket
yang dibandingkan, bukan seluruh fungsi sistem.

## 8. AI Consultation Analysis

### 8.1 API Headers

- Endpoint: /api/v1/chat/send
- HTTP Method: POST
- HTTP Status: 200 OK
- Content-Type: application/json
- Server: Vercel
- X-Vercel-Cache: MISS

### 8.2 Network Activity

| Request | Status | Type | Size |
|---|---|---|---|
| send | 200 | fetch | 5.4 kB |
| stream | 200 | fetch | 1.7 kB |
| save | 200 | fetch | 0.1 kB |

Total Requests: 3
Transferred: 7.3 kB
Resources: 12.2 kB

Fungsi internal request stream dan save masih memerlukan
konfirmasi dari developer.

### 8.3 AI Test Input

Berapa biaya pembuatan website toko online?

### 8.4 AI Response Validation

| Parameter | AI Response | API Data | Result |
|---|---|---|---|
| Package | E-Commerce | E-Commerce | Match |
| Price | Rp3.500.000 | Rp3.500.000 | Match |
| Estimated Duration | 30 hari kerja | 30 hari | Need Confirmation |
| Revision | 3 kali | 3 kali | Match |
| Domain and Hosting | 1 tahun | 1 tahun | Match |

Jawaban AI secara umum sesuai dengan informasi paket.
Penggunaan istilah hari kerja masih perlu dikonfirmasi.

Evidence:
- ../../evidence/fy/d04/03-ai-request-response.jpg
- ../../evidence/fy/d04/09-ai-api-response.jpg
- ../../evidence/fy/d04/10-ai-api-headers.jpg

## 9. Checkout Analysis

Halaman checkout menampilkan formulir pemesanan dan
empat pilihan paket layanan.

Request packages mendapatkan HTTP Status 200 OK
dengan response time 535 ms pada sesi observasi.

Tidak dilakukan pemesanan atau pembayaran sungguhan.

Evidence:
../../evidence/fy/d04/04-checkout-network.jpg

## 10. Form Validation Analysis

Fokus pengamatan adalah validasi kolom wajib:

1. Nama lengkap.
2. Email.
3. Nomor WhatsApp.
4. Pilihan paket.
5. Tujuan proyek.

Status: Pending Evidence Review.

Pesan validasi aktual dan aktivitas jaringan perlu
dikonfirmasi berdasarkan screenshot yang telah dikumpulkan.

Evidence:
../../evidence/fy/d04/05-form-validation.jpg

## 11. Login Network Analysis

| Parameter | Actual Result |
|---|---|
| Login Page | Available |
| Email Field | Available |
| Password Field | Available |
| Password Visibility | Available |
| Login Button | Available |
| Visible Fetch/XHR Requests | 0 |
| Authentication Test | Not Executed |

Halaman login berhasil ditampilkan. Endpoint autentikasi,
HTTP Method, dan respons autentikasi belum dikonfirmasi.

Pengujian autentikasi memerlukan akun dummy yang diizinkan.

Evidence:
../../evidence/fy/d04/06-login-network.jpg

## 12. Initial Findings

| ID | Finding | Proposed Severity | Status |
|---|---|---|---|
| GB-F01 | Potential Information Disclosure pada respons AI | Medium | Need Validation |
| GB-F02 | Duplikasi isi field code dan features | Low | Need Clarification |
| GB-F03 | Kesalahan penulisan fitur Custom Enterprise App | Low | Need Review |
| GB-F04 | Ketidakjelasan satuan estimasi pengerjaan AI | Low | Need Clarification |

### 12.1 GB-F01 – Potential Information Disclosure

Respons API konsultasi AI memuat informasi sesi dan
instruksi internal AI.

Recommendation:
- Membatasi respons API sesuai kebutuhan frontend.
- Meninjau fungsi dan perlindungan informasi sesi.
- Menyamarkan informasi sensitif pada evidence.

Severity bersifat sementara dan memerlukan validasi QA Lead.
Belum terdapat bukti penyalahgunaan informasi tersebut.

### 12.2 GB-F02 – Duplicate Response Fields

Field code dan features memiliki isi yang sama
pada empat paket yang diamati.

Recommendation:
Konfirmasi kebutuhan kedua field kepada developer.

Temuan ini belum dikategorikan sebagai functional defect.

### 12.3 GB-F03 – Content Typographical Error

Ditemukan kesalahan penulisan pada fitur
Custom Enterprise App.

Actual:
- aransi
- petama

Expected:
- Garansi
- pertama

Recommendation:
Melakukan perbaikan konten paket layanan.

### 12.4 GB-F04 – Estimated Duration Consistency

AI menggunakan istilah 30 hari kerja, sedangkan API
menampilkan estimated_days dengan nilai 30.

Recommendation:
Mengonfirmasi satuan estimasi pengerjaan kepada
developer atau domain owner.

## 13. Recommended Testing

| ID | Test Area | Recommended Test | Priority |
|---|---|---|---|
| GB-T01 | Packages API | Validate response structure | High |
| GB-T02 | Packages API | Validate price consistency | High |
| GB-T03 | AI Consultation | Validate recommendation accuracy | High |
| GB-T04 | AI Consultation | Review sensitive response fields | High |
| GB-T05 | Checkout | Validate mandatory fields | High |
| GB-T06 | Login | Validate authorized authentication | High |
| GB-T07 | Packages API | Validate response time | Medium |
| GB-T08 | Content | Validate package descriptions | Low |

Prioritas pengujian merupakan usulan awal yang perlu
diselaraskan dengan Product Risk Register dan QA Lead.

## 14. Evidence Inventory

| No | Evidence File | Description |
|---|---|---|
| 01 | 01-devtools-network.jpg | Homepage network |
| 02 | 02-package-network.jpg | Package network |
| 03 | 03-ai-request-response.jpg | AI consultation |
| 04 | 04-checkout-network.jpg | Checkout network |
| 05 | 05-form-validation.jpg | Form validation |
| 06 | 06-login-network.jpg | Login network |
| 07 | 07-package-api-headers.jpg | Package API headers |
| 08 | 08-package-api-response.jpg | Package API response |
| 09 | 09-ai-api-response.jpg | Sanitized AI response |
| 10 | 10-ai-api-headers.jpg | AI API headers |

Evidence Directory: evidence/fy/d04/

## 15. Limitations

1. Source code backend belum dianalisis.
2. Struktur database internal belum dikonfirmasi.
3. Pengujian autentikasi belum dilakukan.
4. Transaksi pembayaran tidak dilakukan.
5. Hasil validasi formulir masih memerlukan review evidence.
6. Temuan keamanan belum melalui validasi lanjutan.
7. HTTP Status 200 tidak membuktikan seluruh fungsi
   bisnis berjalan dengan benar.
8. Pengamatan waktu respons belum merupakan load testing.

## 16. Conclusion

Gray Box Analysis berhasil mengidentifikasi komunikasi
jaringan pada Wave Projects Center.ID melalui Chrome
Developer Tools.

Dua endpoint API telah dikonfirmasi, yaitu
/api/v1/packages dan /api/v1/chat/send.

Empat harga paket pada API sesuai dengan tampilan checkout.
Jawaban konsultasi AI secara umum sesuai dengan informasi
paket yang tersedia.

Beberapa temuan awal dan rekomendasi pengujian telah
didokumentasikan untuk ditinjau bersama QA Lead.

Hasil analisis ini dapat digunakan sebagai dasar
penyusunan test scenario dan test case pada tahap
pengujian berikutnya.

## 17. Review Status

- Author: Fiyado Yudha Witama (fy)
- Role: Domain Expert
- Reviewer: QA Lead
- Review Status: Pending Review
- Document Status: Ready for Review