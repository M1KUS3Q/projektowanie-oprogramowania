---
aliases: [ucd, "PO ucd", "diagram przypadków użycia ZPI", "zpi use case", "use case diagram zpi"]
title: "ZPI-Hub – Diagram przypadków użycia (Etap II)"
date: 2026-11-04
course: Projektowanie Oprogramowania
stage: Etap II
tags: [uniwersytet, po, zpi, use-cases, diagram-przypadkow-uzycia, etap2, mermaid, epiki, pakiety]
---

# ZPI-Hub – Diagram przypadków użycia

> [!INFO] Historyjki: [[Etap2_szablon]].

Przypadki użycia pogrupowano w **8 pakietów** odpowiadających epikom z Etapu II. Zamiast jednego dużego diagramu każdy pakiet ma **własny diagram** (`systemBoundary … @{ type: package }`), dzięki czemu model jest czytelny i 1:1 z podziałem wymagań.

- **Numeracja**: `UCn_m` = przypadek `m` w pakiecie `n` (np. `UC3_2` → pakiet E3, przypadek 2).
- **Śledzenie**: każda etykieta przypadku kończy się identyfikatorami historyjek (`US-x.y`).
- **Warunki wstępne**: noty `note for …` na diagramach; celowo **bez** relacji `include`/`extend` (diagram UC nie modeluje przepływu).

## Mapowanie pakietów

| Pakiet | Epik (domena) | Przypadki użycia | Historyjki | Aktorzy |
| :--- | :--- | :--- | :--- | :--- |
| **E1** | Konta, role i dostęp do systemu | UC1_1–UC1_4 | US-1.1–US-1.5 (US-1.6, US-1.7 jako ograniczenia) | Niezalogowany, Zalogowany, Sponsor, Baza |
| **E2** | Wydarzenie, Edycje i Dni Prezentacji | UC2_1–UC2_6 | US-2.1–US-2.8 | Sponsor, Członek Zespołu, Promotor, Widz |
| **E3** | Zespoły Projektowe i Projekty | UC3_1–UC3_2 | US-3.1–US-3.6 | Sponsor, Członek Zespołu, Promotor |
| **E4** | Prace i Materiały Pomocnicze | UC4_1–UC4_2 | US-4.1–US-4.8 | Członek Zespołu, Promotor, Recenzent, Sponsor |
| **E5** | Zgody i publiczne udostępnianie | UC5_1–UC5_2 | US-5.1–US-5.6 | Członek Zespołu, Widz |
| **E6** | Ocena Projektów | UC6_1–UC6_5 | US-6.1–US-6.14 | Przewodniczący Rady Naukowej, Recenzent, Członek Zespołu, Promotor |
| **E7** | Archiwum i obsługa organizacyjna | UC7_1–UC7_4 | US-7.1–US-7.5 | Sponsor, Członek Zespołu, Pracownik |
| **E8** | Rozliczenie kursu | UC8_1 | US-8.1–US-8.2 | Koordynator Kursu |

## Aktorzy i hierarchia ról

Role dziedziczą uprawnienia po rolach nadrzędnych (`──▷`), dzięki czemu przypadek użycia podpinamy do najbardziej ogólnego aktora, a nie do kilku ról naraz.

```mermaid
usecase-beta
direction LR

actor Niezalogowany("Niezalogowany użytkownik / Widz")
actor Zalogowany("Zalogowany uczestnik")
actor Sponsor
actor Pracownik("Pracownik")
actor Czlonek("Członek Zespołu")
actor Promotor
actor Recenzent
actor Przewodniczacy("Przewodniczący Rady Naukowej")
actor Koordynator("Koordynator Kursu")
actor Baza("Zewnętrzna baza pracowników i studentów") <<External>>

Zalogowany --|> Niezalogowany
Sponsor --|> Zalogowany
Pracownik --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Recenzent --|> Pracownik
Przewodniczacy --|> Recenzent
Koordynator --|> Pracownik
```

- **Baza** to aktor zewnętrzny (system) — źródło danych przy imporcie kont (US-1.3).
- **Widz** to `Niezalogowany` użytkownik; publiczne treści (E5) są dostępne także wszystkim rolom zalogowanym przez dziedziczenie.

## E1. Konta, role i dostęp do systemu

Konta, logowanie i nadawanie ról w ramach Edycji. US-1.6 i US-1.7 to ograniczenia dostępu, modelowane jako noty.

