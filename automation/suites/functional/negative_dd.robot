
*** Settings ***
Documentation     D11 - Negative and Boundary Data-Driven Tests.
...               Menguji BR-01, BR-02, BR-03, dan BR-07.
...               Validasi menggunakan model referensi lokal D05, bukan SUT produksi.
Library           DataDriver    file=${CURDIR}/../../../test-data/boundary_checkout.csv    encoding=utf-8    dialect=excel
Library           ../../../unit-integration/unit/business_rules_reference.py
Library           BuiltIn
Test Tags         negative    boundary    data-driven
Test Template     Verify Boundary Input

*** Test Cases ***
Boundary validation ${case_id} - ${field}
    name    ${EMPTY}    False

*** Keywords ***
Verify Boundary Input
    [Documentation]    Memeriksa hasil validasi field berdasarkan data CSV dan model referensi D05.
    [Arguments]    ${case_id}    ${field}    ${value}    ${expected}

    ${actual}=    Run Keyword    Validate ${field}    ${value}
    ${expected_bool}=    Convert To Boolean    ${expected}

    Should Be Equal    ${actual}    ${expected_bool}
    ...    msg=${case_id}: hasil validasi ${field} tidak sesuai. Input=${value}, Expected=${expected_bool}, Actual=${actual}
