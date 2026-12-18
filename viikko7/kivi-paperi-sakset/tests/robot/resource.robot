*** Settings ***
Library    Browser

*** Variables ***
${BASE_URL}    http://127.0.0.1:5001

*** Keywords ***
Avaa pelisivu
    New Browser    browser=chromium    headless=True
    New Context
    New Page    ${BASE_URL}

Aloita pelimuoto
    [Arguments]    ${pelimuoto}
    Select Options By    id=pelimuoto    value    ${pelimuoto}
    Click    button >> text=Aloita peli
