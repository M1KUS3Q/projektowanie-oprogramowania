---
aliases:
  - "ERD ZPI-Hub"
  - "schemat bazy ZPI-Hub"
  - "PO etap 3 ERD"
title: "ERD – schemat bazy danych ZPI-Hub (Etap III)"
date: 2026-12-02
course: Projektowanie Oprogramowania
stage: Etap III – Implementacja
tags: [uniwersytet, po, zpi, etap3, erd, baza-danych, mermaid, orm]
---

```mermaid
erDiagram
    %% ── Encje ───────────────────────────────────────────────
    WYDARZENIE {
        int id_wydarzenia PK
        string nazwa
    }
    STATUS_EDYCJI {
        int id_statusu PK
        string nazwa
    }
    EDYCJA {
        int id_edycji PK
        int wydarzenie_id FK
        int status_edycji_id FK
        string rok_akademicki
        date data_rozpoczecia
        date data_zakonczenia
    }
    TERMIN_PREZENTACJI {
        int id_terminu PK
        int edycja_id FK
        date data
        time godzina
    }
    ZESPOL_PROJEKTOWY {
        int id_zespolu PK
        int edycja_id FK
        int termin_prezentacji_id FK "opcjonalny - przypisywany później"
        int uzytkownik_id FK "promotor"
        string nazwa
    }
    PROJEKT {
        int id_projektu PK
        int zespol_id FK
        int zespol_oceniajacy_id FK "opcjonalny - przypisywany później"
        string tytul
    }
    ZESPOL_STUDENT {
        int zespol_id PK, FK
        int uzytkownik_id PK, FK "student"
    }
    ZGODA {
        int id_zgody PK
        int uzytkownik_id FK "student"
        int projekt_id FK
        boolean wyrazona
        date data_wyrazenia
    }
    PRACA {
        int id_pracy PK
        int projekt_id FK "unikalny"
        string nazwa_pliku
        date data_uploadu
    }
    TYP_MATERIALU {
        int id_typu PK
        string nazwa "fiszka | prezentacja | plakat | ..."
    }
    MATERIAL_POMOCNICZY {
        int id_materialu PK
        int projekt_id FK
        int typ_materialu_id FK
        string nazwa_pliku
        date data_uploadu
    }
    UZYTKOWNIK {
        int id_uzytkownika PK
        string imie
        string nazwisko
        
        %% czy uzytkownik zalogowal sie pierwszy raz, tzn czy ma juz swoje haslo itp
        boolean czy_aktywowany
    }
    ROLA {
        int id_roli PK
        string nazwa_roli "student | promotor | przewodniczący | recenzent | ..."
    }
    ROLA_UZYTKOWNIKA {
        int edycja_id PK, FK
        int uzytkownik_id PK, FK
        int rola_id PK, FK
    }
    RADA_NAUKOWA {
        int id_rady PK
        int uzytkownik_id FK "przewodniczący"
        int edycja_id FK
    }
    RADA_RECENZENT {
        int rada_id PK, FK
        int uzytkownik_id PK, FK "recenzent"
    }
    ZESPOL_OCENIAJACY {
        int id_zespolu_oceniajacego PK
        int rada_id FK
    }
    ZESPOL_OCENIAJACY_RECENZENT {
        int zespol_oceniajacy_id PK, FK
        int uzytkownik_id PK, FK "recenzent"
    }
    KRYTERIUM_OCENIANIA {
        int id_kryterium PK
        int rada_id FK
        int status_kryterium_id FK
        string nazwa
        string opis
        decimal waga
    }
    STATUS_KRYTERIUM {
        int id_statusu PK
        string nazwa
    }
    OCENA_CZASTKOWA {
        int id_oceny_czastkowej PK
        int uzytkownik_id FK "recenzent"
        int projekt_id FK
        int kryterium_id FK
        decimal wartosc
        date data_wystawienia
        string komentarz
    }
    OCENA_FINALNA {
        int id_oceny_finalnej PK
        int projekt_id FK
        int uzytkownik_id FK "przewodniczący"
        decimal wartosc
        date data_wyznaczenia
        boolean zatwierdzona
    }
    STATUS_PROBLEMU {
        int id_statusu PK
        string nazwa
    }
    PROBLEM_ORGANIZACYJNY {
        int id_problemu PK
        int edycja_id FK
        int uzytkownik_id FK "zgłaszający"
        int status_problemu_id FK
        string opis
        date data_zgloszenia
    }
 
    %% ── Wydarzenie i Edycje ─────────────────────────────────
    WYDARZENIE ||--o{ EDYCJA : "obejmuje"
    STATUS_EDYCJI ||--o{ EDYCJA : "określa"
    EDYCJA ||--o| RADA_NAUKOWA : "jest określona w ramach"
    EDYCJA ||--o{ TERMIN_PREZENTACJI : "zawiera"
    EDYCJA ||--o{ ZESPOL_PROJEKTOWY : "obejmuje"
    STATUS_KRYTERIUM ||--o{ KRYTERIUM_OCENIANIA : "określa"
 
    %% ── Zespoły i Projekty ──────────────────────────────────
    ZESPOL_PROJEKTOWY ||--o| PROJEKT : "realizuje"
    TERMIN_PREZENTACJI |o--o{ ZESPOL_PROJEKTOWY : "prezentuje w"
    UZYTKOWNIK ||--o{ ZESPOL_PROJEKTOWY : "opiekuje się (promotor)"
 
    %% ── Zespół - studenci ───────────────────────────────────
    ZESPOL_PROJEKTOWY ||--|{ ZESPOL_STUDENT : "składa się z"
    UZYTKOWNIK ||--o{ ZESPOL_STUDENT : "uczestniczy (student)"
 
    %% ── Użytkownicy i role ──────────────────────────────────
    UZYTKOWNIK ||--o{ ROLA_UZYTKOWNIKA : "pełni rolę"
    ROLA ||--o{ ROLA_UZYTKOWNIKA : "określa rolę"
    EDYCJA ||--o{ ROLA_UZYTKOWNIKA : "wyznacza ramy"
 
    %% ── Rada Naukowa i ocenianie ────────────────────────────
    RADA_NAUKOWA ||--|{ RADA_RECENZENT : "zawiera (2..*)"
    UZYTKOWNIK ||--o{ RADA_NAUKOWA : "kieruje (przewodniczący)"
    RADA_NAUKOWA ||--o{ ZESPOL_OCENIAJACY : "tworzy"
    UZYTKOWNIK ||--o{ RADA_RECENZENT : "należy do"
    ZESPOL_OCENIAJACY ||--|{ ZESPOL_OCENIAJACY_RECENZENT : "zawiera (2..*)"
    UZYTKOWNIK ||--o{ ZESPOL_OCENIAJACY_RECENZENT : "należy do"
    ZESPOL_OCENIAJACY |o--o{ PROJEKT : "ocenia"
    RADA_NAUKOWA ||--o{ KRYTERIUM_OCENIANIA : "wyznacza"
 
    %% ── Oceny ───────────────────────────────────────────────
    UZYTKOWNIK ||--o{ OCENA_CZASTKOWA : "wystawia (recenzent)"
    KRYTERIUM_OCENIANIA ||--o{ OCENA_CZASTKOWA : "dotyczy"
    PROJEKT ||--o{ OCENA_CZASTKOWA : "dotyczy"
    PROJEKT ||--o| OCENA_FINALNA : "dotyczy"
    UZYTKOWNIK ||--o{ OCENA_FINALNA : "wyznacza (przewodniczący)"
 
    %% ── Zgody ───────────────────────────────────────────────
    UZYTKOWNIK ||--o{ ZGODA : "wyraża (student)"
    PROJEKT ||--o{ ZGODA : "dotyczy"
 
    %% ── Pliki ───────────────────────────────────────────────
    PROJEKT ||--o| PRACA : "zawiera"
    PROJEKT ||--o{ MATERIAL_POMOCNICZY : "zawiera"
    TYP_MATERIALU ||--o{ MATERIAL_POMOCNICZY : "określa typ"
 
    %% ── Zgłoszenia organizacyjne ────────────────────────────
    UZYTKOWNIK ||--o{ PROBLEM_ORGANIZACYJNY : "zgłasza"
    EDYCJA ||--o{ PROBLEM_ORGANIZACYJNY : "dotyczy"
    STATUS_PROBLEMU ||--o{ PROBLEM_ORGANIZACYJNY : "określa"
```