# Keyword Test Interface Layer: Reporting

| Atribut | Nilai |
|---|---|
| Layer | Test Interface Layer (housekeeping / pelaporan) |
| Implementasi | `automation/resources/interface/reporting.resource` |
| Referensi | ISO/IEC/IEEE 29119-5:2024 Cl.7.3.2; Annex A; Tabel F.1; Cl.5.3.4 (bukti hasil eksekusi) |
| Pemilik | Ghatfani (D.4) |
| Status | DRAF v0.1 |

| ID | Keyword | Tipe | Parameter (default) | Deskripsi |
|---|---|---|---|---|
| IK-RPT-01 | Capture Failure Evidence | Navigation (housekeeping) | - | Mengambil screenshot halaman penuh, mencatat URL dan pesan kegagalan. Tidak pernah membuat teardown gagal |
| IK-RPT-02 | Finish Test With Evidence | Navigation (housekeeping) | - | Teardown standar: bukti bila FAIL, lalu menutup context |

## Konvensi Tag
| Kelompok | Nilai | Sumber |
|---|---|---|
| Level | smoke, functional, regression, negative, boundary | Strategi uji |
| Fitur | feature-home, feature-consultation, feature-order | Inventaris fitur |
| Risiko | risk-high, risk-medium, risk-low | `docs/01-planning/risk-register.csv` |
| Jejak | ktc-<id>, req-<id> | KTC dan requirement |
| Khusus | ai-nondeterministic, demo-fail, write | Batasan SUT |

## Riwayat Revisi
| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| 0.1 | 2026-12-02 | Draf awal | ghatfani |
