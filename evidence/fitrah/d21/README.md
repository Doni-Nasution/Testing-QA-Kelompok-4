# D21 - Final Traceability Matrix Evidence

## Informasi Pekerjaan
- Tester: Fitrah
- Hari: D21
- Pertemuan: P16
- Tanggal: 2026-12-11
- Deliverable utama: `docs/02-design/traceability-matrix.csv`

## Aktivitas
1. Melakukan audit keterlacakan requirement terhadap KTC dan Test Case.
2. Menyelaraskan requirement dengan FR-001 sampai FR-016 dan NFR-001 sampai NFR-008.
3. Memeriksa pemetaan Test Condition TCN-011 sampai TCN-034.
4. Memeriksa status pengujian berdasarkan dokumentasi Test Case.
5. Memeriksa ketersediaan Test Procedure berdasarkan Tabel F.4.
6. Memvalidasi struktur dan konsistensi CSV.

## Hasil Pemeriksaan

| Pemeriksaan | Hasil |
|---|---|
| Functional Requirement | 16 |
| Non-Functional Requirement | 8 |
| Total requirement | 24 |
| Jumlah kolom CSV | 8 |
| ID duplikat | 0 |
| Kolom kosong | 0 |
| Pemetaan KTC dan TC | Master KTC-001 sampai KTC-027 |
| Tabel F.4 | Gap ditemukan |

## Catatan
Dokumen Test Procedure belum ditemukan pada direktori
`test-cases/test-procedures/`. Keterlacakan ke TP belum dapat
dinyatakan lengkap.

Status Pass, Blocked, dan Not Executed harus mengikuti bukti
serta status pada dokumentasi pengujian. Hasil otomasi yang
belum memiliki pemetaan langsung ke TC tidak digunakan untuk
mengubah status TC.

## Evidence Files
- `02-traceability-validation.txt`: Hasil validasi struktur CSV.
- `03-git-diff-check.txt`: Hasil pemeriksaan perubahan.
- `04-traceability-diff.txt`: Perubahan traceability matrix.

## Kesimpulan
Traceability Matrix telah diselaraskan dengan 24 requirement
resmi dan 34 Test Condition. Gap ketersediaan Test Procedure
dicatat untuk tindak lanjut.
