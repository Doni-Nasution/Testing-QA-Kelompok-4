*** Settings ***
Documentation     Test Interface Layer (API). Keyword low-level (simple), D13.
...               Navigation = mengirim request; Verification = memeriksa respons terakhir.
...               Tidak berisi logika bisnis (itu tugas Domain Layer).
...               Keselamatan: method yang mengubah data ditolak kecuali ALLOW_WRITE=True;
...               jeda ${API_THROTTLE} setelah setiap request.
Library           RequestsLibrary
Library           Collections
Library           String
Resource          ../config.resource

*** Keywords ***
Create API Session
    [Documentation]    [Navigation] Membuat sesi HTTP bernama ke SUT dengan User-Agent teridentifikasi.
    ...    Parameter: alias (default sut); base_url (default ${BASE_URL}).
    [Arguments]    ${alias}=sut    ${base_url}=${BASE_URL}
    ${headers}=    Create Dictionary    User-Agent=${API_USER_AGENT}    Accept=*/*
    Create Session    ${alias}    ${base_url}    headers=${headers}    verify=${True}

Send API Request
    [Documentation]    [Navigation] Mengirim request HTTP dan menyimpan respons sebagai ${LAST_RESPONSE} (lingkup test).
    ...    Status non-2xx TIDAK menggagalkan keyword ini; penilaian dilakukan keyword Verification.
    ...    Parameter: method (wajib); path (wajib); alias (sut); params (kosong); body (kosong, JSON); headers (kosong).
    [Arguments]    ${method}    ${path}    ${alias}=sut    ${params}=${NONE}    ${body}=${NONE}    ${headers}=${NONE}
    ${http_method}=    Convert To Upper Case    ${method}
    Ensure Request Is Allowed    ${http_method}
    ${response}=    Run Keyword    ${http_method} On Session    ${alias}    ${path}
    ...    params=${params}    json=${body}    headers=${headers}    expected_status=anything
    Set Test Variable    ${LAST_RESPONSE}    ${response}
    Sleep    ${API_THROTTLE}
    RETURN    ${response}

Send GET Request
    [Documentation]    [Navigation] Pintasan untuk request GET (aman, hanya baca).
    ...    Parameter: path (wajib); params (kosong); alias (sut).
    [Arguments]    ${path}    ${params}=${NONE}    ${alias}=sut
    ${response}=    Send API Request    GET    ${path}    alias=${alias}    params=${params}
    RETURN    ${response}

Ensure Request Is Allowed
    [Documentation]    [Navigation, guard, internal] Menolak method yang mengubah data bila ALLOW_WRITE tidak aktif.
    ...    Dipanggil otomatis oleh Send API Request; tidak dipakai langsung di test case.
    [Arguments]    ${http_method}
    ${allow_write}=    Convert To Boolean    ${ALLOW_WRITE}
    ${is_safe}=    Evaluate    $http_method in ('GET', 'HEAD', 'OPTIONS')
    IF    not ${is_safe} and not ${allow_write}
        Fail    Request ${http_method} ditolak: ALLOW_WRITE tidak aktif. Method yang mengubah data dilarang pada SUT produksi tanpa izin pemilik atau staging.
    END

End API Session
    [Documentation]    [Navigation, housekeeping] Menutup semua sesi HTTP. Dipakai di Suite Teardown.
    Delete All Sessions

Verify Response Status Is
    [Documentation]    [Verification] Memastikan kode status respons terakhir sama dengan yang diharapkan.
    ...    Parameter: expected (wajib).
    [Arguments]    ${expected}
    Should Be Equal As Integers    ${LAST_RESPONSE.status_code}    ${expected}

Verify Response Header Contains
    [Documentation]    [Verification] Memastikan header respons memuat teks yang diharapkan (nama header tidak peka huruf besar-kecil).
    ...    Parameter: header (wajib); expected (wajib).
    [Arguments]    ${header}    ${expected}
    ${value}=    Evaluate    $LAST_RESPONSE.headers.get($header, '')
    Should Contain    ${value}    ${expected}    ignore_case=True    msg=Header '${header}' tidak memuat '${expected}' (nilai: '${value}')

Verify Response Body Contains
    [Documentation]    [Verification] Memastikan body respons memuat teks yang diharapkan.
    ...    Parameter: expected (wajib).
    [Arguments]    ${expected}
    Should Contain    ${LAST_RESPONSE.text}    ${expected}

Verify Response JSON Has Key
    [Documentation]    [Verification] Memastikan body JSON memuat kunci level atas. Bila body berupa list, elemen pertama yang diperiksa.
    ...    Parameter: key (wajib).
    [Arguments]    ${key}
    ${data}=    Evaluate    $LAST_RESPONSE.json()
    ${is_list}=    Evaluate    isinstance($data, list)
    IF    ${is_list}
        Should Not Be Empty    ${data}    msg=Respons list kosong; kunci tidak dapat diperiksa
        ${data}=    Set Variable    ${data}[0]
    END
    Dictionary Should Contain Key    ${data}    ${key}

Verify Response Time Is Below
    [Documentation]    [Verification] Memastikan waktu respons terakhir (detik) di bawah batas. Hanya sanity check; uji performa resmi ada di D15.
    ...    Parameter: seconds (wajib).
    [Arguments]    ${seconds}
    ${elapsed}=    Evaluate    $LAST_RESPONSE.elapsed.total_seconds()
    Should Be True    ${elapsed} < ${seconds}    msg=Waktu respons ${elapsed} detik, batas ${seconds} detik

Log Failed Response
    [Documentation]    [Reporting] Bila test gagal, mencatat status, header, dan 500 karakter pertama body.
    ...    Pasang sebagai Test Teardown. Tidak membuat teardown gagal.
    IF    "${TEST STATUS}" == "FAIL"
        ${has_response}=    Run Keyword And Return Status    Variable Should Exist    ${LAST_RESPONSE}
        IF    ${has_response}
            Log    Status: ${LAST_RESPONSE.status_code}
            Log    Headers: ${LAST_RESPONSE.headers}
            ${snippet}=    Evaluate    $LAST_RESPONSE.text[:500]
            Log    Body (500 karakter pertama): ${snippet}
        END
    END
