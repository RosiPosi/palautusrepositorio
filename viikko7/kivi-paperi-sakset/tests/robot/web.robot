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

Peli Jatkuu Kunnes Kolme Voittoa Ja Kahden Voiton Johto Täyttyvät
    Aloita pelimuoto    a
    Pelaa Kierros    k    s
    Pelaa Kierros    p    k
    Pelaa Kierros    s    k
    Pelaa Kierros    p    s
    Pelaa Kierros    k    s
    Get Text    section[aria-label="Pelitilanne"]    *=    Pelaaja 1 3
    Get Text    section[aria-label="Pelitilanne"]    *=    Pelaaja 2 2
    Get Text    body    *=    Pelaa kierros
    Pelaa Kierros    k    s
    Get Text    body    *=    Pelaaja 1 voitti pelin!
    Get Element Count    button >> text=Pelaa kierros    ==    0
    Get Text    body    *=    Aloita uusi peli

Pelaaja Kaksi Voi Voittaa Ja Paattaa Pelin
    Aloita pelimuoto    a
    Pelaa Kierros    s    k
    Pelaa Kierros    s    k
    Pelaa Kierros    s    k
    Get Text    body    *=    Pelaaja 2 voitti pelin!
    Get Element Count    button >> text=Pelaa kierros    ==    0

Tekoaly Voi Voittaa Ja Paattaa Pelin
    Aloita pelimuoto    b
    Pelaa Tekoalykierros    k
    Pelaa Tekoalykierros    p
    Pelaa Tekoalykierros    s
    Get Text    body    *=    Tietokone voitti pelin!
    Get Element Count    button >> text=Pelaa kierros    ==    0

*** Keywords ***
Pelaa Kierros
    [Arguments]    ${eka}    ${toka}
    Select Options By    id=ensimmainen_siirto    value    ${eka}
    Select Options By    id=toinen_siirto    value    ${toka}
    Click    button >> text=Pelaa kierros

Pelaa Tekoalykierros
    [Arguments]    ${siirto}
    Select Options By    id=ensimmainen_siirto    value    ${siirto}
    Click    button >> text=Pelaa kierros
