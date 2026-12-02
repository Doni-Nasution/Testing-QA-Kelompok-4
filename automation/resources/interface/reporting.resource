*** Settings ***
Documentation     Pelaporan & bukti eksekusi (D11, P10). Dipakai sebagai Test Teardown.
...               Konvensi tag (dipakai di seluruh suite):
...               - Level  : smoke | functional | regression | negative | boundary
...               - Fitur  : feature-home | feature-consultation | feature-order
...               - Risiko : risk-high | risk-medium | risk-low (dari risk-register.csv)
...               - Jejak  : ktc-<id> dan req-<id> (ID dari KTC dan requirement; jangan mengarang ID)
...               - Khusus : ai-nondeterministic | demo-fail | write (write = dilarang di produksi)
Library           Browser
Library           String
Resource          web.resource

*** Variables ***
${SCREENSHOT_PREFIX}    fail

*** Keywords ***
Capture Failure Evidence
    [Documentation]    [Reporting] Mengambil screenshot halaman penuh dan mencatat URL serta pesan kegagalan.
    ...    Tidak pernah membuat teardown gagal (semua langkah dibungkus Run Keyword And Ignore Error).
    ${safe_name}=    Replace String Using Regexp    ${TEST NAME}    [^A-Za-z0-9_-]+    _
    Run Keyword And Ignore Error    Take Screenshot    filename=${SCREENSHOT_PREFIX}-${safe_name}    fullPage=True
    ${status}    ${url}=    Run Keyword And Ignore Error    Get Url
    Log    Test gagal: ${TEST NAME}
    Log    URL saat gagal: ${url}
    Log    Pesan: ${TEST MESSAGE}

Finish Test With Evidence
    [Documentation]    [Reporting] Teardown standar: ambil bukti bila test gagal, lalu tutup context.
    ...    Pasang sebagai Test Teardown di setiap suite.
    IF    "${TEST STATUS}" == "FAIL"
        Capture Failure Evidence
    END
    Close Page Context
