# Manual Security Testing: Input Validation

## 1. Informasi Pengujian

| Item | Detail |
|---|---|
| Project | Testing QA Kelompok 4 |
| Day | D16 |
| Project ID | P14 |
| Tester | Fitrah |
| SUT | Wave Projects Center.ID |
| Test Type | Manual Security Testing |
| Test Scope | XSS, SQL Injection, Security Headers, Cookie, JWT |
| Target Environment | Local isolated sandbox |
| Reference URL | http://127.0.0.1:3000 |
| Execution Status | NOT RUN - Sandbox unavailable |

## 2. Tujuan

Melakukan perancangan pengujian keamanan manual untuk mengidentifikasi potensi kelemahan validasi input, penanganan data pengguna, konfigurasi HTTP security headers, serta mekanisme cookie dan JWT pada Wave Projects Center.ID.

Pengujian diarahkan pada lingkungan lokal yang terisolasi dan telah memperoleh izin.

## 3. Ruang Lingkup

Fitur dan endpoint yang menjadi referensi berdasarkan observasi pasif D03:

| Fitur | Path / Endpoint | Area Pengujian |
|---|---|---|
| AI Chat | /chat | XSS, input validation |
| Chat API | POST /api/v1/chat/send | XSS, SQL Injection |
| Checkout | /checkout | XSS, input validation |
| Checkout API | POST /api/v1/orders/checkout | SQL Injection, input validation |
| Login | /login | Cookie, JWT |
| Halaman publik | / | Security Headers |

Catatan:
- Endpoint di atas berasal dari observasi D03, bukan hasil pengujian keamanan.
- Mekanisme autentikasi dan penggunaan JWT harus diverifikasi terlebih dahulu.
- Pengujian aktif hanya dilakukan pada sandbox lokal yang diizinkan.
- Tidak melakukan pembayaran nyata atau mengirim data pelanggan sungguhan.

## 4. Referensi Keamanan

| Referensi | Relevansi |
|---|---|
| OWASP Top 10 A03:2021 - Injection | SQL Injection dan injeksi input |
| OWASP Top 10 A05:2021 - Security Misconfiguration | Security Headers dan konfigurasi cookie |
| OWASP Top 10 A07:2021 - Identification and Authentication Failures | Cookie dan JWT |
| OWASP Cross Site Scripting Prevention Cheat Sheet | Pencegahan XSS |
| OWASP SQL Injection Prevention Cheat Sheet | Pencegahan SQL Injection |
| OWASP Session Management Cheat Sheet | Pengelolaan cookie dan session |
| OWASP JSON Web Token Cheat Sheet | Validasi JWT |

## 5. Preconditions

1. Sandbox Wave Projects Center.ID tersedia dan berjalan secara lokal.
2. Penguji memperoleh izin untuk melakukan pengujian.
3. Browser dan developer tools tersedia.
4. Data pengujian bersifat dummy.
5. Tidak menggunakan akun atau data pelanggan sungguhan.
6. Bukti pengujian tidak boleh memuat password, token, cookie, atau secret dalam bentuk asli.

## 6. Test Cases

### 6.1 XSS Testing

**ID:** FG-SEC-01

**Tujuan:** Memastikan input pengguna tidak dieksekusi sebagai HTML atau JavaScript ketika ditampilkan kembali oleh aplikasi.

| Item | Detail |
|---|---|
| Target | /chat dan /checkout |
| Input | Field pesan AI Chat dan field teks checkout |
| Teknik | Reflected dan stored XSS assessment |
| Priority | High |

**Langkah Pengujian:**

1. Buka halaman AI Chat pada sandbox lokal.
2. Masukkan teks pengujian berikut:

   `<script>alert('XSS-TEST')</script>`

3. Kirim input menggunakan fungsi aplikasi.
4. Amati respons dan tampilan pesan.
5. Periksa apakah input ditampilkan sebagai teks biasa atau dieksekusi.
6. Ulangi pemeriksaan pada field teks checkout menggunakan data dummy.
7. Periksa apakah input tersimpan atau ditampilkan kembali dalam konteks HTML.

**Expected Result:**
- Input ditampilkan sebagai teks yang aman.
- Browser tidak mengeksekusi JavaScript dari input pengguna.
- Output di-escape sesuai konteks HTML.
- Tidak ditemukan eksekusi script yang berasal dari input pengguna.

