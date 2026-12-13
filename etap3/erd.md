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
        int id_dnia PK
        int edycja_id FK
        date data
        time godzina
    }
    ZESPOL_PROJEKTOWY {
        int id_zespolu PK
        int edycja_id FK
        int termin_prezentacji_id FK
        int pracownik_id FK "promotor"
        string nazwa
    }
    PROJEKT {
        int id_projektu PK
        int zespol_id FK
        int zespol_oceniajacy_id FK
        string tytul
    }
    STUDENT {
        int id_studenta PK
        int zespol_id FK
        string imie
        string nazwisko
    }
    ZGODA {
        int id_zgody PK
        int student_id FK
        int projekt_id FK
        boolean wyrazona
        date data_wyrazenia
    }
    PRACA {
        int id_pracy PK
        int projekt_id FK
        string nazwa_pliku
        date data_uploadu
    }

    MATERIALY_POMOCNICZE {
        int id_materialu PK
        int projekt_id FK
        enum typ_materalu "fiszka | prezentacja | plakat"
        string nazwa_pliku
        date data_uploadu
    }
    PRACOWNIK {
        int id_pracownika PK
        string imie
        string nazwisko
        string tytul
    }
    ROLA {
        int rola_id PK
        string nazwaRoli
    }
    ROLA_PRACOWNIKA {
        int id PK
        int id_edycji FK
        int id_pracownika FK
        int id_roli FK
    }
    RADA_NAUKOWA {
        int id_rady PK
        int pracownik_id FK "przewodniczący"
        int id_edycji FK
    }
    RADA_RECENZENT {
        int rada_id PK, FK
        int pracownik_id PK, FK "recenzent"
    }
    ZESPOL_OCENIAJACY {
        int id_zespolu_oceniajacego PK
        int id_rady FK
    }
    ZESPOL_OCENIAJACY_RECENZENT {
        int zespol_oceniajacy_id PK, FK
        int pracownik_id PK, FK "recenzent"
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
        int pracownik_id FK "recenzent"
        int projekt_id FK
        int kryterium_id FK
        decimal wartosc
        date data_wystawienia
        string komentarz
    }
    OCENA_FINALNA {
        int id_oceny_finalnej PK
        int projekt_id FK
        int przewodniczacy_id FK
        decimal wartosc
        date data_wyznaczenia
        boolean zatwierdzona
    }
    PROBLEM_ORGANIZACYJNY {
        int id_problemu PK
        int pracownik_id FK
        int czlonek_id FK
        string opis
        date data_zgloszenia
        string status
    }

    %% ── Wydarzenie i Edycje ─────────────────────────────────
    WYDARZENIE ||--o{ EDYCJA : "obejmuje"
    STATUS_EDYCJI ||--o{ EDYCJA : "określa"
    RADA_NAUKOWA |o--|{ EDYCJA : "jest określona w ramach"
    EDYCJA ||--o{ TERMIN_PREZENTACJI : "zawiera"
    EDYCJA ||--o{ ZESPOL_PROJEKTOWY : "obejmuje"
    STATUS_KRYTERIUM ||--o{ KRYTERIUM_OCENIANIA : "określa"

    %% ── Zespoły i Projekty ──────────────────────────────────
    ZESPOL_PROJEKTOWY ||--o| PROJEKT : "realizuje"
    ZESPOL_PROJEKTOWY ||--o{ STUDENT : "składa się z (3..5)"
    TERMIN_PREZENTACJI ||--o{ ZESPOL_PROJEKTOWY : "prezentuje w"
    PRACOWNIK ||--|{ ZESPOL_PROJEKTOWY : "opiekuje się"

    %% ── Pracownicy i role ───────────────────────────────────
    PRACOWNIK ||--o{ ROLA_PRACOWNIKA : "pełni rolę"
    ROLA_PRACOWNIKA }o--|| ROLA : "zawiera"
    ROLA_PRACOWNIKA }o--|| EDYCJA : "określa w ramach"

    %% ── Rada Naukowa i ocenianie ────────────────────────────
    RADA_NAUKOWA ||--|{ RADA_RECENZENT : "zawiera (2..*)"
    RADA_NAUKOWA ||--o{ PRACOWNIK : "kieruje"
    RADA_NAUKOWA ||--o{ ZESPOL_OCENIAJACY : "tworzy"
    PRACOWNIK ||--|{ RADA_RECENZENT : "należy do"
    ZESPOL_OCENIAJACY ||--|{ ZESPOL_OCENIAJACY_RECENZENT : "zawiera (2..*)"
    PRACOWNIK ||--|{ ZESPOL_OCENIAJACY_RECENZENT : "należy do"
    ZESPOL_OCENIAJACY ||--|{ PROJEKT : "ocenia"
    RADA_NAUKOWA ||--o{ KRYTERIUM_OCENIANIA : "wyznacza" 

    %% ── Oceny ───────────────────────────────────────────────
    PRACOWNIK ||--o{ OCENA_CZASTKOWA : "wystawia"
    KRYTERIUM_OCENIANIA ||--o{ OCENA_CZASTKOWA : "dotyczy"
    PROJEKT ||--o{ OCENA_CZASTKOWA : "dotyczy"
    PROJEKT ||--o| OCENA_FINALNA : "dotyczy"
    PRACOWNIK ||--o{ OCENA_FINALNA : "wyznacza" 

    %% ── Zgody ───────────────────────────────────────────────
    STUDENT ||--o{ ZGODA : "wyraża"
    PROJEKT ||--o{ ZGODA : "dotyczy"

    %% ── Pliki ───────────────────────────────────────────────
    PROJEKT ||--o{ PRACA : "zawiera"
    PROJEKT ||--o{ MATERIALY_POMOCNICZE : "zawiera"

    %% ── Zgłoszenia organizacyjne ────────────────────────────
    PRACOWNIK ||--o{ PROBLEM_ORGANIZACYJNY : "zgłasza"
    STUDENT ||--o{ PROBLEM_ORGANIZACYJNY : "zgłasza"
```