*** Settings ***
Documentation     Smoke suite SUT Wave Projects (D10-D11). Hanya baca: tidak ada chat terkirim, tidak ada order.
...               Setiap test independen (context baru per test).
Resource          ../../resources/config.resource
Resource          ../../resources/locators.resource
Resource          ../../resources/interface/web.resource
Resource          ../../resources/interface/reporting.resource
Test Tags         smoke
Suite Teardown    End Test Session
Test Teardown     Finish Test With Evidence

*** Test Cases ***
SMOKE-01 Home Page Is Displayed
    [Documentation]    Beranda dapat dibuka dan judul utama tampil.
    [Tags]    feature-home    risk-high
    # TODO: tambahkan tag ktc-<id> / req-<id> dari KTC rekan
    Open Page
    Verify Element Is Visible    ${HERO_TITLE}
    Verify Element Text Is Not Empty    ${HERO_TITLE}

SMOKE-02 Consultation Chat Page Is Reachable From Navigation
    [Documentation]    Menu AI Chat membuka halaman chat dan kolom input tampil.
    [Tags]    feature-consultation    risk-high
    Open Page
    Click Element    ${NAV_CHAT}
    Verify URL Contains    /chat
    Verify Element Is Visible    ${CHAT_INPUT}

SMOKE-03 Order Page Is Reachable From Navigation
    [Documentation]    Menu Pesan membuka halaman pemesanan. Form tidak diisi dan tidak dikirim.
    [Tags]    feature-order    risk-high
    Open Page
    Click Element    ${NAV_ORDER}
    Verify URL Contains    /checkout

SMOKE-04 Service Packages Section Is Reachable
    [Documentation]    Tombol Lihat Layanan menuju bagian layanan/fitur (#features sesuai walkthrough D07).
    [Tags]    feature-home    risk-medium
    Open Page
    Click Element    ${BTN_VIEW_SERVICES}
    Verify URL Contains    \#features

SMOKE-05 Consultation Input Accepts Text Without Sending
    [Documentation]    Teks dapat diketik di kolom chat. TIDAK dikirim (kuota AI milik pemilik).
    [Tags]    feature-consultation    risk-medium
    Open Page    ${BASE_URL}/chat
    Input Text Into Field    ${CHAT_INPUT}    Halo, ini uji otomatis QA (tidak dikirim)
    Verify Field Has Value    ${CHAT_INPUT}    Halo, ini uji otomatis QA (tidak dikirim)
