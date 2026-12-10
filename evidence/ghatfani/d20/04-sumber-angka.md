# Sumber Angka Bab 08 dan Bab 09 (D20)

- Bab 8.3: 16 keyword Domain, 23 keyword Test Interface (total 39) -> `evidence/ghatfani/d19/build-output.txt`
- Bab 8.3: Validasi proyek ERROR=0 WARN=15, skema Annex G `missing` -> `evidence/ghatfani/d19/validate-project.txt`, `evidence/ghatfani/d19/validate-schema.txt`
- Bab 8.4: Jumlah test per suite (smoke=5, negative_dd=15, api_spike=3, api_dd=5, api_json_dd=3, demo_failure=1) -> `execution-logs/automation-cycle1.csv` & `automation/suites/demo/demo_failure.robot`
- Bab 8.7: Siklus 1 (2026-12-08: 31 total, 31 PASS, 0 FAIL, 0 BLOCKED) -> `execution-logs/automation-cycle1.csv`, `automation/results/summary-cycle1.md`
- Bab 8.7: Siklus 2 (2026-12-09: 31 total, 31 PASS, 0 FAIL, 0 BLOCKED) -> `execution-logs/automation-cycle2.csv`, `automation/results/summary-cycle2.md`
- Bab 8.8: Perbandingan siklus (31 stabil, 0 diperbaiki, 0 regresi, 0 masih gagal, 0 baru/hilang/berubah) -> `automation/results/summary-cycle-comparison.md`
- Bab 9.1.2: Waktu respons kontrak rute (`/`, `/chat`, `/checkout`, `HEAD /`, 404, `/api/v1/portfolios`, `/api/v1/settings`, `/api/v1/packages`) -> `execution-logs/automation-cycle1.csv`
- Bab 9.1.3: Pytest unit 19/19 PASS (0,52s) & integrasi 8/8 PASS (19,87s) -> `evidence/ghatfani/d17/pytest-unit.txt`, `evidence/ghatfani/d17/pytest-integration.txt`
- Bab 9.2.2: k6 selftest lokal (baseline 7 req/17,92ms/p95 64,84ms; load 203 req/4,45ms/p95 8,29ms; stress 464 req/4,29ms/p95 7,56ms; spike 515 req/4,60ms/p95 7,86ms) -> `performance-tests/results/selftest-*-summary.json`, `performance-tests/analysis.md`
- Bab 9.3.2: OWASP ZAP baseline pada Juice Shop (8 alerts: 0 High, 2 Medium, 3 Low, 3 Info) & `pip-audit` (`filelock 4.1.0`, 44 CVE) -> `evidence/ghatfani/d16/README.md`, `security-tests/zap/zap-baseline-report.json`, `security-tests/pip-audit-report.json`