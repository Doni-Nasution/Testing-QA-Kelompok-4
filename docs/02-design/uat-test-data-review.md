
# UAT Test Data Review

## 1. Document Information

| Information | Description |
|---|---|
| Project | Testing & QA Kelompok 4 |
| Author | Fiyado Yudha Witama |
| Member Code | FY |
| Role | Domain Expert (D.2) |
| Day | D09 |
| Meeting | P9 |
| Version | 1.0 |
| Status | Draft - Pending Review |

## 2. Purpose

Dokumen ini disusun untuk melakukan review awal
terhadap struktur dataset User Acceptance Testing
yang tersedia pada repository.

Review bertujuan mengidentifikasi kesesuaian
struktur data dengan kebutuhan bisnis, Functional
Requirements, dan rancangan skenario UAT.

## 3. Review Scope

- Dataset availability.
- CSV header structure.
- Dataset record count.
- Business requirement alignment.
- Test data traceability.
- Test data privacy requirements.
- Execution readiness.

Review tidak mencakup eksekusi terhadap SUT.

## 4. Dataset Inventory

| Dataset | Location | Records | Columns |
|---|---|---:|---:|
| UAT Messages | test-data/uat/uat_messages.csv | 10 | 3 |
| UAT Orders | test-data/uat/uat_orders.csv | 10 | 5 |
| UAT Users | test-data/uat/uat_users.csv | 10 | 5 |
| Total | | 30 | 13 |

## 5. Dataset Structure Review

### 5.1 UAT Messages

File:

    test-data/uat/uat_messages.csv

Header:

    message_id,category,message

| Field | Intended Purpose |
|---|---|
| message_id | Message identifier |
| category | Consultation category |
| message | Consultation input |

Total records: 10.

Potential requirement alignment:

- FR-006: Consultation input.
- FR-007: Consultation response.

Potential improvements:

- Mapping message ID to UAT scenario.
- Expected response criteria.
- Positive and negative classification.
- Navigation entry information where applicable.

Isi setiap record belum direview pada tahap ini.

### 5.2 UAT Orders

File:

    test-data/uat/uat_orders.csv

Header:

    nama,email,whatsapp,paket,case_type

| Field | Intended Purpose |
|---|---|
| nama | Customer name |
| email | Customer email |
| whatsapp | Customer WhatsApp number |
| paket | Selected service package |
| case_type | Test case classification |

Total records: 10.

Potential requirement alignment:

- FR-009: Customer information.
- FR-010: Required fields validation.
- FR-011: Email and WhatsApp validation.

Potential improvements:

- Unique test data identifier.
- Project description field or external fixture.
- Expected validation result.
- Requirement and scenario mapping.

Kebutuhan penambahan field perlu dikonfirmasi
terhadap prosedur UAT yang menggunakan dataset.

### 5.3 UAT Users

File:

    test-data/uat/uat_users.csv

Header:

    user_id,nama,email,whatsapp,peran

| Field | Intended Purpose |
|---|---|
| user_id | User identifier |
| nama | User name |
| email | User email |
| whatsapp | User WhatsApp number |
| peran | User role |

Total records: 10.

Dataset berpotensi digunakan sebagai data pendukung
identitas atau persona pengguna UAT.

Pemetaan role dan requirement belum ditentukan.
Tidak diasumsikan bahwa dataset tersebut merupakan
akun login yang valid pada SUT.

## 6. Dataset Validation Method

Validasi awal dilakukan menggunakan PowerShell.

    Get-ChildItem test-data/uat -Filter "*.csv" |
    ForEach-Object {
        Write-Host "`n=== $($_.Name) ==="
        Get-Content $_.FullName -TotalCount 1
        $data = @(Import-Csv $_.FullName)
        Write-Host "Total Data :" $data.Count
    }

## 7. Dataset Validation Results

    === uat_messages.csv ===
    message_id,category,message
    Total Data : 10

    === uat_orders.csv ===
    nama,email,whatsapp,paket,case_type
    Total Data : 10

    === uat_users.csv ===
    user_id,nama,email,whatsapp,peran
    Total Data : 10

Ketiga dataset berhasil dibaca menggunakan
Import-Csv tanpa peringatan pada output yang diterima.

## 8. Dataset Quality Review

| Review Item | Result |
|---|---|
| Dataset availability | Verified |
| CSV header parsing | Verified |
| Record count | Verified |
| Record-level completeness | Pending |
| Duplicate identifier check | Pending |
| Business rule compliance | Pending |
| Expected result mapping | Pending |
| Synthetic data confirmation | Pending |
| Execution readiness | Pending |