```mermaid
usecase-beta
direction LR

actor Niezalogowany("Niezalogowany użytkownik / Widz")
actor Zalogowany("Zalogowany uczestnik")
actor Sponsor
actor Baza("Zewnętrzna baza pracowników i studentów") <<External>>

systemBoundary E1("E1. Konta, role i dostęp do systemu")@{ type: package }
  UC1_1("Logowanie — US-1.1")
  UC1_2("Wylogowanie — US-1.2")
  UC1_3("Zarządzanie kontami — US-1.3, US-1.4")
  UC1_4("Nadawanie ról w Edycji — US-1.5")
end

Zalogowany --|> Niezalogowany
Sponsor --|> Zalogowany

Niezalogowany --> UC1_1
Zalogowany --> UC1_2
Sponsor --> UC1_3
Baza --> UC1_3
Sponsor --> UC1_4

note for Zalogowany "US-1.6 — dostęp tylko w zakresie roli"
note for UC1_4 "Konto Pracownika + Edycja istnieją"
```

## E2. Wydarzenie, Edycje i Dni Prezentacji

Struktura wydarzenia, edycje, dni prezentacji i Rada Naukowa oraz przeglądanie terminarza i informacji publicznych.

```mermaid
usecase-beta
direction LR

actor Niezalogowany("Niezalogowany użytkownik / Widz")
actor Zalogowany("Zalogowany uczestnik")
actor Sponsor
actor Pracownik("Pracownik")
actor Czlonek("Członek Zespołu")
actor Promotor

systemBoundary E2("E2. Wydarzenie, Edycje i Dni Prezentacji")@{ type: package }
  UC2_1("Zarządzanie Wydarzeniem — US-2.1")
  UC2_2("Zarządzanie Edycjami — US-2.2, US-2.4")
  UC2_3("Zarządzanie Dniami Prezentacji — US-2.3")
  UC2_4("Powoływanie Rady Naukowej — US-2.5")
  UC2_5("Przeglądanie harmonogramu Zespołów — US-2.6, US-2.7")
  UC2_6("Przeglądanie informacji o Wydarzeniu — US-2.8")
end

Sponsor --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Pracownik --|> Zalogowany
Zalogowany --|> Niezalogowany

Sponsor --> UC2_1
Sponsor --> UC2_2
Sponsor --> UC2_3
Sponsor --> UC2_4
Czlonek --> UC2_5
Promotor --> UC2_5
Niezalogowany --> UC2_6

note for UC2_4 "≥ 2 Recenzentów w Edycji"
```

## E3. Zespoły Projektowe i Projekty

Rejestracja zespołów i projektów (Sponsor) oraz podgląd składu, opiekuna i terminu wystąpienia (Członek, Promotor).

```mermaid
usecase-beta
direction LR

actor Zalogowany("Zalogowany uczestnik")
actor Sponsor
actor Pracownik("Pracownik")
actor Czlonek("Członek Zespołu")
actor Promotor

systemBoundary E3("E3. Zespoły Projektowe i Projekty")@{ type: package }
  UC3_1("Zarządzanie Zespołami Projektowymi — US-3.1–US-3.4")
  UC3_2("Przeglądanie Zespołów Projektowych — US-3.5, US-3.6")
end

Sponsor --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Pracownik --|> Zalogowany

Sponsor --> UC3_1
Czlonek --> UC3_2
Promotor --> UC3_2

note for UC3_1 "Edycja + Członkowie + Promotor"
```

## E4. Prace i Materiały Pomocnicze

Przesyłanie i wersjonowanie plików Projektu (Członek) oraz przeglądanie prac przez Promotora, Recenzenta i Sponsora (US-4.8 należy tu, do domeny plików).

```mermaid
usecase-beta
direction LR

actor Zalogowany("Zalogowany uczestnik")
actor Sponsor
actor Pracownik("Pracownik")
actor Czlonek("Członek Zespołu")
actor Promotor
actor Recenzent

systemBoundary E4("E4. Prace i Materiały Pomocnicze")@{ type: package }
  UC4_1("Zarządzanie plikami Projektu — US-4.1–US-4.4, US-4.9")
  UC4_2("Przeglądanie plików Projektów — US-4.5–US-4.8")
end

Sponsor --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Recenzent --|> Pracownik
Pracownik --|> Zalogowany

Czlonek --> UC4_1
Promotor --> UC4_2
Recenzent --> UC4_2
Sponsor --> UC4_2
Sponsor --> UC4_1 
```

