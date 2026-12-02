---
aliases:
  - "P7 prototypy interfejsu"
  - "prototyp interfejsu ZPI"
  - "po P7"
  - "prototypy PU ZPI-Hub"
title: "P7 – Prototypy interfejsu dla przypadków użycia (ZPI-Hub)"
date: 2026-11-24
course: Projektowanie Oprogramowania
stage: Etap II – P7
form: "Prototypy (rysunki / dowolne narzędzie)"
tags: [uniwersytet, po, zpi, p7, prototypy, interfejs, wireframe, przewodnik-stylu]
---

# P7 – Prototypy interfejsu

> [!INFO] Zakres zadania
> - **PU:** UC2_5, UC6_1, UC6_3, UC6_5 (te same co P6)
> - **Punktacja:** wątki główne **3 pkt/PU**; wątki alternatywne **+2 pkt/PU**; reguły przewodnika stylu **+2,5 pkt**
> - **Forma:** rysunki odręczne lub dowolne narzędzie (Figma, Visual Paradigm, NetBeans — prototyp ewolucyjny)
> - **Forma prototypów w notatce:** PlantUML **Salt** (wireframe; renderuje się w Obsidian/PlantUML)
> - **Zasady (z zajęć):** punkt startu, mapa nawigacji przy wielu oknach, **layout > typografia**, **przykładowe dane** w formularzach, zakres wątków steruje punktacją.

---

## 1. Punkt startu i mapa nawigacji

**Zasada 1 — startujemy od miejsca, w którym użytkownik wyraża intencję** (pulpit / menu), a nie od ekranu docelowego.

**Zasada 2 — przy wielu oknach pokazujemy mapę nawigacji** (maszyna stanu).

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Logowanie: otwarcie aplikacji

  Logowanie --> Pulpit: poprawne logowanie
  Pulpit --> Logowanie: [Wyloguj]

  Pulpit --> Harmonogram: kafel Harmonogram (Członek / Promotor)
  Harmonogram --> Pulpit: [Wróć do pulpitu]
  Harmonogram --> Logowanie: [Wyloguj]

  Pulpit --> MojeProjekty: kafel Moje projekty (Recenzent)
  MojeProjekty --> KartaProjektu: wybór Projektu
  MojeProjekty --> Pulpit: [Anuluj] — rezygnacja
  MojeProjekty --> Logowanie: [Wyloguj]
  KartaProjektu --> MojeProjekty: [Zapisz oceny cząstkowe] — zapis i powrót
  KartaProjektu --> MojeProjekty: [Anuluj] — bez zapisu

  Pulpit --> MojeOceny: kafel Moje oceny (Członek / Promotor)
  MojeOceny --> Pulpit: [Wróć do pulpitu]
  MojeOceny --> Logowanie: [Wyloguj]

  Pulpit --> Kryteria: kafel Kryteria oceniania (Przewodniczący RN)
  Kryteria --> FormularzKryterium: [Dodaj kryterium]
  Kryteria --> Kryteria: [Opublikuj] — statusy opublikowane
  Kryteria --> Pulpit: [Anuluj] — rezygnacja
  Kryteria --> Logowanie: [Wyloguj]
  FormularzKryterium --> Kryteria: [Zapisz] — zapis i powrót
  FormularzKryterium --> Kryteria: [Anuluj] — bez zapisu

  state "Pulpit — kafle wg roli" as Pulpit
  state "Harmonogram Zespołów" as Harmonogram
  state "Kryteria oceniania" as Kryteria
  state "Formularz kryterium" as FormularzKryterium
  state "Moje projekty do oceny" as MojeProjekty
  state "Karta Projektu + formularz ocen" as KartaProjektu
  state "Moje oceny" as MojeOceny
