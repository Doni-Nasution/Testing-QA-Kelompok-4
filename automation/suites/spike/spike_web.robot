*** Settings ***
Documentation     SPIKE D04 & D08: validasi keyword Test Interface Layer pada SUT Wave Projects.
...               Hanya baca dan ketik. Tidak ada pesan dikirim, tidak ada transaksi.
Resource          ../../resources/interface/web.resource
Suite Teardown    Close Browser

*** Variables ***
${NAV_CHAT}       css=a[href$="/chat"] >> nth=0
${CHAT_INPUT}     css=input[placeholder="Ceritakan proyek impian Anda..."]
${SAMPLE_TEXT}    Halo, ini uji otomatis QA (tidak dikirim)
${HERO_TITLE}     css=h1 >> nth=0

*** Test Cases ***
SPIKE-01 Open Page Shows Home
    [Tags]    spike    navigation
    Open Page
    Verify URL Contains    wave-projects-center-id.vercel.app

SPIKE-02 Click Element Navigates To Chat
    [Tags]    spike    navigation
    Click Element    ${NAV_CHAT}
    Verify URL Contains    /chat

SPIKE-03 Input Text Into Field Fills Chat Input
    [Tags]    spike    navigation
    Input Text Into Field    ${CHAT_INPUT}    ${SAMPLE_TEXT}
    Verify Field Has Value    ${CHAT_INPUT}    ${SAMPLE_TEXT}
    Take Screenshot

SPIKE-04 Verify Element Is Visible On Chat Page
    [Tags]    spike    verification
    Open Page
    Verify Element Is Visible    ${NAV_CHAT}

SPIKE-05 Verify Element Text Is Not Empty For Home Title
    [Tags]    spike    verification
    Verify Element Text Is Not Empty    ${HERO_TITLE}

SPIKE-06 Wait For Element And Verify Text Contains
    [Tags]    spike    verification
    Wait For Element    ${NAV_CHAT}
    Verify Element Text Contains    ${NAV_CHAT}    KONSULTASI AI