## E5. Zgody i publiczne udostępnianie

Zgody członków zespołu na publikację oraz publiczny dostęp Widza do udostępnionych Projektów.

```mermaid
usecase-beta
direction LR

actor Niezalogowany("Niezalogowany użytkownik / Widz")
actor Zalogowany("Zalogowany uczestnik")
actor Czlonek("Członek Zespołu")

systemBoundary E5("E5. Zgody i publiczne udostępnianie")@{ type: package }
  UC5_1("Zgody na publikację — US-5.1–US-5.3")
  UC5_2("Projekty udostępnione publicznie — US-5.4–US-5.6")
end

Czlonek --|> Zalogowany
Zalogowany --|> Niezalogowany

Czlonek --> UC5_1
Niezalogowany --> UC5_2

note for UC5_2 "Wszystkie zgody wyrażone (RB9)"
```

## E6. Ocena Projektów

Kryteria, zespoły oceniające, oceny cząstkowe i finalne oraz podgląd ocen przez zespoły i promotorów.

```mermaid
usecase-beta
direction LR

actor Zalogowany("Zalogowany uczestnik")
actor Pracownik("Pracownik")
actor Czlonek("Członek Zespołu")
actor Promotor
actor Recenzent
actor Przewodniczacy("Przewodniczący Rady Naukowej")

systemBoundary E6("E6. Ocena Projektów")@{ type: package }
  UC6_1("Kryteria Oceniania — US-6.1, US-6.2")
  UC6_2("Zespoły Oceniające — US-6.3–US-6.5")
  UC6_3("Ocenianie Projektu — US-6.6–US-6.9")
  UC6_4("Ocena Finalna — US-6.10–US-6.12")
  UC6_5("Przeglądanie ocen Projektu — US-6.13, US-6.14")
end

Czlonek --|> Zalogowany
Promotor --|> Pracownik
Recenzent --|> Pracownik
Przewodniczacy --|> Recenzent
Pracownik --|> Zalogowany

Przewodniczacy --> UC6_1
Przewodniczacy --> UC6_2
Recenzent --> UC6_3
Przewodniczacy --> UC6_4
Czlonek --> UC6_5
Promotor --> UC6_5

note for UC6_2 "Rada Naukowa (E2, UC2_4) + Kryteria (UC6_1)"
note for UC6_3 "Recenzent w Zespole Oceniającym (UC6_2)"
note for UC6_4 "Oceny Cząstkowe wprowadzone (UC6_3)"
note for UC6_5 "Ukryte dla Sponsora i Widza (US-1.7)"
```

## E7. Archiwum i obsługa organizacyjna

Zgłaszanie i obsługa problemów organizacyjnych, archiwizacja Edycji i kontrola organizacyjna.

```mermaid
usecase-beta
direction LR

actor Zalogowany("Zalogowany uczestnik")
actor Sponsor
actor Pracownik("Pracownik")
actor Czlonek("Członek Zespołu")

systemBoundary E7("E7. Archiwum i obsługa organizacyjna")@{ type: package }
  UC7_1("Zgłaszanie problemów organizacyjnych — US-7.1, US-7.2")
  UC7_2("Obsługa problemów organizacyjnych — US-7.3")
  UC7_3("Archiwizacja Edycji — US-7.4")
  UC7_4("Kontrola organizacyjna Edycji — US-7.5")
end

Czlonek --|> Zalogowany
Pracownik --|> Zalogowany
Sponsor --|> Zalogowany

Czlonek --> UC7_1
Pracownik --> UC7_1
Sponsor --> UC7_2
Sponsor --> UC7_3
Sponsor --> UC7_4

note for UC7_3 "Edycja zakończona, oceny zatwierdzone"
```

## E8. Rozliczenie kursu

Zestawienie i eksport Ocen Finalnych do systemów uczelnianych.

```mermaid
usecase-beta
direction LR

actor Zalogowany("Zalogowany uczestnik")
actor Pracownik("Pracownik")
actor Koordynator("Koordynator Kursu")

systemBoundary E8("E8. Rozliczenie kursu")@{ type: package }
  UC8_1("Rozliczenie kursu — US-8.1, US-8.2")
end

Koordynator --|> Pracownik
Pracownik --|> Zalogowany

Koordynator --> UC8_1

note for UC8_1 "Oceny Finalne zatwierdzone (UC6_4)"
```
