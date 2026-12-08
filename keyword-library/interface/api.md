# Keyword Test Interface Layer: API

| Atribut | Nilai |
|---|---|
| Layer | Test Interface Layer (simple / low-level keyword) |
| Antarmuka | HTTP/REST (tanpa spesifikasi API resmi; endpoint dari observasi DevTools) |
| Implementasi | `automation/resources/interface/api.resource` (Robot Framework + RequestsLibrary) |
| Referensi | ISO/IEC/IEEE 29119-5:2024 Cl.7.3.2 (Test Interface Layer); Annex A; Tabel F.1 |
| Pemilik | Ghatfani (Test Automation Expert, D.4) |
| Status | DRAF v0.1 |

## 1. Prinsip Desain
- **Navigation** = mengirim request. **Verification** = memeriksa respons terakhir. Tidak dicampur dalam satu keyword.
- Respons terakhir disimpan sebagai `${LAST_RESPONSE}` pada lingkup test, sehingga antar test terisolasi.
- `Send API Request` tidak menggagalkan test untuk status non-2xx; penilaian hanya oleh keyword Verification.
- Keselamatan SUT produksi: method yang mengubah data ditolak kecuali `ALLOW_WRITE=True`; jeda `${API_THROTTLE}` (1s) setelah setiap request; User-Agent teridentifikasi.

## 2. Daftar Keyword (format Tabel F.1)
| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| IK-API-01 | Create API Session | Navigation | `alias` (`sut`); `base_url` (`${BASE_URL}`) | Membuat sesi HTTP bernama dengan User-Agent teridentifikasi |
| IK-API-02 | Send API Request | Navigation | `method` (wajib); `path` (wajib); `alias` (`sut`); `params` (kosong); `body` (kosong, JSON); `headers` (kosong) | Mengirim request dan menyimpan respons. Method selain GET/HEAD/OPTIONS ditolak bila `ALLOW_WRITE` tidak aktif |
| IK-API-03 | Send GET Request | Navigation | `path` (wajib); `params` (kosong); `alias` (`sut`) | Pintasan request GET |
| IK-API-04 | End API Session | Navigation (housekeeping) | - | Menutup semua sesi HTTP |
| IK-API-05 | Verify Response Status Is | Verification | `expected` (wajib) | Memastikan kode status sama dengan yang diharapkan |
| IK-API-06 | Verify Response Header Contains | Verification | `header` (wajib); `expected` (wajib) | Memastikan header memuat teks yang diharapkan (nama header tak peka huruf besar-kecil) |
| IK-API-07 | Verify Response Body Contains | Verification | `expected` (wajib) | Memastikan body memuat teks yang diharapkan |
| IK-API-08 | Verify Response JSON Has Key | Verification | `key` (wajib) | Memastikan body JSON memuat kunci level atas (elemen pertama bila list) |
| IK-API-09 | Verify Response Time Is Below | Verification | `seconds` (wajib) | Memastikan waktu respons di bawah batas. Sanity check; performa resmi di D15 |
| IK-API-10 | Log Failed Response | Reporting | - | Mencatat status, header, dan 500 karakter pertama body saat test gagal |

Keyword internal (tidak dipakai di test case): `Ensure Request Is Allowed` (pengaman `ALLOW_WRITE`).

## 3. Perilaku & Kegagalan
| Keyword | Dasar (RequestsLibrary/BuiltIn) | Gagal bila |
|---|---|---|
| Create API Session | `Create Session` (verify TLS aktif) | URL tidak valid |
| Send API Request | `<METHOD> On Session`, `expected_status=anything` | Method tulis tanpa `ALLOW_WRITE`; kegagalan jaringan/timeout |
| Verify Response Status Is | `Should Be Equal As Integers` | Status berbeda |
| Verify Response Header Contains | `Evaluate` + `Should Contain` | Header tidak ada / tidak memuat teks |
| Verify Response Body Contains | `Should Contain` | Body tidak memuat teks |
| Verify Response JSON Has Key | `Evaluate json()` + `Dictionary Should Contain Key` | Body bukan JSON / list kosong / kunci tidak ada |
| Verify Response Time Is Below | `elapsed.total_seconds()` | Lebih lambat dari batas |

## 4. Keterlacakan
| Keyword | Dipakai oleh |
|---|---|
| IK-API-01..09 | `api-tests/robot/api_spike.robot` (D13); `api-tests/robot/api_dd.robot` (D14); KTC-API (Fiyado) `<ID>` |

## 5. Batasan
- Tidak ada keyword pembayaran dan tidak ada request ke endpoint chat (kuota AI pemilik) tanpa izin pemilik atau staging.
- Endpoint hanya yang tercatat dari observasi (`evidence/ghatfani/d03/sut-observation.md`, `unit-integration/integration/api_endpoints.csv`).

## 6. Riwayat Revisi
| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| 0.1 | 2026-12-05 | Draf awal, 10 keyword | ghatfani |