Validasi struktur tidak membuktikan seluruh
isi dataset telah memenuhi aturan bisnis.

## 9. Domain Review Findings

| Finding ID | Description | Priority | Status |
|---|---|---|---|
| DR-D09-01 | Order dataset has no project description column | High | Pending Review |
| DR-D09-02 | Expected result is not present in CSV headers | Medium | Pending Review |
| DR-D09-03 | Requirement and scenario IDs are not present in CSV headers | Medium | Pending Review |
| DR-D09-04 | Order dataset has no explicit unique data ID | Medium | Pending Review |
| DR-D09-05 | Consultation entry information is not present in message headers | Low | Pending Review |
| DR-D09-06 | Execution status is not present in CSV headers | Low | Pending Review |

Temuan tersebut merupakan observasi struktur CSV
dan usulan peningkatan, bukan defect terkonfirmasi.

Metadata dapat disediakan melalui dokumen, fixture,
test script, atau traceability matrix terpisah.

## 10. Proposed Dataset Traceability

| Dataset | Related UAT Scenario | Requirement |
|---|---|---|
| uat_messages.csv | UAT-FY-004 | FR-006 |
| uat_messages.csv | UAT-FY-005 | FR-006 |
| uat_messages.csv | UAT-FY-006 | FR-007 |
| uat_orders.csv | UAT-FY-008 | FR-009 |
| uat_orders.csv | UAT-FY-009 | FR-010 |
| uat_orders.csv | UAT-FY-010 | FR-011 |
| uat_orders.csv | UAT-FY-011 | FR-011 |
| uat_users.csv | Supporting user data | TBD |

Pemetaan ini bersifat usulan pada tingkat dataset.
Pemetaan setiap record memerlukan review lanjutan.

## 11. Comparison with D08 Dataset

| Attribute | D08 Domain Dataset | Existing UAT Dataset |
|---|---|---|
| Total Records | 16 | 30 |
| Consultation Records | 6 | 10 |
| Order Records | 10 | 10 |
| User Records | N/A | 10 |
| Requirement Mapping | Available | Not in CSV headers |
| Expected Result | Available | Not in CSV headers |
| Execution Status | NOT_RUN | Not in CSV headers |
| Project Description | Available in order CSV | Not in order CSV header |

Dataset D08 dapat digunakan sebagai referensi
untuk melengkapi metadata UAT setelah koordinasi
dengan anggota kelompok.

## 12. Recommendations

1. Memeriksa kesesuaian setiap record dataset UAT.
2. Mengonfirmasi data yang digunakan bersifat sintetis.
3. Meninjau kebutuhan field tujuan proyek.
4. Menyusun pemetaan record dengan skenario UAT.
5. Menentukan expected result untuk setiap skenario.
6. Meninjau aturan validasi bersama QA Lead.
7. Menentukan lingkungan pengujian yang disetujui.
8. Menghindari duplikasi dataset anggota kelompok.

## 13. Data Privacy and Safety

- Tidak menggunakan data pribadi pelanggan asli.
- Tidak menggunakan nomor telepon untuk komunikasi.
- Tidak menggunakan password atau token produksi.
- Tidak mengirim pesan AI tanpa izin.
- Tidak melakukan pemesanan atau pembayaran aktual.
- Tidak mengubah dataset anggota kelompok tanpa koordinasi.

## 14. Review Summary

| Metric | Total |
|---|---:|
| Dataset Files Reviewed | 3 |
| Records Identified | 30 |
| Domain Review Findings | 6 |
| UAT Scenarios Executed | 0 |
| Record-Level Validation | Pending |

## 15. Conclusion

Review awal menunjukkan bahwa repository telah
menyediakan tiga dataset UAT dengan total 30 record.

Struktur CSV berhasil dibaca dan dapat digunakan
sebagai dasar persiapan pengujian.

Kesesuaian isi record, pemetaan skenario, expected
result, dan kesiapan eksekusi masih memerlukan
review lebih lanjut.

Tidak dilakukan perubahan terhadap dataset UAT
milik anggota kelompok.

## 16. Approval Status

| Role | Status |
|---|---|
| Domain Expert | Prepared |
| QA Lead | Pending Review |
| Test Designer | Pending Coordination |
| Test Automation Expert | Pending Coordination |
