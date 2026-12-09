*** Settings ***
Documentation     Domain Layer Authentication - D10/P10.
...               Author: Fiyado Yudha Witama (FY).
...               Role: Domain Expert (D.2).
...               Requirements: FR-012, FR-013, FR-014.
...               Test Cases: TC-015, TC-016, TC-017.
...               Login submission requires explicit permission.

Resource          ../interface/web.resource


*** Keywords ***
Open Login Page
    [Documentation]    [DK-AUTH-01] [Navigation]
    ...    Membuka halaman autentikasi pengguna.
    [Arguments]    ${login_url}
    Open Page    ${login_url}


Enter Login Credentials
    [Documentation]    [DK-AUTH-02] [Navigation]
    ...    Mengisi email dan password tanpa submit.
    ...    Gunakan data sintetis untuk validasi lokal.
    [Arguments]    ${email_locator}    ${password_locator}
    ...    ${email}    ${password}
    Input Text Into Field    ${email_locator}    ${email}
    Input Text Into Field    ${password_locator}    ${password}


Submit Login
    [Documentation]    [DK-AUTH-03] [Navigation]
    ...    Mengirim formulir login hanya dengan izin.
    [Arguments]    ${submit_locator}
    ...    ${allow_auth}=${FALSE}
    Should Be Equal    ${allow_auth}    ${TRUE}
    ...    msg=Login submission is disabled without permission.
    Click Element    ${submit_locator}


Verify Login Page Is Displayed
    [Documentation]    [DK-AUTH-04] [Verification]
    ...    Memastikan URL dan komponen login tersedia.
    [Arguments]    ${expected_url}    ${email_locator}
    ...    ${password_locator}    ${submit_locator}
    Verify URL Contains    ${expected_url}
    Verify Element Is Visible    ${email_locator}
    Verify Element Is Visible    ${password_locator}
    Verify Element Is Visible    ${submit_locator}


Verify Login Is Successful
    [Documentation]    [DK-AUTH-05] [Verification]
    ...    Memastikan halaman portal dan indikator
    ...    autentikasi tersedia.
    [Arguments]    ${expected_url}    ${portal_locator}
    Verify Element Is Visible    ${portal_locator}
    Verify URL Contains    ${expected_url}


Verify Login Is Rejected
    [Documentation]    [DK-AUTH-06] [Verification]
    ...    Memastikan halaman login dan pesan penolakan
    ...    ditampilkan.
    [Arguments]    ${login_url}    ${error_locator}
    ...    ${expected_message}
    Verify Element Is Visible    ${error_locator}
    Verify Element Text Contains    ${error_locator}
    ...    ${expected_message}
    Verify URL Contains    ${login_url}