**Actual Result:** Belum diuji.

**Status:** NOT RUN.

### 6.2 SQL Injection Testing

**ID:** FG-SEC-02

**Tujuan:** Memastikan input pengguna tidak dapat mengubah struktur query database.

| Item | Detail |
|---|---|
| Target | POST /api/v1/chat/send dan POST /api/v1/orders/checkout |
| Teknik | Input boundary dan SQL metacharacter testing |
| Priority | High |

**Langkah Pengujian:**

1. Gunakan sandbox lokal dengan database pengujian.
2. Siapkan request normal sebagai baseline.
3. Masukkan karakter petik tunggal (`'`) pada field teks yang relevan.
4. Ulangi dengan karakter petik ganda (`"`).
5. Uji string non-destruktif berikut pada field teks:

   `test' OR '1'='1`

6. Kirim request melalui antarmuka aplikasi atau API yang telah diidentifikasi.
7. Amati HTTP status, response body, dan log aplikasi.
8. Pastikan tidak ada akses data yang tidak semestinya atau perubahan struktur query.

**Expected Result:**
- Input diproses sebagai data, bukan bagian dari perintah SQL.
- Tidak muncul SQL error atau database stack trace.
- Tidak terjadi bypass validasi atau pengungkapan data.
- Query menggunakan parameterisasi atau mekanisme aman yang setara.

**Actual Result:** Belum diuji.

**Status:** NOT RUN.

### 6.3 HTTP Security Headers Testing

**ID:** FG-SEC-03

**Tujuan:** Memeriksa keberadaan dan konfigurasi HTTP security headers.

| Item | Detail |
|---|---|
| Target | Halaman publik dan endpoint aplikasi |
| Teknik | Inspect HTTP response headers |
| Priority | Medium |

**Langkah Pengujian:**

1. Akses halaman utama Wave melalui sandbox lokal.
2. Buka Developer Tools.
3. Pilih tab Network.
4. Periksa HTTP response headers pada dokumen utama.
5. Catat keberadaan header berikut.

| Header | Expected Configuration |
|---|---|
| Content-Security-Policy | Kebijakan sumber konten yang membatasi resource |
| Strict-Transport-Security | Aktif pada lingkungan HTTPS yang sesuai |
| X-Content-Type-Options | nosniff |
| Referrer-Policy | Kebijakan referrer yang membatasi kebocoran informasi |
| Permissions-Policy | Membatasi fitur browser yang tidak diperlukan |
| X-Frame-Options | DENY atau SAMEORIGIN jika tidak menggunakan CSP frame-ancestors sebagai kontrol utama |

6. Simpan hasil pemeriksaan tanpa informasi sensitif.

**Expected Result:**
- Header keamanan dikonfigurasi sesuai kebutuhan aplikasi.
- Tidak terdapat kebijakan yang terlalu permisif tanpa alasan.
- HSTS dievaluasi pada HTTPS, bukan disimpulkan dari HTTP localhost.

**Actual Result:** Belum diuji.

**Status:** NOT RUN.

### 6.4 Cookie Security Testing

**ID:** FG-SEC-04

**Tujuan:** Memastikan cookie autentikasi atau session memiliki atribut keamanan yang sesuai.

| Item | Detail |
|---|---|
| Target | /login dan response autentikasi |
| Teknik | Inspect Set-Cookie attributes |
| Priority | High |

**Langkah Pengujian:**

1. Pastikan aplikasi menyediakan mekanisme login pada sandbox.
2. Gunakan akun pengujian yang telah diotorisasi.
3. Lakukan autentikasi secara normal.
4. Periksa response header Set-Cookie pada Developer Tools.
5. Catat atribut cookie tanpa menyalin nilai cookie.
6. Evaluasi atribut berikut.

| Attribute | Expected Result |
|---|---|
| HttpOnly | Aktif untuk cookie session yang tidak perlu diakses JavaScript |
| Secure | Aktif pada koneksi HTTPS |
| SameSite | Strict atau Lax sesuai kebutuhan alur aplikasi |
| Path | Dibatasi sesuai kebutuhan |
| Expires / Max-Age | Masa berlaku sesuai kebijakan session |

