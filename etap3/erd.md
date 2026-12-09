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

# ERD – schemat bazy danych ZPI-Hub (Etap III)

> [!INFO] Podstawa opracowania
> - **Model domenowy** – [etap1/diagram.md](../etap1/diagram.md)
> - **Model informacyjny (obowiązujący)** – [PO-P6-specyfikacja-pu-i-model-informacyjny](../etap2/PO-P6-specyfikacja-pu-i-model-informacyjny.md), sekcja 4
> - **Pola interfejsu** – [PO-P7-prototypy-interfejsu](../etap2/PO-P7-prototypy-interfejsu.md)
> - **Wytyczne etapu III** – [PO-etap3-baza-danych-orm-i-repozytorium-transkrypcja](PO-etap3-baza-danych-orm-i-repozytorium-transkrypcja.md)
>
> Diagram jest mapowaniem **modelu informacyjnego z etapu II** na model relacyjny. Zachowano wszystkie klasy modelu; uszczegółowiono klucze, krotności i tabele pośrednie.

## 1. Założenia mapowania relacyjnego

| Zagadnienie | Przyjęte rozwiązanie |
| :--- | :--- |
| **Klucze główne** | Sztuczne (`int`, identity/sequence) — model domenowy nie definiuje kluczy naturalnych. |
| **Dziedziczenie `Pracownik`** | *Joined-table inheritance*: tabela bazowa `PRACOWNIK`, tabele ról `PROMOTOR`, `RECENZENT`, `KOORDYNATOR_KURSU` współdzielą PK z `PRACOWNIK`; `PRZEWODNICZACY_RADY_NAUKOWEJ` dziedziczy po `RECENZENT`. |
| **Asocjacje 1:1** | FK po stronie „wiele → jeden” + ograniczenie `UNIQUE` (np. `PROJEKT.zespol_id`, `OCENA_FINALNA.projekt_id`). |
| **Asocjacje 1:N** | FK po stronie „wiele” (np. `EDYCJA` → `DZIEN_PREZENTACJI`, `ZESPOL_PROJEKTOWY` → `CZLONEK_ZESPOLU`). |
| **Asocjacje M:N** | Tabele pośrednie: `RADA_RECENZENT`, `ZESPOL_OCENIAJACY_RECENZENT`. |
| **Klasa asocjacyjna `Zgoda`** | Osobna tabela `ZGODA` (zastępuje asocjację `CzłonekZespołu – Projekt` z etapu I). |
| **Enumy** | Słowniki `STATUS_EDYCJI` i `STATUS_KRYTERIUM`; alternatywnie natywne typy enum w PostgreSQL/Oracle. |
| **Wartość `w_pelni_oceniony`** | Kolumna cache’owana; źródłem prawdy pozostaje zbiór `OCENA_CZASTKOWA` (RB1). |
| **Pliki** | W bazie tylko metadane (`nazwa_pliku`, `data_uploadu`); treść plików w magazynie plików. |

