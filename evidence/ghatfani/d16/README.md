# Laporan Pengujian Keamanan (Security Testing) - D16

## 1. Informasi Pengujian
- **Tester:** Ghatfani Muhammad Ilham
- **Target DAST:** OWASP Juice Shop (`http://juice:3000`)
- **Tools:** OWASP ZAP Baseline Scan (`v2.17.1`) & `pip-audit`
- **Artefak Evidence:**
  - `evidence/ghatfani/d16/pip-audit.txt`
  - `security-tests/zap/zap-baseline-report.json`
  - `security-tests/pip-audit-report.json`

---

## 2. Ringkasan Temuan OWASP ZAP (DAST)
Ditemukan total **8 alerts** (2 Medium, 3 Low, 3 Informational):

| Plugin ID | Kerentanan (Alert) | Risk (Confidence) | CWE | Endpoint | Rekomendasi Mitigasi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `10038` | Content Security Policy (CSP) Header Not Set | Medium (High) | CWE-693 | `http://juice:3000` | Tambahkan HTTP header `Content-Security-Policy` yang ketat. |
| `10098` | Cross-Domain Misconfiguration | Medium (Medium) | CWE-264 | `http://juice:3000` | Batasi konfigurasi CORS (`Access-Control-Allow-Origin`) hanya untuk domain tepercaya. |
| `90004` | Cross-Origin-Embedder-Policy Header Missing or Invalid | Low (Medium) | CWE-693 | `http://juice:3000` | Tambahkan header `Cross-Origin-Embedder-Policy: require-corp`. |
| `90004` | Cross-Origin-Opener-Policy Header Missing or Invalid | Low (Medium) | CWE-693 | `http://juice:3000` | Tambahkan header `Cross-Origin-Opener-Policy: same-origin`. |
| `10110` | Dangerous JS Functions | Low (Low) | CWE-749 | `/chunk-ChpS9ZCw.js` | Audit penggunaan fungsi JS berisiko dan sanitasi input sebelum eksekusi DOM. |
| `10109` | Modern Web Application | Info (Medium) | CWE--1 | `http://juice:3000` | Informasi deteksi SPA; pastikan *client-side routing* memiliki validasi akses di sisi server. |
| `10049` | Storable and Cacheable Content | Info (Medium) | CWE-524 | `/robots.txt` | Pastikan tidak ada endpoint sensitif yang di-cache secara publik. |
| `10049` | Storable but Non-Cacheable Content | Info (Medium) | CWE-524 | `http://juice:3000` | Gunakan `Cache-Control: no-store` untuk halaman dengan data sensitif. |

---

## 3. Ringkasan Temuan Dependency Audit (`pip-audit`)
- **Paket Rentan:** `filelock` versi `4.1.0`
- **Total CVE:** 44 kerentanan (di antaranya `CVE-2026-112906`, `CVE-2026-112940`, `CVE-2026-112914`, `CVE-2026-112913`, `CVE-2026-112937`)
- **Rekomendasi Perbaikan:** Upgrade paket `filelock` ke versi `4.3.0` (`pip install --upgrade filelock>=4.3.0`).
