# Keyword Domain Layer: Route Contract (HTTP)

| Atribut | Nilai |
|---|---|
| Layer | Domain Layer (composite) |
| Implementasi | `automation/resources/domain/route_contract.resource` |
| Referensi | ISO/IEC/IEEE 29119-5:2024 Cl.7.2.8; Cl.5.4/6.4 (data-driven); Annex A; Tabel F.1 |
| Pemilik | Ghatfani (D.4); validasi domain: Fiyado (D.2) |
| Status | DRAF v0.1 |

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| DK-RTC-01 | Verify Route Contract | Composite (kirim + verifikasi) | `method` (wajib), `path` (wajib), `expected_status` (wajib), `content_type` (kosong = tidak dicek), `max_seconds` (wajib) | Mengirim request ke rute, memeriksa status, tipe konten, dan waktu respons |
| DK-RTC-02 | Verify JSON Endpoint Contract | Composite (kirim + verifikasi) | `path` (wajib), `expected_status` (wajib), `required_key` (kosong = tidak dicek) | GET ke endpoint JSON, memeriksa status, tipe JSON, dan kunci wajib |

## Komposisi
| Keyword | Disusun dari (Interface) |
|---|---|
| DK-RTC-01 | Send API Request, Verify Response Status Is, Verify Response Header Contains, Verify Response Time Is Below |
| DK-RTC-02 | Send GET Request, Verify Response Status Is, Verify Response Header Contains, Verify Response JSON Has Key |

## Catatan Desain
- Pengecualian dari pemisahan Navigation/Verification: template data-driven membutuhkan satu keyword per baris data. Keputusan ini dinyatakan di klaim tailored conformance.
- Data: `test-data/api_routes.csv` dan `test-data/api_json_endpoints.csv`, dipisah dari prosedur.
- Hanya method aman (GET/HEAD); pengaman `ALLOW_WRITE` pada Interface Layer.

## Riwayat Revisi
| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| 0.1 | 2026-12-05 | Draf awal | ghatfani |
