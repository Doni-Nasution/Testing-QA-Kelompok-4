*** Settings ***
Documentation     Locator elemen SUT. Diperbarui dari evidence/ghatfani/d04/locators.md dan d07/walkthrough-manual.md.
...               Test case tidak boleh menulis locator langsung.

*** Variables ***
${NAV_CHAT}              css=a[href$="/chat"] >> nth=0
${NAV_ORDER}             css=a[href$="/checkout"] >> nth=0
${BTN_VIEW_SERVICES}     css=a[href="#features"] >> nth=0
${HERO_TITLE}            css=h1 >> nth=0
${CHAT_INPUT}            css=input[placeholder="Ceritakan proyek impian Anda..."]
