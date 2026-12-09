# Analisis Hasil Performance Testing (D15)

## 1. Tujuan

Analisis ini membandingkan hasil Load Testing dan Spike Testing menggunakan
k6 untuk mengamati response time, request rate, keberhasilan request, dan
perilaku sistem pada tingkat virtual users yang berbeda.

## 2. Ruang Lingkup dan Batasan

Pengujian yang dianalisis menggunakan local stand-in
(`python -m http.server`), bukan aplikasi Wave Projects sebagai System Under Test
(SUT).

Dengan demikian, hasil hanya menggambarkan respons lingkungan lokal saat
pengujian dilakukan. Hasil tidak dapat digunakan untuk menyimpulkan kapasitas,
stabilitas, atau performa produksi Wave Projects.

Pengujian langsung ke SUT belum dilakukan karena izin tertulis pemilik belum
tersedia. Safety guard pada konfigurasi k6 tetap dipertahankan.

## 3. Konfigurasi Pengujian

| Parameter | Load Test | Spike Test |
|---|---|---|
| Tool | k6 | k6 |
| Maksimum VUs | 5 | 10 |
| Durasi skenario aktual | 50 detik | 2 menit 30 detik |
| Ramp awal | 10 detik | 30 detik menuju 1 VU |
| Fase beban | 30 detik pada 5 VUs | 30 detik pada 10 VUs |
| Penurunan beban | Ramp turun 10 detik | Turun ke 1 VU selama 10 detik |
| Fase pemulihan | Tidak ada fase khusus | 1 menit pada 1 VU |
| Target | Local stand-in | Local stand-in |

Catatan: konfigurasi aktual mengacu pada evidence eksekusi D15.
Nilai default pada script dapat berbeda dari environment variable saat eksekusi.

## 4. Ringkasan Hasil

| Metrik | Load Test | Spike Test |
|---|---:|---:|
| Maksimum VUs | 5 | 10 |
| HTTP Requests | 203 | 515 |
| Iterations | 141 | 344 |
| Average Response Time | 4.45 ms | 4.60 ms |
| Median Response Time | 3.89 ms | 4.29 ms |
| P90 Response Time | 6.90 ms | 6.96 ms |
| P95 Response Time | 8.29 ms | 7.86 ms |
| Maximum Response Time | 30.11 ms | 14.20 ms |
| HTTP Request Rate | 3.97 req/s | 3.41 req/s |
| HTTP Request Failed | 0% | 0% |
| Checks Succeeded | 100% | 100% |

Sumber:
- `evidence/ghatfani/d15/load-run.txt`
- `evidence/ghatfani/d15/spike-run.txt`
- `performance-tests/results/selftest-load-summary.json`
- `performance-tests/results/selftest-spike-summary.json`

## 5. Analisis Load Testing

Load test dijalankan dengan maksimum 5 virtual users dan menghasilkan
203 HTTP requests serta 141 iterations.

P95 response time tercatat sebesar 8.29 ms, sedangkan rata-rata response
time sebesar 4.45 ms. Tidak ditemukan HTTP request yang gagal dan seluruh
141 checks berhasil.

Hasil ini menunjukkan local stand-in memberikan respons yang relatif
konsisten selama skenario load test berlangsung. Namun, hasil tersebut
tidak merepresentasikan kemampuan aplikasi Wave Projects.

## 6. Analisis Spike Testing

Spike test menaikkan beban hingga maksimum 10 virtual users, kemudian
menurunkannya kembali menjadi 1 virtual user untuk fase pemulihan.

Pengujian menghasilkan 515 HTTP requests dan 344 iterations.
P95 response time tercatat sebesar 7.86 ms, dengan rata-rata 4.60 ms.
HTTP request failure tercatat 0% dan seluruh checks berhasil.

Hasil tersebut menunjukkan tidak ada kegagalan request yang tercatat pada
local stand-in selama skenario spike. Akan tetapi, data agregat ini belum
cukup untuk membuktikan kemampuan pemulihan SUT sebenarnya.

## 7. Perbandingan dan Interpretasi

P95 pada spike test sebesar 7.86 ms, sedikit lebih rendah dibandingkan
load test sebesar 8.29 ms. Rata-rata response time pada kedua pengujian
juga relatif berdekatan.

Request rate load test sebesar 3.97 req/s, sedangkan spike test sebesar
3.41 req/s. Perbedaan ini tidak boleh langsung diartikan sebagai penurunan
performa karena kedua skenario memiliki pola beban, durasi, dan jumlah VUs
yang berbeda.

Kedua pengujian mencatat 0% HTTP request failure dan 100% checks berhasil.

Grafik perbandingan:
- `evidence/fitrah/d15/p95-comparison.png`
- `evidence/fitrah/d15/request-rate-comparison.png`

## 8. Evaluasi Threshold

Threshold yang dikonfigurasi pada pengujian:
- Load: `http_req_duration` P95 < 2000 ms.
- Load: `http_req_failed` < 1%.
- Spike: `http_req_duration` P95 < 2000 ms.
- Spike: `http_req_failed` < 5%.

Berdasarkan nilai ringkasan terminal, kedua skenario memiliki P95 di bawah
2000 ms dan request failure sebesar 0%.

Catatan integritas data: pada file JSON summary, properti `thresholds`
menampilkan nilai boolean `false` meskipun nilai metrik yang tercatat
memenuhi ambang. Karena terdapat ketidaksesuaian antara status threshold
dalam JSON dan ringkasan terminal, status threshold tidak dinyatakan
sebagai PASS final sebelum hasil tersebut diverifikasi ulang.

## 9. Keterbatasan

1. Pengujian menggunakan local stand-in, bukan SUT Wave Projects.
2. Lingkungan lokal dipengaruhi oleh kemampuan perangkat yang menjalankan
   pengujian.
3. Belum tersedia hasil pengujian SUT karena izin tertulis pemilik belum ada.
4. Data agregat tidak menyediakan time-series untuk menganalisis perubahan
   response time sepanjang fase spike dan pemulihan.
5. Perbandingan load dan spike tidak sepenuhnya setara karena pola beban
   dan jumlah VUs berbeda.
6. Terdapat ketidaksesuaian status threshold pada JSON summary yang perlu
   diverifikasi.

## 10. Kesimpulan

Pada local stand-in, load test dan spike test mencatat P95 response time
masing-masing sebesar 8.29 ms dan 7.86 ms. Kedua pengujian mencatat
0% HTTP request failure serta 100% checks berhasil.

Hasil ini dapat digunakan sebagai baseline teknis pengujian lokal dan
bahan evaluasi skenario performance testing. Hasil belum dapat digunakan
untuk menyatakan performa atau kapasitas produksi Wave Projects.

Pengujian terhadap SUT hanya dapat dilanjutkan setelah izin tertulis
pemilik tersedia dan target pengujian disepakati.

