# Ringkasan Eksekusi Otomatis, Siklus 1 (D17, P15)

| Atribut | Nilai |
|---|---|
| Penyusun | Ghatfani Muhammad Ilham (Test Automation Expert, D.4) |
| Tanggal / waktu | 2026-12-08, 20:13 WIB |
| SUT | Wave Projects (`https://wave-projects-center-id.vercel.app`, produksi, **read-only**) |
| Lingkungan | Windows 11, Python 3.10.6, Robot Framework 7.5.1, Browser library 20.6.0 |
| Kebijakan | Tanpa request penulis data; tanpa k6/ZAP; jeda 1 detik pada API |

## 1. Hasil per Lapisan
| Lapisan | Total | PASS | FAIL | BLOCKED | Sumber |
|---|---|---|---|---|---|
| Unit (pytest) | 19 | 19 | 0 | 0 | `evidence/ghatfani/d17/pytest-unit.txt` |
| Integrasi (pytest) | 8 | 8 | 0 | 0 | `evidence/ghatfani/d17/pytest-integration.txt` |
| Robot (smoke, fungsional, regresi, API) | 31 | 31 | 0 | 0 | `execution-logs/automation-cycle1.csv` |

Pemetaan status (Cl.5.3.4): PASS→PASS, FAIL→FAIL, SKIP/NOT RUN→BLOCKED.

## 2. Hasil Jalan Ulang
Test FAIL pada run 1: `0`; PASS saat dijalankan ulang (kandidat flaky): `0`; tetap FAIL: `0` (jalan ulang tidak dijalankan karena tidak ada kegagalan).

## 3. Triase Kegagalan
Tidak ada test yang berstatus `FAIL` pada siklus 1 (`0` bug SUT, `0` test defect, `0` flaky).

## 4. Test BLOCKED
Tidak ada test berstatus `BLOCKED` pada hasil eksekusi siklus 1 (test `demo-fail` dan tag `write` dikecualikan melalui `--exclude`).

## 5. Metrik
| Metrik | Nilai |
|---|---|
| Pass rate otomatis | 100% (58/58) |
| Bug SUT baru | 0 (tidak ada `BUG-0xx.md` baru) |
| Test defect / flaky yang diperbaiki | 0 |
| Total durasi Robot | 01:12 (72.02s) |

## 6. Keterbatasan
- SUT produksi berubah tanpa pemberitahuan, sehingga hasil adalah foto pada waktu eksekusi.
- Respons AI chat tidak dikirim, hanya ketersediaan dan perilaku UI yang diuji.
- Siklus 2 (D18) membandingkan dengan baseline ini.

## 7. Berkas Terkait
`execution-logs/automation-cycle1.csv`, `evidence/ghatfani/d17/robot-cycle1/` (`log.html`, `report.html`, `output.xml`).
