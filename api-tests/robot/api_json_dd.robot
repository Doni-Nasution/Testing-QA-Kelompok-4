*** Settings ***
Documentation     Suite API JSON data-driven (D14). Endpoint dari observasi DevTools (D03/D06), GET saja.
Library           DataDriver    file=${CURDIR}/../../test-data/api_json_endpoints.csv    encoding=utf-8    dialect=excel
Resource          ../../automation/resources/config.resource
Resource          ../../automation/resources/interface/api.resource
Resource          ../../automation/resources/domain/route_contract.resource
Test Tags         api    data-driven    json
Suite Setup       Create API Session
Suite Teardown    End API Session
Test Teardown     Log Failed Response
Test Template     Verify JSON Endpoint Contract Template

*** Test Cases ***
API JSON contract for ${path}
    /api/v1/portfolios    200    ${EMPTY}

*** Keywords ***
Verify JSON Endpoint Contract Template
    [Documentation]    Wrapper lokal untuk DataDriver yang meneruskan ke Domain Layer Verify JSON Endpoint Contract.
    [Arguments]    ${path}    ${expected_status}    ${required_key}
    Verify JSON Endpoint Contract    ${path}    ${expected_status}    ${required_key}
