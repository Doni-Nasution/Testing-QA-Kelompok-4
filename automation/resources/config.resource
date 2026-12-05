*** Settings ***
Documentation     Konfigurasi engine eksekusi (D10). Satu tempat untuk variabel lingkungan.
...               Override dari CLI: -v BASE_URL:https://staging... -v HEADLESS:False
...               atau lewat environment variable SUT_BASE_URL.

*** Variables ***
${BASE_URL}       %{SUT_BASE_URL=https://wave-projects-center-id.vercel.app}
${HEADLESS}       ${True}
${TIMEOUT}        30s
${ALLOW_WRITE}        ${False}
${API_THROTTLE}       1s
${API_USER_AGENT}     QA-Student-Project/Kelompok4 (api-test; read-only)