```

**Mapy per rola (skrót):**
- **Członek Zespołu:** Logowanie → Pulpit → Harmonogram / Moje oceny.
- **Promotor:** Logowanie → Pulpit → Harmonogram / Moje oceny.
- **Recenzent:** Logowanie → Pulpit → Moje projekty do oceny → Karta Projektu (formularz ocen na Karcie) → Moje projekty do oceny.
- **Przewodniczący RN:** Logowanie → Pulpit → Kryteria oceniania → Formularz kryterium; publikacja na liście Kryteriów.

**Powroty:** każdy ekran ma jawnie opisane wyjście — ekrany szczegółowe wracają do nadrzędnego (`[Wróć]` / `[Anuluj]`), a `[Wyloguj]` z ekranów głównych prowadzi do Logowania. `[Anuluj]` realizuje P6-owe `Poinformowanie o rezygnacji` (stop) i wraca do ekranu nadrzędnego.

**Komunikaty z P6 (poza mapą):** P6 modeluje komunikaty jako akcje prezentacji, nie osobne ekrany, dlatego nie są stanami mapy. Są wyświetlane na bieżącym ekranie: `Harmonogram` (brak Zespołu / brak Dnia / spójność RB5, RB8), `Kryteria` (brak Rady Naukowej, brak Kryteriów do publikacji, potwierdzenie publikacji), `FormularzKryterium` (duplikat nazwy, waga poza 0–100, potwierdzenie zapisu), `MojeProjekty` (brak przydzielonych Projektów, brak uprawnień RB6, konflikt RB2, brak opublikowanych Kryteriów, blokada RB10), `KartaProjektu` (wartość poza skalą 0–5, potwierdzenie zapisu), `MojeOceny` (brak uprawnień Sponsor/Widz, informacja o niepełnym ocenieniu RB1). Wyjścia: `[OK]` / `[Wróć]` zgodnie z powrotami danego ekranu.

---

## 2. UC2_5 — Przeglądanie harmonogramu Zespołów

**Punkt startu:** Pulpit → kafel „Harmonogram" (Członek: „Mój zespół"; Promotor: „Moje zespoły").

### 2.1 Wątek główny — Członek Zespołu

> 🗺 **Mapa:** `Harmonogram` — wejście: `Pulpit` (kafel Harmonogram, Członek Zespołu); wyjścia: `Pulpit` ([Wróć do pulpitu]), `Logowanie` ([Wyloguj]).

```plantuml
@startsalt
{+
  <b>ZPI-Hub</b> | | Mikołaj P. | [Wyloguj]
  {/ Mój zespół | Pliki | Zgody | Harmonogram* }
  {
    <b>Mój Dzień Prezentacji</b>
    --
    Zespół : ZPI-Alpha
    Dzień  : 15.06.2026, godz. 10:30
    Edycja : 2025/2026
    --
  }
}
@endsalt
```

### 2.2 Wątek główny — Promotor

> 🗺 **Mapa:** `Harmonogram` (wariant Promotor) — wejście: `Pulpit` (kafel Harmonogram); wyjścia: `Pulpit` ([Wróć do pulpitu]), `Logowanie` ([Wyloguj]).

```plantuml
@startsalt
{+
  <b>ZPI-Hub</b> | | dr Nowak | [Wyloguj]
  {/ Moje zespoły | Pliki | Harmonogram* }
  {
    <b>Terminy Dni Prezentacji moich Zespołów</b>
    {#
      . | <b>Zespół</b> | <b>Dzień Prez.</b> | <b>Godz.</b> | <b>Edycja</b>
      . | ZPI-Alpha | 15.06.2026 | 10:30 | 2025/2026
      . | ZPI-Beta | 16.06.2026 | 12:00 | 2025/2026
    }
  }
}
@endsalt
```

### 2.3 Wątek alternatywny — brak Dnia Prezentacji

> 🗺 **Mapa:** `Harmonogram` — wariant komunikatu „brak Dnia Prezentacji"; wyjście: `Pulpit` ([Wróć do pulpitu]).

```plantuml
@startsalt
{+
  <b>ZPI-Hub</b> | | Mikołaj P. | [Wyloguj]
  {/ Mój zespół | Pliki | Zgody | Harmonogram* }
  {
    <b>Mój Dzień Prezentacji</b>
    --
    Dzień Prezentacji jeszcze nie został przypisany.
    Skontaktuj się ze Sponsorem.
    --
    [Wróć do pulpitu]
  }
}
@endsalt
```

**Przykładowe dane (mapowanie do modelu):** `ZespółProjektowy.nazwa="ZPI-Alpha"`, `DzieńPrezentacji.data=2026-06-15`, `godzina=10:30`, `Edycja=2025/2026`. Spójne z US-2.6/2.7, RB5, RB8.

---

## 3. UC6_1 — Kryteria Oceniania

**Punkt startu:** Pulpit (Przewodniczący RN) → kafel „Kryteria oceniania".

### 3.1 Wątek główny — lista kryteriów

> 🗺 **Mapa:** `Kryteria` — wejście: `Pulpit` (kafel Kryteria oceniania); wyjścia: `FormularzKryterium` ([Dodaj kryterium]), `Kryteria` ([Opublikuj]), `Pulpit` ([Anuluj]), `Logowanie` ([Wyloguj]).

```plantuml
@startsalt
{+
  <b>Kryteria oceniania — Edycja 2025/2026</b>
  [Dodaj kryterium] | | | [Opublikuj]
  {#
    . | <b>Nazwa</b> | <b>Opis</b> | <b>Waga</b> | <b>Status</b>
    . | Jakość merytoryczna | Ocena treści... | 40% | robocze
    . | Dokumentacja | Kompletność... | 30% | robocze
    . | Prezentacja | Sposób prezentacji | 30% | robocze
  }
}
@endsalt
```

### 3.2 Formularz dodawania kryterium

> 🗺 **Mapa:** `FormularzKryterium` — wejście: `Kryteria` ([Dodaj kryterium]); wyjścia: `Kryteria` ([Zapisz]), `Kryteria` ([Anuluj]).

```plantuml
@startsalt
{+
  <b>Nowe kryterium</b>
  {
    Nazwa* | "Jakość merytoryczna"
    Opis   | "Ocena treści merytorycznej..."
    Waga (%)* | "40"
  }
  --
  [Anuluj] | | [Zapisz]
}
@endsalt
```

### 3.3 Wątek alternatywny — duplikat / publikacja

> 🗺 **Mapa:** `FormularzKryterium` — wariant błędu walidacji (duplikat nazwy, waga poza 0–100); `Kryteria` — komunikat „brak Kryteriów do publikacji" po `[Opublikuj]`; pozostajemy na ekranie.

```plantuml
@startsalt
{
  {+
    <b>Komunikat</b>
    --
    Kryterium „Jakość merytoryczna" już istnieje
    w tej Edycji. Zmień nazwę.
    --
    [OK]
  }
  {+
    <b>Komunikat</b>
    --
    Brak Kryteriów do publikacji — dodaj
    co najmniej jedno kryterium.
    --
    [OK]
  }
}
@endsalt
```

**Przykładowe dane:** `KryteriumOceniania {nazwa, opis, waga=40, status=robocze}`. Publikacja → `status=opublikowane` (RB7). Spójne z US-6.1/6.2.

---

## 4. UC6_3 — Ocenianie Projektu

**Punkt startu:** Pulpit (Recenzent) → kafel „Moje projekty do oceny".

### 4.1 Wątek główny — lista przydzielonych Projektów

> 🗺 **Mapa:** `MojeProjekty` — wejście: `Pulpit` (kafel Moje projekty do oceny); wyjścia: `KartaProjektu` (wybór Projektu), `Pulpit` ([Anuluj] — rezygnacja), `Logowanie` ([Wyloguj]).

```plantuml
@startsalt
{+
  <b>Moje projekty do oceny — Recenzent: dr Nowak</b>
  {#
    . | <b>Projekt</b> | <b>Zespół</b> | <b>Dzień Prez.</b>
    . | System rezerwacji | ZPI-Alpha | 15.06 10:30
    . | Analiza sentymentu | ZPI-Beta | 16.06 12:00
  }
}
@endsalt
```

### 4.2 Karta Projektu + formularz ocen cząstkowych

> 🗺 **Mapa:** `KartaProjektu` — wejście: `MojeProjekty` (wybór Projektu); wyjścia: `MojeProjekty` ([Zapisz oceny cząstkowe]), `MojeProjekty` ([Anuluj]).

```plantuml
@startsalt
{+
  <b>Ocena: System rezerwacji (ZPI-Alpha)</b>
  --
  Ocena Finalna: — (nie wyznaczona)
  {#
    . | <b>Kryterium</b> | <b>Waga</b> | <b>Ocena</b> | <b>Komentarz</b>
    . | Jakość merytoryczna | 40% | "4.5" | "dobra..."
    . | Dokumentacja | 30% | "4.0" | "kompletna"
    . | Prezentacja | 30% | "5.0" | "jasna"
  }
  --
  [Zapisz oceny cząstkowe]
}
@endsalt
```

### 4.3 Wątek alternatywny — blokada po Ocena Finalna

> 🗺 **Mapa:** `MojeProjekty` — wariant komunikatu RB10 przed wejściem do `KartaProjektu`; wyjście: `MojeProjekty` ([Wróć do listy]).

```plantuml
@startsalt
{+
  <b>Komunikat</b>
  --
  Ocena Finalna została wyznaczona (4.5).
  Edycja Ocen Cząstkowych jest zablokowana (RB10).
  --
  [Wróć do listy]
}
@endsalt
```

**Przykładowe dane:** `OcenaCząstkowa {wartość=4.5, komentarz, dataWystawienia=2026-06-01}`; `KryteriumOceniania` opublikowane. Spójne z US-6.6–6.9, RB4, RB7, RB10.

---

## 5. UC6_5 — Przeglądanie ocen Projektu

**Punkt startu:** Pulpit (Członek / Promotor) → kafel „Moje oceny" / „Moje zespoły → Oceny".

### 5.1 Wątek główny — Członek Zespołu

> 🗺 **Mapa:** `MojeOceny` (wariant Członek Zespołu) — wejście: `Pulpit` (kafel Moje oceny); wyjścia: `Pulpit` ([Wróć do pulpitu]), `Logowanie` ([Wyloguj]).

```plantuml
@startsalt
{+
  <b>Moje oceny — Projekt: System rezerwacji</b>
  Ocena Finalna: 4.5 (zatwierdzona 20.06.2026)
  {#
    . | <b>Kryterium</b> | <b>Recenzent</b> | <b>Ocena</b> | <b>Data</b>
    . | Jakość merytoryczna | dr Nowak | 4.5 | 01.06
    . | Dokumentacja | dr Nowak | 4.0 | 01.06
    . | Prezentacja | dr Nowak | 5.0 | 01.06
  }
}
@endsalt
```

### 5.2 Wątek główny — Promotor (wiele Zespołów)

> 🗺 **Mapa:** `MojeOceny` (wariant Promotor — lista Zespołów) — wejście: `Pulpit` (kafel Moje oceny); wyjścia: `Pulpit` ([Wróć do pulpitu]), `Logowanie` ([Wyloguj]).

```plantuml
@startsalt
{+
  <b>Oceny moich Zespołów</b>
  {#
    . | <b>Zespół</b> | <b>Projekt</b> | <b>Ocena Finalna</b>
    . | ZPI-Alpha | System rezerwacji | 4.5
    . | ZPI-Beta | Analiza sentymentu | — (w toku)
  }
}
@endsalt
```

### 5.3 Wątek alternatywny — nie w pełni oceniony / brak dostępu

> 🗺 **Mapa:** `MojeOceny` — warianty komunikatów: „nie w pełni oceniony" (RB1) oraz „brak uprawnień" (Sponsor/Widz, US-1.7); pozostajemy na ekranie / powrót do `Pulpit`.

```plantuml
@startsalt
{
  {+
    <b>Komunikat</b>
    --
    Ocena Finalna jeszcze nie została wyznaczona.
    Projekt nie jest w pełni oceniony (RB1).
    --
    [OK]
  }
  {+
    <b>Komunikat</b>
    --
    Brak uprawnień do przeglądania ocen
    (Sponsor / Widz — US-1.7).
    --
    [OK]
  }
}
@endsalt
```

**Przykładowe dane:** `OcenaFinalna {wartość=4.5, dataWyznaczenia=2026-06-20, zatwierdzona=true}`; `OcenaCząstkowa*`. Spójne z US-6.13/6.14, RB1, RB10.

---

## 6. Reguły przewodnika stylu (+2,5 pkt)

> Prototyp podstawowy pomija typografię (zasada z zajęć). **Te reguły to osobny bonus** — wskazanie przewodnika stylu dla wątków alternatywnych.

| # | Obszar | Reguła |
| :--- | :--- | :--- |
| 1 | **Siatka** | Siatka 8 px; marginesy 16/24 px; odstępy między sekcjami 24 px. |
| 2 | **Typografia** | Jedna rodzina; H1 24 px / H2 18 px / body 14 px; waga 600 dla nagłówków. |
| 3 | **Kolory** | `primary #1F6FEB`, `success #2E8B2E`, `warning #D4A017`, `danger #C0392B`; kontrast ≥ 4.5:1. |
| 4 | **Przyciski** | Jedna akcja główna na ekran (primary); „Anuluj" = secondary; „Usuń" = destructive + potwierdzenie. |
| 5 | **Formularze** | Label nad polem; walidacja inline przy polu; pole wymagane `*`; komunikaty błędów pod polem. |
| 6 | **Tabele** | Nagłówek sticky, wiersze zebra, sortowanie, paginacja; liczby wyrównane do prawej. |
| 7 | **Statusy** | Badge: `robocze`/`opublikowane`; `w pełni oceniony`/`w toku`; kolor + tekst (nie tylko kolor). |
| 8 | **Stany puste / błędy** | Krótki opis problemu + akcja naprawcza (np. „Skontaktuj się ze Sponsorem"). |
| 9 | **Dostępność** | Widoczny focus ring, `aria-label`, nawigacja klawiaturą, kontrast. |
| 10 | **Spójność** | Te same komponenty i nazwy akcji dla tych samych operacji w całym systemie. |

---

## 7. Spójność z modelem (checklist)

- [ ] Każde pole formularza odpowiada atrybutowi z modelu informacyjnego ([PO-P6-specyfikacja-pu-i-model-informacyjny](PO-P6-specyfikacja-pu-i-model-informacyjny.md)).
- [ ] Przykładowe dane są realistyczne (nie „lorem ipsum") i pokazują mapowanie do modelu.
- [ ] Punkt startu = miejsce wyrażenia intencji (pulpit/menu), nie ekran docelowy.
- [ ] Mapa nawigacji pokazana dla przepływów wielookienkowych.
- [ ] Każdy prototyp ma podpisany stan mapy (`🗺 Mapa`).
- [ ] Wątki główne pokryte prototypem; alternatywne — dodatkowo (punktacja).
- [ ] Reguły przewodnika stylu wskazane dla wątków alternatywnych (+2,5 pkt).

---

## 🔗 Powiązane

- [[PO-P6-specyfikacja-pu-i-model-informacyjny]] – specyfikacja i model informacyjny
- [[ucd]] – diagram przypadków użycia
- [[Etap2_szablon]] – historyjki US
- [[PO-etap2-scenariusze-model-informacyjny-i-prototypy-transkrypcja]] – wytyczne prototypów (punkt startu, mapa, dane)
