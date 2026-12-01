# Keyword Test Interface Layer: Web

| Atribut | Nilai |
|---|---|
| Layer | Test Interface Layer (simple / low-level keyword) |
| Antarmuka | Web UI (browser) |
| Implementasi | `automation/resources/interface/web.resource` (Robot Framework + Browser library / Playwright) |
| Referensi | ISO/IEC/IEEE 29119-5:2024 Cl.7.3.2 (Test Interface Layer); Annex A (penamaan imperatif); Tabel F.1 |
| Pemilik | Ghatfani (Test Automation Expert, D.4) |
| Status | DRAF v0.2, 2026-12-01 |

## 1. Prinsip Desain
- **Navigation** = aksi input terhadap SUT (buka, ketik, klik, tunggu). **Verification** = pengecekan output (URL, nilai field, keterlihatan, teks). Keduanya tidak dicampur dalam satu keyword.
- Keyword Interface **tidak memuat logika bisnis**. Logika bisnis ada di Domain Layer (`keyword-library/domain/`).
- Locator **tidak ditulis di test case**: dikirim sebagai parameter dari variabel di lapisan Domain.
- Aturan locator: utamakan atribut stabil (`href`, `placeholder`, `aria-label`, `data-testid`); hindari class acak; tambahkan `>> nth=0` bila cocok ke lebih dari satu elemen (strict mode).
- Nama keyword berbentuk kata kerja imperatif (Annex A), ditulis Title Case.

## 2. Daftar Keyword (format Tabel F.1)
| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| IK-WEB-01 | Open Page | Navigation | `url` (`${BASE_URL}`); `browser` (`chromium`); `headless` (`${HEADLESS}` = True) | Membuka halaman pada context baru (viewport 1280x720). Browser dibuat sekali lalu dipakai ulang antar pemanggilan |
| IK-WEB-02 | Input Text Into Field | Navigation | `locator` (wajib); `text` (wajib) | Mengosongkan lalu mengisi field. **Tidak mengirim/submit** |
| IK-WEB-03 | Click Element | Navigation | `locator` (wajib) | Mengklik elemen |
| IK-WEB-04 | Wait For Element | Navigation (sinkronisasi) | `locator` (wajib); `state` (`visible`; opsi `attached`/`visible`/`hidden`/`detached`); `timeout` (`${TIMEOUT}` = 30s) | Menunggu elemen mencapai state tertentu. Tidak menilai hasil bisnis |
| IK-WEB-05 | Verify URL Contains | Verification | `expected` (wajib) | Memastikan URL saat ini memuat teks yang diharapkan |
| IK-WEB-06 | Verify Field Has Value | Verification | `locator` (wajib); `expected` (wajib) | Memastikan nilai field sama persis dengan yang diharapkan |
| IK-WEB-07 | Verify Element Is Visible | Verification | `locator` (wajib); `timeout` (`${TIMEOUT}`) | Memastikan elemen terlihat |
| IK-WEB-08 | Verify Element Text Contains | Verification | `locator` (wajib); `expected` (wajib) | Memastikan teks elemen memuat potongan teks yang diharapkan |
| IK-WEB-09 | Verify Element Text Is Not Empty | Verification | `locator` (wajib); `timeout` (`${TIMEOUT}`) | Memastikan elemen terlihat dan teksnya tidak kosong |
| IK-WEB-10 | Close Page Context | Navigation (housekeeping) | - | Menutup context aktif agar test berikutnya terisolasi. Tidak gagal bila tidak ada context |
| IK-WEB-11 | End Test Session | Navigation (housekeeping) | - | Menutup semua browser; dipakai di Suite Teardown |

Catatan klasifikasi: `Wait For Element` diklasifikasikan Navigation (sinkronisasi) karena tidak menilai hasil bisnis, tetapi gagal bila timeout. Hal ini dicatat sebagai keputusan desain.

## 3. Detail Perilaku & Kegagalan
| Keyword | Dasar (Browser library) | Gagal bila | Catatan |
|---|---|---|---|
| Open Page | `New Browser`, `New Context`, `New Page` | URL tidak terjangkau / timeout | Satu browser per pemanggilan; tutup di teardown suite |
| Input Text Into Field | `Fill Text` | Elemen tidak ditemukan / tidak bisa diisi / lebih dari satu elemen (strict mode) | Tidak menekan Enter |
| Click Element | `Click` | Elemen tidak ditemukan / tertutup / strict mode | Hati-hati: klik submit di produksi dilarang |
| Wait For Element | `Wait For Elements State` | Timeout menunggu state | |
| Verify URL Contains | `Get Url` dengan operator `*=` | URL tidak memuat teks | Aman untuk URL ber-anchor (`#features`) |
| Verify Field Has Value | `Get Property value ==` | Nilai berbeda | |
| Verify Element Is Visible | `Wait For Elements State visible` | Tidak terlihat sampai timeout | |
| Verify Element Text Contains | `Get Text` dengan operator `*=` | Teks tidak memuat | Teks bisa memuat nama ikon (mis. menu) |
| Verify Element Text Is Not Empty | `Wait For Elements State` + `Get Text` + `Should Not Be Empty` | Teks kosong | Dipakai untuk oracle respons AI (hanya perilaku) |

## 4. Keterlacakan ke Domain Layer
| Keyword Interface | Dipakai oleh Domain keyword |
|---|---|
| Open Page | DK-CON-01 (bila browser belum terbuka) |
| Input Text Into Field | DK-CON-02, DK-CON-03, DK-ORD-03 |
| Click Element | DK-CON-01, DK-CON-03, DK-ORD-01, DK-ORD-02, DK-ORD-04 |
| Wait For Element | DK-CON-06 |
| Verify URL Contains | DK-CON-04, DK-ORD-05, DK-ORD-06 |
| Verify Field Has Value | DK-CON-05, DK-ORD-07 |
| Verify Element Is Visible | DK-CON-04, DK-ORD-05, DK-ORD-06, DK-ORD-08 |
| Verify Element Text Contains | DK-ORD-08 |
| Verify Element Text Is Not Empty | DK-CON-06 |

## 5. Contoh Pemakaian (komposisi ke Domain)
```robotframework
Open Consultation Chat
    [Arguments]    ${entry}=nav
    Click Element    ${NAV_CHAT}
    Verify URL Contains    /chat
```

## 6. Batasan Penggunaan di SUT Produksi
- Keyword Navigation yang **mengirim** (klik tombol kirim chat / submit order) tidak boleh dipakai di produksi tanpa izin pemilik atau staging.
- Verifikasi respons AI hanya pada struktur/keberadaan, bukan isi teks.

## 7. Konvensi Penamaan: Pemeriksaan Annex A
| Keyword | Diawali kata kerja imperatif | Catatan |
|---|---|---|
| Open Page, Input Text Into Field, Click Element, Wait For Element | Ya | |
| Verify URL Contains, Verify Field Has Value, Verify Element Is Visible, Verify Element Text Contains, Verify Element Text Is Not Empty | Ya | Awalan `Verify` dipakai untuk semua Verification |

## 8. Riwayat Revisi
| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| 0.1 | 2026-11-29 | Draf awal, 9 keyword | ghatfani |
| 0.2 | 2026-12-01 | Open Page memakai ulang browser; +2 keyword housekeeping | ghatfani |
