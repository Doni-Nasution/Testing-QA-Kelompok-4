
*** Settings ***
Documentation     D10 Authentication Domain Keyword Validation.
...               Author: Fiyado Yudha Witama (FY).
...               Validation suite for dry-run only.
...               All URLs, locators and credentials are placeholders.

Resource    ../resources/domain/auth.resource

Force Tags        D10    P10    FY    auth    dry-run-only

Test Setup        Fail    This suite must only be used with --dryrun.


*** Variables ***
${LOGIN_URL}          https://example.invalid/login
${PORTAL_URL}         https://example.invalid/portal
${EMAIL_LOCATOR}      css=input[type="email"]
${PASSWORD_LOCATOR}   css=input[type="password"]
${SUBMIT_LOCATOR}     css=button[type="submit"]
${PORTAL_LOCATOR}     css=#portal
${ERROR_LOCATOR}      css=#login-error

${VALID_EMAIL}        qa.customer@example.com
${VALID_PASSWORD}     DummyPassword123
${INVALID_EMAIL}      invalid@example.com
${INVALID_PASSWORD}   WrongDummyPassword
${ERROR_MESSAGE}      Invalid credentials


*** Test Cases ***
AUTH-01 - Validate Login Page Access
    [Documentation]    Validate keyword calls for FR-012.
    [Tags]    FR-012    TC-015    AC-013
    Open Login Page    ${LOGIN_URL}
    Verify Login Page Is Displayed
    ...    ${LOGIN_URL}
    ...    ${EMAIL_LOCATOR}
    ...    ${PASSWORD_LOCATOR}
    ...    ${SUBMIT_LOCATOR}


AUTH-02 - Validate Successful Login Scenario
    [Documentation]    Validate keyword calls for FR-013.
    [Tags]    FR-013    TC-016    AC-014
    Open Login Page    ${LOGIN_URL}
    Enter Login Credentials
    ...    ${EMAIL_LOCATOR}
    ...    ${PASSWORD_LOCATOR}
    ...    ${VALID_EMAIL}
    ...    ${VALID_PASSWORD}
    Submit Login    ${SUBMIT_LOCATOR}
    Verify Login Is Successful
    ...    ${PORTAL_URL}
    ...    ${PORTAL_LOCATOR}


AUTH-03 - Validate Rejected Login Scenario
    [Documentation]    Validate keyword calls for FR-014.
    [Tags]    FR-014    TC-017    AC-015
    Open Login Page    ${LOGIN_URL}
    Enter Login Credentials
    ...    ${EMAIL_LOCATOR}
    ...    ${PASSWORD_LOCATOR}
    ...    ${INVALID_EMAIL}
    ...    ${INVALID_PASSWORD}
    Submit Login    ${SUBMIT_LOCATOR}
    Verify Login Is Rejected
    ...    ${LOGIN_URL}
    ...    ${ERROR_LOCATOR}
    ...    ${ERROR_MESSAGE}
