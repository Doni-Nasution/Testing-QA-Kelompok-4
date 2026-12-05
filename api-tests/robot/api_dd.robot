*** Settings ***
Documentation     Suite API data-driven (D14, P12). Data di test-data/api_routes.csv (Cl.5.4/6.4);
...               prosedur di keyword template. Hanya method aman (GET/HEAD); pengaman ALLOW_WRITE tetap aktif.
Library           DataDriver    file=${CURDIR}/../../test-data/api_routes.csv    encoding=utf-8    dialect=excel
Resource          ../../automation/resources/config.resource
Resource          ../../automation/resources/interface/api.resource
Resource          ../../automation/resources/domain/route_contract.resource
Test Tags         api    data-driven
Suite Setup       Create API Session
Suite Teardown    End API Session
Test Teardown     Log Failed Response
Test Template     Verify Route Contract Template

*** Test Cases ***
API route contract for ${method} ${path}
    GET    /    200    text/html    10

*** Keywords ***
Verify Route Contract Template
    [Documentation]    Wrapper lokal untuk DataDriver yang meneruskan ke Domain Layer Verify Route Contract.
    [Arguments]    ${method}    ${path}    ${expected_status}    ${content_type}    ${max_seconds}
    Verify Route Contract    ${method}    ${path}    ${expected_status}    ${content_type}    ${max_seconds}