**Expected Result:**
- Cookie autentikasi memiliki atribut keamanan yang sesuai.
- Cookie sensitif tidak dapat diakses JavaScript jika menggunakan HttpOnly.
- Cookie hanya dikirim melalui HTTPS jika menggunakan Secure.
- Kebijakan SameSite sesuai kebutuhan aplikasi.

**Actual Result:** Belum diuji.

**Status:** NOT RUN.

### 6.5 JWT Validation Testing

**ID:** FG-SEC-05

**Tujuan:** Memastikan token JWT, apabila digunakan aplikasi, divalidasi secara benar.

| Item | Detail |
|---|---|
| Target | Mekanisme autentikasi /login |
| Teknik | Token validation assessment |
| Priority | High |

**Langkah Pengujian:**

1. Identifikasi apakah aplikasi benar-benar menggunakan JWT.
2. Identifikasi lokasi penyimpanan token tanpa menyalin nilai token ke evidence.
3. Jika JWT tersedia, periksa struktur header dan payload menggunakan data pengujian.
4. Periksa apakah token memiliki expiration claim (`exp`) sesuai kebijakan.
5. Pada sandbox, uji request dengan token yang tidak valid atau telah kedaluwarsa.
6. Amati apakah server menolak request yang membutuhkan autentikasi.
7. Pastikan perubahan payload token tanpa signature valid tidak diterima.
8. Periksa apakah algoritma dan validasi signature ditentukan secara aman oleh server.

**Expected Result:**
- Token yang tidak valid atau kedaluwarsa ditolak.
- Signature diverifikasi oleh server.
- Algoritma tidak dapat diturunkan atau diubah secara tidak aman oleh input token.
- Claim yang diwajibkan diverifikasi sesuai implementasi.
- Tidak ada akses tanpa autentikasi yang valid.

**Actual Result:** Belum diuji. Penggunaan JWT belum diverifikasi.

**Status:** NOT RUN - Implementation Pending Verification.

## 7. Ringkasan Test Case

| Test ID | Area | Priority | Status |
|---|---|---|---|
| FG-SEC-01 | XSS | High | NOT RUN |
| FG-SEC-02 | SQL Injection | High | NOT RUN |
| FG-SEC-03 | Security Headers | Medium | NOT RUN |
| FG-SEC-04 | Cookie Security | High | NOT RUN |
| FG-SEC-05 | JWT Validation | High | NOT RUN |

## 8. Batasan dan Risiko

1. Sandbox Wave belum tersedia pada lingkungan kerja lokal saat dokumen ini disusun.
2. Pengujian aktif belum dapat dilaksanakan.
3. Observasi endpoint D03 hanya digunakan sebagai referensi awal.
4. Penggunaan cookie dan JWT masih perlu dikonfirmasi melalui pemeriksaan implementasi.
5. Hasil OWASP ZAP D16 milik anggota lain menggunakan OWASP Juice Shop, bukan Wave Projects Center.ID.
6. Dependency audit milik anggota lain tidak dianggap sebagai hasil audit dependency aplikasi Wave.
7. Tidak ada pengujian aktif terhadap URL produksi tanpa izin tertulis.
8. Tidak ada bukti kerentanan yang dinyatakan ditemukan sebelum pengujian benar-benar dilakukan.

## 9. Evidence

Evidence pengujian direncanakan disimpan pada:

`evidence/fitrah/d16/`

Bukti yang dapat dikumpulkan setelah sandbox tersedia:
- Screenshot pengujian XSS.
- Screenshot hasil pengujian SQL Injection.
- Screenshot HTTP security headers.
- Screenshot atribut cookie dengan nilai sensitif disamarkan.
- Screenshot validasi JWT dengan token dan secret disamarkan.
- Catatan hasil eksekusi dan status setiap test case.

## 10. Kesimpulan

Dokumen ini mendefinisikan rancangan manual security testing untuk Wave Projects Center.ID pada D16 dengan cakupan XSS, SQL Injection, HTTP Security Headers, Cookie Security, dan JWT Validation.

Seluruh test case masih berstatus NOT RUN karena lingkungan sandbox Wave belum tersedia pada workstation penguji. Hasil pengujian keamanan hanya dapat ditetapkan setelah pengujian dilaksanakan pada lingkungan yang diizinkan dan evidence pendukung dikumpulkan.
