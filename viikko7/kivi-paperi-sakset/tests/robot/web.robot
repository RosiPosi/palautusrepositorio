*** Settings ***
Resource    resource.robot
Test Setup    Avaa pelisivu
Test Teardown    Close Browser

*** Test Cases ***
Aloitussivulla Voi Valita Pelimuodon
    Get Title    ==    Kivi, paperi ja sakset
    Get Text    body    *=    Aloita uusi peli
    Get Text    body    *=    Ihmistä vastaan

Pelaaja Vastaan Pelaaja Kirjaa Kierroksen Tuloksen
    Aloita pelimuoto    a
    Select Options By    id=ensimmainen_siirto    value    k
    Select Options By    id=toinen_siirto    value    s
    Click    button >> text=Pelaa kierros
    Get Text    body    *=    Pelaaja 1 voitti kierroksen!
    Get Text    section[aria-label="Pelitilanne"]    *=    Pelaaja 1 1

Tekoaly Pelaa Olemassa Olevalla Pelilogiikalla
    Aloita pelimuoto    b
    Select Options By    id=ensimmainen_siirto    value    k
    Click    button >> text=Pelaa kierros
    Get Text    body    *=    Tietokone voitti kierroksen!
    Get Text    section[aria-label="Pelitilanne"]    *=    Tietokone 1

Parannettu Tekoaly Pelaa Olemassa Olevalla Pelilogiikalla
    Aloita pelimuoto    c
    Select Options By    id=ensimmainen_siirto    value    k
    Click    button >> text=Pelaa kierros
    Get Text    body    *=    Kierros päättyi tasapeliin.
    Get Text    section[aria-label="Pelitilanne"]    *=    Tasapelit 1
