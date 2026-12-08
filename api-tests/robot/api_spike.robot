*** Settings ***
Documentation     Spike keyword API (D13). Hanya GET ke rute yang diketahui; tidak ada request yang mengubah data.
Resource          ../../automation/resources/config.resource
Resource          ../../automation/resources/interface/api.resource
Test Tags         api    spike
Suite Setup       Create API Session
Suite Teardown    End API Session
Test Teardown     Log Failed Response

*** Test Cases ***
API-SPIKE-01 Home Route Responds With HTML
    [Documentation]    Rute beranda menjawab 200, bertipe HTML, dan cukup cepat.
    [Tags]    feature-home    risk-high
    Send GET Request    /
    Verify Response Status Is    200
    Verify Response Header Contains    Content-Type    text/html
    Verify Response Time Is Below    10

API-SPIKE-02 Unknown Route Returns 404
    [Documentation]    Rute yang tidak ada. Bila SUT memakai halaman kustom dengan status 200, catat sebagai observasi, bukan otomatis bug.
    Send GET Request    /halaman-tidak-ada-qa-kelompok4
    Verify Response Status Is    404

API-SPIKE-03 Write Method Is Blocked By Default
    [Documentation]    Pengaman: POST ditolak sebelum request dikirim (tidak menyentuh SUT).
    Run Keyword And Expect Error    *ALLOW_WRITE*    Send API Request    POST    /apa-saja
