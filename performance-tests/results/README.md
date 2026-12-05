# Hasil Uji Performa (D15)

| File | Sumber | Catatan |
|---|---|---|
| `selftest-baseline-summary.json` | **Stand-in lokal** (`python -m http.server`), bukan SUT | 1 VU, 5 iterasi (7 HTTP req); `p(95)=64.83ms`, `http_req_failed=0.00%`. Mengukur laptop lokal, bukan Wave Projects |
| `selftest-load-summary.json` | **Stand-in lokal** (`python -m http.server`), bukan SUT | Up to 5 VU (`RAMP=10s`, `HOLD=30s`), 141 iterasi (203 HTTP req); `p(95)=8.29ms`, `http_req_failed=0.00%`. Mengukur laptop lokal, bukan Wave Projects |
| `selftest-stress-summary.json` | **Stand-in lokal** (`python -m http.server`), bukan SUT | Up to 10 VU (`STEP=15s`), 304 iterasi (464 HTTP req); `p(95)=7.55ms`, `http_req_failed=0.00%`. Mengukur laptop lokal, bukan Wave Projects |
| `selftest-spike-summary.json` | **Stand-in lokal** (`python -m http.server`), bukan SUT | Spike ke 10 VU, 344 iterasi (515 HTTP req); `p(95)=7.86ms`, `http_req_failed=0.00%`. Mengukur laptop lokal, bukan Wave Projects |
| `sut-*-summary.json` | SUT (hanya bila ada izin tertulis pemilik) | Belum ada (izin tertulis pemilik masih terbuka; belum dijalankan ke Wave Projects) |

Versi k6: `k6.exe v2.4.0 (commit/dd9395906d, go1.26.11, windows/amd64)`. Perintah yang dipakai tercatat di `evidence/ghatfani/d15/`.
