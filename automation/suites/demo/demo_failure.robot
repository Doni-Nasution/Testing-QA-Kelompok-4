*** Settings ***
Documentation     Demonstrasi mekanisme bukti saat gagal (D11). SENGAJA gagal. BUKAN bagian smoke/regresi.
Resource          ../../resources/config.resource
Resource          ../../resources/locators.resource
Resource          ../../resources/interface/web.resource
Resource          ../../resources/interface/reporting.resource
Test Tags         demo-fail
Suite Teardown    End Test Session
Test Teardown     Finish Test With Evidence

*** Test Cases ***
DEMO-01 Intentional Failure Captures Screenshot
    [Documentation]    Elemen yang tidak ada, supaya test gagal dan screenshot terambil.
    Open Page
    Verify Element Is Visible    css=\#elemen-yang-sengaja-tidak-ada    timeout=3s
