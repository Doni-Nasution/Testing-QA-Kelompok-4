*** Settings ***
Documentation     Domain Layer (composite): kontrak rute/endpoint HTTP, D14.
...               Dipakai sebagai Test Template pada suite data-driven API.
...               Catatan desain: keyword template menggabungkan kirim (Navigation) dan verifikasi
...               demi pola data-driven (satu baris data = satu test). Pengecualian dari pemisahan
...               Navigation/Verification dicatat di tailored-conformance.md.
Resource          ../interface/api.resource

*** Keywords ***
Verify Route Contract
    [Documentation]    [Composite] Mengirim request ke rute lalu memeriksa status, tipe konten (bila diisi), dan waktu respons.
    ...    Parameter (semua wajib): method; path; expected_status; content_type (kosong = tidak dicek); max_seconds.
    [Arguments]    ${method}    ${path}    ${expected_status}    ${content_type}    ${max_seconds}
    Send API Request    ${method}    ${path}
    Verify Response Status Is    ${expected_status}
    IF    "${content_type}" != ""
        Verify Response Header Contains    Content-Type    ${content_type}
    END
    Verify Response Time Is Below    ${max_seconds}

Verify JSON Endpoint Contract
    [Documentation]    [Composite] GET ke endpoint JSON lalu memeriksa status, tipe konten JSON, dan kunci wajib (bila diisi).
    ...    Parameter (semua wajib): path; expected_status; required_key (kosong = tidak dicek).
    [Arguments]    ${path}    ${expected_status}    ${required_key}
    Send GET Request    ${path}
    Verify Response Status Is    ${expected_status}
    Verify Response Header Contains    Content-Type    application/json
    IF    "${required_key}" != ""
        Verify Response JSON Has Key    ${required_key}
    END
