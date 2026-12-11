
*** Settings ***
Documentation     D12 - Core Regression Test Suite.
...               Contributor: Fiyado Yudha Witama (FY).
...               Role: Domain Expert.
...               Read-only regression testing.

Resource          ../../resources/interface/web.resource
Resource          ../../resources/locators.resource

Suite Teardown    End Test Session
Test Teardown     Close Page Context

Test Tags         regression    D12    P11    FY    read-only

*** Variables ***
${CONSULTATION_MESSAGE}    Saya ingin membuat website toko online

*** Test Cases ***
REG-CORE-001 Homepage Accessibility
    [Tags]    homepage    FR-001    TC-001
    Open Page
    Verify Element Is Visible    ${HERO_TITLE}

REG-ORD-001 Service Section Navigation
    [Tags]    order    navigation    FR-003    TC-003
    Open Page
    Verify Element Is Visible    ${BTN_VIEW_SERVICES}
    Click Element    ${BTN_VIEW_SERVICES}
    Verify URL Contains    \#features

REG-CON-001 Consultation Navigation
    [Tags]    consultation    navigation    FR-006    TC-006
    Open Consultation From Navigation
    Verify Consultation Interface

REG-CON-003 Consultation Message Input
    [Tags]    consultation    input    FR-006    TC-006
    Open Consultation From Navigation
    Verify Consultation Interface
    Enter Consultation Text    ${CONSULTATION_MESSAGE}
    Verify Consultation Text    ${CONSULTATION_MESSAGE}

*** Keywords ***
Open Consultation From Navigation
    Open Page
    Verify Element Is Visible    ${NAV_CHAT}
    Click Element    ${NAV_CHAT}

Verify Consultation Interface
    Verify URL Contains    /chat
    Verify Element Is Visible    ${CHAT_INPUT}

Enter Consultation Text
    [Arguments]    ${message}
    Input Text Into Field    ${CHAT_INPUT}    ${message}

Verify Consultation Text
    [Arguments]    ${expected_message}
    Verify Field Has Value    ${CHAT_INPUT}    ${expected_message}