## 2. Diagram ERD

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
        int rada_naukowa_id FK
        int status_edycji_id FK
        string rok_akademicki
        date data_rozpoczecia
        date data_zakonczenia
    }
    DZIEN_PREZENTACJI {
        int id_dnia PK
        int edycja_id FK
        date data
        time godzina
    }
    ZESPOL_PROJEKTOWY {
        int id_zespolu PK
        int edycja_id FK
        int dzien_prezentacji_id FK
        int promotor_id FK
        string nazwa
    }
    PROJEKT {
        int id_projektu PK
        int zespol_id FK
        int zespol_oceniajacy_id FK
        string tytul
        boolean w_pelni_oceniony
    }
    CZLONEK_ZESPOLU {
        int id_czlonka PK
        int zespol_id FK
        string imie
        string nazwisko
    }
    ZGODA {
        int id_zgody PK
        int czlonek_id FK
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
    }
    RADA_RECENZENT {
        int rada_id PK, FK
        int pracownik_id PK, FK
    }
    ZESPOL_OCENIAJACY {
        int id_zespolu_oceniajacego PK
        int przewodniczacy_id FK
    }
    ZESPOL_OCENIAJACY_RECENZENT {
        int zespol_oceniajacy_id PK, FK
        int pracownik_id PK, FK
    }
    KRYTERIUM_OCENIANIA {
        int id_kryterium PK
        int edycja_id FK
        int przewodniczacy_id FK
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
        int recenzent_id FK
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
    RADA_NAUKOWA |o--|{ EDYCJA : "posiada"
    EDYCJA ||--o{ DZIEN_PREZENTACJI : "zawiera"
    EDYCJA ||--o{ ZESPOL_PROJEKTOWY : "obejmuje"
    EDYCJA ||--o{ KRYTERIUM_OCENIANIA : "ma"
    STATUS_KRYTERIUM ||--o{ KRYTERIUM_OCENIANIA : "określa"

    %% ── Zespoły i Projekty ──────────────────────────────────
    ZESPOL_PROJEKTOWY ||--o| PROJEKT : "realizuje"
    ZESPOL_PROJEKTOWY ||--o{ CZLONEK_ZESPOLU : "składa się z (3..5)"
    DZIEN_PREZENTACJI ||--o{ ZESPOL_PROJEKTOWY : "prezentuje w"
    PROMOTOR ||--|{ ZESPOL_PROJEKTOWY : "opiekuje się"

    %% ── Pracownicy i role ───────────────────────────────────
    PRACOWNIK ||--o{ ROLA_PRACOWNIKA : "pełni rolę"
    ROLA_PRACOWNIKA }o--|| ROLA : "zawiera"
    ROLA_PRACOWNIKA }o--|| EDYCJA : "określa w ramach"

    %% ── Rada Naukowa i ocenianie ────────────────────────────
    PRACOWNIK ||--|{ RADA_NAUKOWA : "kieruje %%przewodniczacy rady" 
    RADA_NAUKOWA ||--|{ RADA_RECENZENT : "zawiera (2..*)"
    RECENZENT ||--|{ RADA_RECENZENT : "należy do" 
    PRACOWNIK ||--|{ ZESPOL_OCENIAJACY : "dobiera %%przewodniczacy rady" 
    ZESPOL_OCENIAJACY ||--|{ ZESPOL_OCENIAJACY_RECENZENT : "zawiera (2..*)"
    RECENZENT ||--|{ ZESPOL_OCENIAJACY_RECENZENT : "należy do"
    ZESPOL_OCENIAJACY ||--|{ PROJEKT : "ocenia"
    PRACOWNIK ||--o{ KRYTERIUM_OCENIANIA : "wyznacza %%przewodniczacy rady" 

    %% ── Oceny ───────────────────────────────────────────────
    RECENZENT ||--o{ OCENA_CZASTKOWA : "wystawia"
    KRYTERIUM_OCENIANIA ||--o{ OCENA_CZASTKOWA : "dotyczy"
    PROJEKT ||--o{ OCENA_CZASTKOWA : "dotyczy"
    PROJEKT ||--o| OCENA_FINALNA : "dotyczy"
    PRACOWNIK ||--o{ OCENA_FINALNA : "wyznacza %%przewodniczacy rady" 

    %% ── Zgody ───────────────────────────────────────────────
    CZLONEK_ZESPOLU ||--o{ ZGODA : "wyraża"
    PROJEKT ||--o{ ZGODA : "dotyczy"

    %% ── Pliki ───────────────────────────────────────────────
    PROJEKT ||--o{ PRACA : "zawiera"
    PROJEKT ||--o{ MATERIALY_POMOCNICZE : "zawiera"

    %% ── Zgłoszenia organizacyjne ────────────────────────────
    PRACOWNIK ||--o{ PROBLEM_ORGANIZACYJNY : "zgłasza"
    CZLONEK_ZESPOLU ||--o{ PROBLEM_ORGANIZACYJNY : "zgłasza"
```

> [!NOTE] Wartości słowników
> - `STATUS_EDYCJI.nazwa`: `trwajaca`, `zakonczona`, `zarchiwizowana`.
> - `STATUS_KRYTERIUM.nazwa`: `robocze`, `opublikowane`.
> - `PROBLEM_ORGANIZACYJNY` dopuszcza dokładnie jednego zgłaszającego — `pracownik_id` **albo** `czlonek_id` (XOR; ograniczenie aplikacyjne/CHECK).

## 3. Mapowanie klas na tabele

| Tabela | Klasa źródłowa (etap II) | Klucz główny | Uwagi |
| :--- | :--- | :--- | :--- |
| `WYDARZENIE` | Wydarzenie | `id_wydarzenia` | `sponsor_id` – FK + `UNIQUE`. |
| `STATUS_EDYCJI` | StatusEdycji (enum) | `id_statusu` | Słownik statusów Edycji. |
| `EDYCJA` | Edycja | `id_edycji` | `rok_akademicki`, daty, status, FK do Wydarzenia i Rady Naukowej. |
| `DZIEN_PREZENTACJI` | DzieńPrezentacji | `id_dnia` | `data` + `godzina`. |
| `ZESPOL_PROJEKTOWY` | ZespółProjektowy | `id_zespolu` | FK do Edycji, Dnia Prezentacji i Promotora; `nazwa`. |
| `PROJEKT` | Projekt | `id_projektu` | 1:1 z Zespołem (`zespol_id` UNIQUE); FK do Zespołu Oceniającego; `w_pelni_oceniony`. |
| `CZLONEK_ZESPOLU` | CzłonekZespołu | `id_czlonka` | `imie`, `nazwisko`; 3–5 członków na zespół (reguła). |
| `ZGODA` | Zgoda | `id_zgody` | Zastępuje asocjację M:N Członek–Projekt; `UNIQUE(czlonek_id, projekt_id)`. |
| `PRACA` | Praca | `id_pracy` | 1:1 z Projektem (`projekt_id` UNIQUE). |
| `MATERIALY_POMOCNICZE` | MateriałyPomocnicze | `id_materialow` | 1:1 z Projektem (`projekt_id` UNIQUE). |
| `FISZKA` | Fiszka | `id_fiszki` | 1:1 z Materiałami (`materialy_id` UNIQUE). |
| `PREZENTACJA` | Prezentacja | `id_prezentacji` | 1:1 z Materiałami (`materialy_id` UNIQUE). |
| `PLAKAT` | Plakat | `id_plakatu` | 1:1 z Materiałami (`materialy_id` UNIQUE). |
| `PRACOWNIK` | Pracownik | `id_pracownika` | `imie`, `nazwisko`, `tytul`. |
| `PROMOTOR` | Promotor | `pracownik_id` | Podtyp Pracownika (PK = FK). |
| `RECENZENT` | Recenzent | `pracownik_id` | Podtyp Pracownika (PK = FK). |
| `KOORDYNATOR_KURSU` | KoordynatorKursu | `pracownik_id` | Podtyp Pracownika (PK = FK). |
| `PRZEWODNICZACY_RADY_NAUKOWEJ` | PrzewodniczącyRadyNaukowej | `recenzent_id` | Podtyp Recenzenta (PK = FK). |
| `RADA_NAUKOWA` | RadaNaukowa | `id_rady` | Powoływana w Edycji. |
| `RADA_RECENZENT` | asocjacja Rada–Recenzent | `(rada_id, recenzent_id)` | M:N; min. 2 recenzentów w Radzie. |
| `ZESPOL_OCENIAJACY` | ZespółOceniający | `id_zespolu_oceniajacego` | FK do Przewodniczącego. |
| `ZESPOL_OCENIAJACY_RECENZENT` | asocjacja ZespółOceniający–Recenzent | `(zespol_oceniajacy_id, recenzent_id)` | M:N; min. 2 recenzentów. |
| `KRYTERIUM_OCENIANIA` | KryteriumOceniania | `id_kryterium` | FK do Edycji, Przewodniczącego i Statusu; `UNIQUE(edycja_id, nazwa)`. |
| `STATUS_KRYTERIUM` | StatusKryterium (enum) | `id_statusu` | Słownik statusów Kryterium. |
| `OCENA_CZASTKOWA` | OcenaCząstkowa | `id_oceny_czastkowej` | FK do Recenzenta, Projektu i Kryterium; `UNIQUE(recenzent_id, projekt_id, kryterium_id)` (RB4). |
| `OCENA_FINALNA` | OcenaFinalna | `id_oceny_finalnej` | FK do Projektu (`UNIQUE`) i Przewodniczącego. |
| `PROBLEM_ORGANIZACYJNY` | ProblemOrganizacyjny | `id_problemu` | Zgłaszający: Pracownik albo Członek Zespołu (XOR). |

## 4. Ograniczenia i reguły biznesowe

| Reguła | Realizacja w schemacie |
| :--- | :--- |
| **RB1** – projekt w pełni oceniony | `PROJEKT.w_pelni_oceniony` jako wartość pochodna; wyliczana z `OCENA_CZASTKOWA` (trigger lub warstwa aplikacji). |
| **RB2** – brak konfliktu Recenzent–Promotor | Reguła aplikacyjna/trigger; wymaga porównania `ZESPOL_PROJEKTOWY.promotor_id` z recenzentami `ZESPOL_OCENIAJACY_RECENZENT`. |
| **RB4** – jedna Ocena Cząstkowa na (Projekt, Kryterium, Recenzent) | `UNIQUE(recenzent_id, projekt_id, kryterium_id)` w `OCENA_CZASTKOWA`. |
| **RB5** – Dzień Prezentacji w tej samej Edycji co Zespół | `ZESPOL_PROJEKTOWY.edycja_id` i `DZIEN_PREZENTACJI.edycja_id`; spójność przez trigger / klucz złożony. |
| **RB6** – skład Zespołu Oceniającego z Rady Edycji | Reguła aplikacyjna/trigger. |
| **RB7** – Kryteria zgodne z Radą/Przewodniczącym | Powiązanie `KRYTERIUM_OCENIANIA.edycja_id` + `przewodniczacy_id`; weryfikacja aplikacyjna. |
| **RB8** – Dzień w granicach Edycji | `CHECK`/trigger: `data_rozpoczecia <= DZIEN_PREZENTACJI.data <= data_zakonczenia`. |
| **RB10** – Ocena Finalna po pełnym ocenieniu | Warunek aplikacyjny/trigger przed wstawieniem do `OCENA_FINALNA`. |
| Skład zespołu 3–5 osób | Trigger zliczający `CZLONEK_ZESPOLU` dla `zespol_id`. |
| Min. 2 recenzentów w Radzie i Zespole Oceniającym | Trigger zliczający wiersze tabel pośrednich. |
| Unikalna nazwa Kryterium w Edycji | `UNIQUE(edycja_id, nazwa)`. |
| Jedna Ocena Finalna na Projekt | `UNIQUE(projekt_id)` w `OCENA_FINALNA`. |
| Jedna Praca / jedne Materiały na Projekt | `UNIQUE(projekt_id)` w `PRACA` i `MATERIALY_POMOCNICZE`. |
| Jedna Zgoda na parę Członek–Projekt | `UNIQUE(czlonek_id, projekt_id)` w `ZGODA`. |

> [!WARNING] Czego ERD nie wyraża wprost
> Ograniczenia krotności `3..5` oraz `2..*` nie mają bezpośredniego odpowiednika w Mermaid/DDL — wymagają triggerów lub walidacji w warstwie aplikacji. Podobnie reguły RB2, RB6, RB7 i RB10 są regułami przekrojowymi (wiele tabel), więc egzekwuje je logika domenowa.

## 5. Poza zakresem niniejszego ERD

- **Uwierzytelnianie i konta** (`KONTO`, `SESJA`, hasła) — nie występują w modelu informacyjnym; do uzupełnienia na etapie implementacji (US-1.1–1.2).
- **Uprawnienia widokowe** Sponsora, Widza i Promotora (`przegląda`) — to reguły dostępu, a nie dane utrwalane w bazie.
- **`WIDZ`** — aktor publiczny bez własnych danych w modelu informacyjnym.
- **Treść plików** — przechowywana poza bazą (system plików / obiekt storage); w bazie tylko metadane.
- **Audyt i historia zmian** — opcjonalne tabele techniczne poza modelem domenowym.

## 🔗 Powiązane

- [Model domenowy – etap I](../etap1/diagram.md)
- [P6 – model informacyjny](../etap2/PO-P6-specyfikacja-pu-i-model-informacyjny.md)
- [P7 – prototypy interfejsu](../etap2/PO-P7-prototypy-interfejsu.md)
- [Transkrypcja etapu III – baza danych, ORM i repozytorium](PO-etap3-baza-danych-orm-i-repozytorium-transkrypcja.md)
