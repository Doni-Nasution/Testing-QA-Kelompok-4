*** Settings ***
Documentation     Test Interface Layer (Web). Keyword low-level (simple).
...               Navigation = aksi input, Verification = pengecekan output.
...               Tidak berisi logika bisnis (itu tugas Domain Layer).
Library           Browser
Resource          ../config.resource

*** Keywords ***
Open Page
    [Documentation]    [Navigation] Membuka halaman pada context baru. Browser dibuat sekali lalu dipakai ulang.
    ...    Parameter: url (default ${BASE_URL}); browser (default chromium); headless (default ${HEADLESS}).
    [Arguments]    ${url}=${BASE_URL}    ${browser}=chromium    ${headless}=${HEADLESS}
    ${browsers}=    Get Browser Ids
    IF    not $browsers
        New Browser    browser=${browser}    headless=${headless}
    END
    New Context    viewport={'width': 1280, 'height': 720}
    Set Browser Timeout    ${TIMEOUT}
    New Page    ${url}

Input Text Into Field
    [Documentation]    [Navigation] Mengosongkan lalu mengisi sebuah field. TIDAK mengirim/submit.
    ...    Parameter: locator (wajib); text (wajib).
    [Arguments]    ${locator}    ${text}
    Fill Text    ${locator}    ${text}

Click Element
    [Documentation]    [Navigation] Mengklik sebuah elemen.
    ...    Parameter: locator (wajib), selector Browser.
    [Arguments]    ${locator}
    Click    ${locator}

Wait For Element
    [Documentation]    [Navigation, sinkronisasi] Menunggu elemen mencapai state tertentu.
    ...    Parameter: locator (wajib); state (default visible); timeout (default ${TIMEOUT}).
    [Arguments]    ${locator}    ${state}=visible    ${timeout}=${TIMEOUT}
    Wait For Elements State    ${locator}    ${state}    timeout=${timeout}

Close Page Context
    [Documentation]    [Navigation, housekeeping] Menutup context aktif agar test berikutnya terisolasi.
    ...    Tidak gagal bila tidak ada context.
    Run Keyword And Ignore Error    Close Context    CURRENT

End Test Session
    [Documentation]    [Navigation, housekeeping] Menutup semua browser. Dipakai di Suite Teardown.
    Run Keyword And Ignore Error    Close Browser    ALL

Verify URL Contains
    [Documentation]    [Verification] Memastikan URL saat ini memuat teks yang diharapkan.
    ...    Parameter: expected (wajib).
    [Arguments]    ${expected}
    Get Url    *=    ${expected}

Verify Field Has Value
    [Documentation]    [Verification] Memastikan nilai field sama dengan yang diharapkan.
    ...    Parameter: locator (wajib); expected (wajib).
    [Arguments]    ${locator}    ${expected}
    Get Property    ${locator}    value    ==    ${expected}

Verify Element Is Visible
    [Documentation]    [Verification] Memastikan elemen terlihat.
    ...    Parameter: locator (wajib); timeout (default ${TIMEOUT}).
    [Arguments]    ${locator}    ${timeout}=${TIMEOUT}
    Wait For Elements State    ${locator}    visible    timeout=${timeout}

Verify Element Text Contains
    [Documentation]    [Verification] Memastikan teks elemen memuat potongan teks yang diharapkan.
    ...    Parameter: locator (wajib); expected (wajib).
    [Arguments]    ${locator}    ${expected}
    Get Text    ${locator}    *=    ${expected}

Verify Element Text Is Not Empty
    [Documentation]    [Verification] Memastikan elemen terlihat dan teksnya tidak kosong.
    ...    Parameter: locator (wajib); timeout (default ${TIMEOUT}).
    [Arguments]    ${locator}    ${timeout}=${TIMEOUT}
    Wait For Elements State    ${locator}    visible    timeout=${timeout}
    ${text}=    Get Text    ${locator}
    Should Not Be Empty    ${text}    msg=Teks elemen kosong: ${locator}
