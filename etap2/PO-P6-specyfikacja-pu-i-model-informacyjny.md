---
aliases:
  - "P6 specyfikacja PU"
  - "P6 model informacyjny"
  - "po P6"
  - "specyfikacja przypadkow uzycia ZPI"
  - "model informacyjny ZPI-Hub"
title: "P6 – Specyfikacja przypadków użycia i model informacyjny (ZPI-Hub)"
date: 2026-11-24
course: Projektowanie Oprogramowania
stage: Etap II – P6
form: "Diagramy aktywności (7,5 pkt/PU)"
tags: [uniwersytet, po, zpi, p6, przypadki-uzycia, specyfikacja, diagram-aktywnosci, model-informacyjny, ocl]
---

Ja: przegladanie harmonogramu zespolow, ocenianie projektu
Miki: kryteria oceniania, przegladanie ocen

# P6 – Specyfikacja przypadków użycia i model informacyjny

> [!INFO] Zakres zadania
> - **Przypadki użycia (4):** UC2_5, UC6_1, UC6_3, UC6_5
> - **Forma specyfikacji:** diagramy aktywności (**7,5 pkt/PU**)
> - **Model informacyjny:** uszczegółowienie modelu domenowego (**10 pkt**)
> - **Zasada:** model informacyjny pozostaje **całościowy**; uszczegóławiamy tylko rozważane PU (klasy rozważane pokolorowane).

---

## 1. Mapowanie przypadków użycia

| UC | Nazwa | Historyjki | Aktorzy | Warunek wstępny |
| :--- | :--- | :--- | :--- | :--- |
| **UC2_5** | Przeglądanie harmonogramu Zespołów | US-2.6, US-2.7 | Członek Zespołu, Promotor | zalogowany użytkownik |
| **UC6_1** | Kryteria Oceniania | US-6.1, US-6.2 | Przewodniczący Rady Naukowej | Edycja z powołaną Radą Naukową |
| **UC6_3** | Ocenianie Projektu | US-6.6–US-6.9 | Recenzent | Recenzent w Zespole Oceniającym (UC6_2) |
| **UC6_5** | Przeglądanie ocen Projektu | US-6.13, US-6.14 | Członek Zespołu, Promotor | Projekt istnieje; dostęp wg roli (US-1.7) |

**Reguły powiązane:** RB1, RB2, RB4, RB5, RB6, RB7, RB8, RB10
 - **RB1 (Projekt w pełni oceniony)**  
 Projekt jest w pełni oceniony wtedy i tylko wtedy, gdy każdy Recenzent, którego zawiera Zespół Oceniający oceniający ten Projekt, wystawił Ocenę Cząstkową dotyczącą tego Projektu w każdym Kryterium Oceniania wyznaczonym przez Przewodniczącego Rady Naukowej, przez którego jest kierowana Rada Naukowa posiadana przez Edycję obejmującą Zespół Projektowy realizujący ten Projekt.
 - **RB2 (Brak konfliktu interesów Recenzenta i Promotora)**  
 Pracownik będący Promotorem, który opiekuje się Zespołem Projektowym, nie może być Recenzentem, którego zawiera Zespół Oceniający, który ocenia Projekt realizowany przez ten Zespół Projektowy.
 - **RB4 (Jednoznaczność Oceny Cząstkowej)**  
 Recenzent nie może wystawić więcej niż jednej Oceny Cząstkowej dotyczącej tego samego Projektu i tego samego Kryterium Oceniania.
 - **RB5 (Spójność przypisania Dnia Prezentacji do Edycji)**  
 Dzień Prezentacji, w którym prezentuje Zespół Projektowy, musi być zawarty w tej samej Edycji, która obejmuje ten Zespół Projektowy.
 - **RB6 (Spójność składu Zespołu Oceniającego z Edycją Projektu)**  
 Zespół Oceniający, który ocenia Projekt, może zawierać wyłącznie Recenzentów zawartych w Radzie Naukowej, którą posiada Edycja obejmująca Zespół Projektowy realizujący ten Projekt.
 - **RB7 (Spójność stosowanych Kryteriów Oceniania)**  
 Recenzent wystawiający Ocenę Cząstkową dotyczącą Projektu może stosować wyłącznie Kryteria Oceniania wyznaczone przez Przewodniczącego Rady Naukowej, przez którego jest kierowana Rada Naukowa zawierająca tego Recenzenta.
 - **RB8 (Spójność Dnia Prezentacji z terminem Edycji)**  
 Data Dnia Prezentacji nie może być wcześniejsza niż data rozpoczęcia Edycji ani późniejsza niż data zakończenia Edycji, która zawiera ten Dzień Prezentacji.
 - **RB10 (Warunek wstępny wyznaczenia Oceny Finalnej)**  
 Przewodniczący Rady Naukowej może wyznaczyć Ocenę Finalną dotyczącą Projektu tylko wtedy, gdy ten Projekt jest w pełni oceniony.

---

## 2. Specyfikacja wejścia/wyjścia per historyjka

> Każdy wiersz to jeden pin wejściowy/wyjściowy dopięty do typu z modelu informacyjnego. Wątki alternatywne podano na poziomie **tytułów** (zgodnie z P6).

### UC2_5 — Przeglądanie harmonogramu Zespołów

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-2.6** | `członek: CzłonekZespołu` (z sesji) | `zespół: ZespółProjektowy.nazwa`, `dzień: DzieńPrezentacji {data, godzina}` | RB5, RB8 | „Członek nie należy do żadnego Zespołu"; „Zespół bez przypisanego Dnia Prezentacji"; „Dzień poza granicami Edycji (RB8)" |
| **US-2.7** | `promotor: Promotor` (z sesji) | `lista: {ZespółProjektowy.nazwa, DzieńPrezentacji.data, godzina, Edycja}` | RB5, RB8 | „Promotor nie opiekuje się żadnym Zespołem"; „Brak Dnia Prezentacji dla Zespołu"; „Dzień poza granicami Edycji (RB8)" |

### UC6_1 — Kryteria Oceniania

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-6.1** | `przewodniczący: PrzewodniczącyRadyNaukowej`, `nazwa: String`, `opis: String`, `waga: Decimal [0..100]`, `edycja: Edycja` | `kryterium: KryteriumOceniania {nazwa, opis, waga, status=robocze}` | RB7 + unikalność nazwy w Edycji | „Kryterium o tej nazwie już istnieje w Edycji"; „Waga poza zakresem 0–100"; „Edycja bez Rady Naukowej" |
| **US-6.2** | `przewodniczący`, `edycja: Edycja` | `kryterium.status: = opublikowane` (dla całego zestawu) | RB7 | „Brak zdefiniowanych Kryteriów"; „Kryteria już opublikowane" |

### UC6_3 — Ocenianie Projektu

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-6.6** | `recenzent: Recenzent` (z sesji) | `lista: {Projekt.tytuł, ZespółProjektowy.nazwa, DzieńPrezentacji.data, godzina}` | RB6, RB2 | „Recenzent nie jest w Zespole Oceniającym"; „Brak przydzielonych Projektów" |
| **US-6.7** | `recenzent`, `edycja: Edycja` | `lista: KryteriumOceniania[status=opublikowane]` | RB7 | „Kryteria nieopublikowane"; „Brak Kryteriów w Edycji" |
| **US-6.8** | `projekt: Projekt`, `kryterium: KryteriumOceniania`, `wartość: Decimal [0..5]`, `komentarz: String` | `ocena: OcenaCząstkowa {wartość, dataWystawienia, komentarz}` | RB4, RB7, RB2, RB6 | „Ocena już istnieje dla tego Kryterium (RB4) → edycja"; „Wartość poza skalą 0–5"; „Kryterium nieopublikowane"; „Konflikt interesów Recenzent–Promotor (RB2)" |
| **US-6.9** | `ocena: OcenaCząstkowa`, `nowaWartość: Decimal [0..5]`, `nowyKomentarz: String` | `ocena: OcenaCząstkowa` (zaktualizowana) | RB10, RB4 | „Ocena Finalna już wyznaczona (RB10)"; „Brak Oceny Cząstkowej do edycji" |

### UC6_5 — Przeglądanie ocen Projektu

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-6.13** | `członek: CzłonekZespołu` (z sesji) | `ocenyCząstkowe: OcenaCząstkowa* {kryterium, wartość, komentarz, data}`, `ocenaFinalna: OcenaFinalna {wartość, dataWyznaczenia}` | RB1, RB10, US-1.7 | „Projekt nie w pełni oceniony (RB1)"; „Ocena Finalna jeszcze nie wyznaczona"; „Brak uprawnień — Sponsor (US-1.7)" |
| **US-6.14** | `promotor: Promotor` (z sesji) | `lista per Zespół: {Projekt, OcenaCząstkowa*, OcenaFinalna}` | RB1, RB10, RB2 | „Promotor bez opiekowanych Zespołów"; „Zespół nie w pełni oceniony" |

---

## 3. Diagramy aktywności (PlantUML)

> **Konwencja:** trzy tory odpowiedzialności (aktor / warstwa prezentacji / warstwa logiki), akcje w formie rzeczownikowej. Zdarzenia użytkownika modeluje akcja `<<EventDriven>>` z pinem `przycisk : String`, a strażniki decyzji są **boolowskie** (`[przycisk == "…"]`, `[dostep == true]`); każde zdarzenie UI ma jawny `elseif` — żadne konkretne zdarzenie nie jest `else`. Walidacja `<<Validate>>` z pętlą `repeat`, potwierdzenie `<<PresentationMessage>>`. Piny we/wy są w notach `in:` / `out:` przy akcjach, a dostęp do danych oznaczono `<<datastore>>` (wymóg 7,5 pkt). Stereotypy `<<EventDriven>>`, `<<Validate>>`, `<<PresentationMessage>>`, `<<datastore>>` należą do profilu zadania (nie są standardem UML); podział na tor aktora i tory warstw to celowo płaski układ 3-torowy wymagany przez zadanie.

### 3.1 UC2_5 — Przeglądanie harmonogramu Zespołów

```plantuml
@startuml
title UC2_5 — Przeglądanie harmonogramu Zespołów

skinparam shadowing false
skinparam defaultFontName Helvetica
skinparam ActivityBackgroundColor #FFFFFF
skinparam ActivityBorderColor #000000
skinparam NoteBackgroundColor #FFFFC0
skinparam NoteBorderColor #333333
skinparam ArrowColor #000000

|Członek Zespołu / Promotor|
start
|Warstwa prezentacji|
|Warstwa logiki|

if () then ([rola == Członek Zespołu])
  :Odczytanie Zespołu Członka
  i przypisanego Dnia Prezentacji;
  note left
    in: czlonek : CzlonekZespolu
    <== <<datastore>> : ZespolProjektowy
    <== <<datastore>> : DzienPrezentacji
    out: zespoly : ZespolProjektowy[0..*]
    out: dni : DzienPrezentacji[0..*]
  end note
else ([rola == Promotor])
  :Odczytanie Zespołów Promotora
  i ich Dni Prezentacji;
  note right
    in: promotor : Promotor
    <== <<datastore>> : ZespolProjektowy
    <== <<datastore>> : DzienPrezentacji
    out: zespoly : ZespolProjektowy[0..*]
    out: dni : DzienPrezentacji[0..*]
  end note
endif

:<<Validate>>
Weryfikacja kompletności i spójności harmonogramu;
note right
  in: zespoly : ZespolProjektowy[0..*]
  in: dni : DzienPrezentacji[0..*]
  in: edycja : Edycja
  out: zespolIstnieje : Boolean
  out: dniPrzypisane : Boolean
  out: dniZgodne : Boolean
end note

if () then ([zespolIstnieje == false])
  |Warstwa prezentacji|
  :Poinformowanie o braku przypisanego Zespołu;
  stop
else ([zespolIstnieje == true])
  |Warstwa logiki|
endif

if () then ([dniPrzypisane == false])
  |Warstwa prezentacji|
  :Poinformowanie o braku przypisanego
  Dnia Prezentacji;
  stop
else ([dniPrzypisane == true])
  |Warstwa logiki|
endif

if () then ([dniZgodne == false])
  |Warstwa prezentacji|
  :Poinformowanie o błędzie spójności
  przypisania Dnia Prezentacji;
  stop
else ([dniZgodne == true])
  |Warstwa logiki|
endif

|Warstwa prezentacji|
:Prezentacja harmonogramu:
Zespół → Dzień Prezentacji (data, godzina);
note right
  in: zespoly : ZespolProjektowy[0..*]
  in: dni : DzienPrezentacji[0..*]
end note

stop
@enduml
```

**Wątki alternatywne:** (A) Członek bez Zespołu; (B) Zespół bez Dnia Prezentacji; (C) Dzień poza granicami Edycji (RB8).

### 3.2 UC6_1 — Kryteria Oceniania

```plantuml
@startuml
title UC6_1 — Kryteria Oceniania

skinparam shadowing false
skinparam defaultFontName Helvetica
skinparam ActivityBackgroundColor #FFFFFF
skinparam ActivityBorderColor #000000
skinparam NoteBackgroundColor #FFFFC0
skinparam NoteBorderColor #333333
skinparam ArrowColor #000000

|Przewodniczący Rady Naukowej|
start
|Warstwa prezentacji|
|Warstwa logiki|

:Odczytanie Edycji
i powołanej Rady Naukowej;
note right
  in: edycja : Edycja
  <== <<datastore>> : RadaNaukowa
  out: rada : RadaNaukowa[0..1]
end note

if () then ([Edycja bez Rady Naukowej])
  |Warstwa prezentacji|
  :Poinformowanie o braku Rady Naukowej
  w Edycji;
  stop
else ([Rada Naukowa powołana])
  |Warstwa logiki|
endif

:Odczytanie Kryteriów Oceniania Edycji;
note right
  in: edycja : Edycja
  <== <<datastore>> : KryteriumOceniania
  out: kryteria : KryteriumOceniania[0..*]
end note

|Warstwa prezentacji|
:Prezentacja listy Kryteriów Oceniania;
note right
  in: kryteria : KryteriumOceniania[0..*]
end note

|Przewodniczący Rady Naukowej|
:<<EventDriven>>
Wybór operacji na liście Kryteriów;
note left
  out: przycisk : String
end note

if () then ([przycisk == "btnAnuluj"])
  |Warstwa prezentacji|
  :Poinformowanie o rezygnacji;
  stop
else ()
  |Przewodniczący Rady Naukowej|
endif

if () then ([przycisk == "btnOpublikujKryteria"])
  |Warstwa logiki|
  :Odczytanie Kryteriów roboczych Edycji;
  note right
    in: edycja : Edycja
    <== <<datastore>> : KryteriumOceniania
    out: kryteriaRobocze : KryteriumOceniania[0..*]
  end note

  if () then ([brak Kryteriów roboczych])
    |Warstwa prezentacji|
    :Poinformowanie o braku Kryteriów
    do publikacji;
    stop
  else ([istnieją Kryteria robocze])
    |Warstwa logiki|
  endif

  :Zmiana statusu Kryteriów na „opublikowane";
  note right
    in: kryteriaRobocze : KryteriumOceniania[0..*]
    ==> <<datastore>> : KryteriumOceniania
    out: kryteriaOpublikowane : KryteriumOceniania[0..*]
  end note

  |Warstwa prezentacji|
  :<<PresentationMessage>>
  Potwierdzenie opublikowania Kryteriów
  {message = "Kryteria Oceniania zostały opublikowane."};
  note left
    in: kryteriaOpublikowane : KryteriumOceniania[0..*]
  end note
  stop
else ([przycisk == "btnNoweKryterium"])
  |Przewodniczący Rady Naukowej|
endif

|Przewodniczący Rady Naukowej|
repeat
  |Warstwa prezentacji|
  :Umożliwienie wprowadzenia danych Kryterium
  (nazwa, opis, waga);

  |Przewodniczący Rady Naukowej|
  :<<EventDriven>>
  Wprowadzenie danych Kryterium;
  note left
    out: daneKryterium : KryteriumOceniania
    out: przycisk : String
  end note

  if () then ([przycisk == "btnAnuluj"])
    |Warstwa prezentacji|
    :Poinformowanie o rezygnacji;
    stop
  else ([przycisk == "btnZapisz"])
    |Przewodniczący Rady Naukowej|
  endif

  |Warstwa logiki|
  :<<Validate>>
  Weryfikacja poprawności danych Kryterium;
  note right
    in: daneKryterium : KryteriumOceniania
    in: kryteria : KryteriumOceniania[0..*]
    out: danePoprawne : Boolean
    out: komunikatyBledow : String[0..*]
    ----
    **Sprawdzenie:**
    1. nazwa Kryterium jest unikalna w Edycji
    2. waga jest w zakresie 0–100
  end note

  |Warstwa prezentacji|
  backward :Prezentacja błędów walidacji;
  note left
    in: komunikatyBledow : String[0..*]
  end note
  |Warstwa logiki|
repeat while (danePoprawne == true) is ([False]) not ([True])

|Warstwa logiki|
:Zapisanie Kryterium ze statusem „robocze";
note right
  in: daneKryterium : KryteriumOceniania (ostatnia iteracja pętli)
  ==> <<datastore>> : KryteriumOceniania
  out: zapisaneKryterium : KryteriumOceniania
end note

|Warstwa prezentacji|
:<<PresentationMessage>>
Potwierdzenie zapisania Kryterium
{message = "Kryterium [zapisaneKryterium.nazwa] zostało zapisane."};
note left
  in: zapisaneKryterium : KryteriumOceniania
end note
stop
@enduml
```

**Wątki alternatywne:** (A) duplikat nazwy; (B) brak Kryteriów do publikacji; (C) Edycja bez Rady.

### 3.3 UC6_3 — Ocenianie Projektu

```plantuml
@startuml
title UC6_3 — Ocenianie Projektu

skinparam shadowing false
skinparam defaultFontName Helvetica
skinparam ActivityBackgroundColor #FFFFFF
skinparam ActivityBorderColor #000000
skinparam NoteBackgroundColor #FFFFC0
skinparam NoteBorderColor #333333
skinparam ArrowColor #000000

|Recenzent|
start
|Warstwa prezentacji|
|Warstwa logiki|

:Odczytanie Projektów przydzielonych Recenzentowi;
note right
  in: recenzent : Recenzent
  <== <<datastore>> : ZespolOceniajacy
  <== <<datastore>> : Projekt
  out: projekty : Projekt[0..*]
end note

if () then ([brak przydzielonych Projektów])
  |Warstwa prezentacji|
  :Poinformowanie o braku przydzielonych
  Projektów do oceny;
  stop
else ([istnieją przydzielone Projekty])
  |Warstwa logiki|
endif

|Warstwa prezentacji|
:Prezentacja listy Projektów
wraz z terminami Dni Prezentacji;
note right
  in: projekty : Projekt[0..*]
end note

|Recenzent|
:<<EventDriven>>
Wybór Projektu z listy;
note left
  out: wybranyProjekt : Projekt
  out: przycisk : String
end note

if () then ([przycisk == "btnAnuluj"])
  |Warstwa prezentacji|
  :Poinformowanie o rezygnacji;
  stop
else ([przycisk == "btnWybierzProjekt"])
  |Recenzent|
endif

|Warstwa logiki|
:Weryfikacja dostępu Recenzenta
do Projektu (RB6);
note right
  in: recenzent : Recenzent
  in: wybranyProjekt : Projekt
  out: dostep : Boolean
end note

if () then ([dostep == false])
  |Warstwa prezentacji|
  :Poinformowanie o braku uprawnień do Projektu;
  stop
else ([dostep == true])
  |Warstwa logiki|
endif

:Weryfikacja braku konfliktu interesów
Recenzenta i Promotora (RB2);
note right
  in: recenzent : Recenzent
  in: wybranyProjekt : Projekt
  out: brakKonfliktu : Boolean
end note

if () then ([brakKonfliktu == false])
  |Warstwa prezentacji|
  :Poinformowanie o konflikcie interesów;
  stop
else ([brakKonfliktu == true])
  |Warstwa logiki|
endif

:Odczytanie Kryteriów Oceniania
wyznaczonych przez Przewodniczącego (RB7);
note right
  in: edycja : Edycja
  <== <<datastore>> : KryteriumOceniania
  out: kryteria : KryteriumOceniania[0..*]
end note

if () then ([brak Kryteriów opublikowanych])
  |Warstwa prezentacji|
  :Poinformowanie o braku opublikowanych Kryteriów;
  stop
else ([istnieją Kryteria opublikowane])
  |Warstwa logiki|
endif

:Odczytanie Oceny Finalnej Projektu;
note right
  in: wybranyProjekt : Projekt
  <== <<datastore>> : OcenaFinalna
  out: ocenaFinalna : OcenaFinalna[0..1]
end note

if () then ([Ocena Finalna wyznaczona])
  |Warstwa prezentacji|
  :Poinformowanie o blokadzie edycji
  Ocen Cząstkowych (RB10);
  stop
else ([Ocena Finalna niewyznaczona])
  |Warstwa logiki|
endif

:Odczytanie istniejących Ocen Cząstkowych
Recenzenta dla Projektu;
note right
  in: recenzent : Recenzent
  in: wybranyProjekt : Projekt
  <== <<datastore>> : OcenaCzastkowa
  out: ocenyIstniejace : OcenaCzastkowa[0..*]
end note

|Warstwa prezentacji|
:Prezentacja Karty Projektu z Kryteriami
i formularzem Ocen Cząstkowych;
note left
  in: kryteria : KryteriumOceniania[0..*]
  in: ocenyIstniejace : OcenaCzastkowa[0..*]
end note

repeat
  |Warstwa prezentacji|
  :Umożliwienie wprowadzenia Ocen Cząstkowych
  dla poszczególnych Kryteriów;

  |Recenzent|
  :<<EventDriven>>
  Wprowadzenie wartości i komentarzy
  Ocen Cząstkowych;
  note left
    in: ocenyIstniejace : OcenaCzastkowa[0..*]
    out: ocenyCzastkowe : OcenaCzastkowa[0..*]
    out: przycisk : String
  end note

  if () then ([przycisk == "btnAnuluj"])
    |Warstwa prezentacji|
    :Poinformowanie o rezygnacji;
    stop
  else ([przycisk == "btnZapisz"])
    |Recenzent|
  endif

  |Warstwa logiki|
  :<<Validate>>
  Weryfikacja poprawności Ocen Cząstkowych;
  note right
    in: ocenyCzastkowe : OcenaCzastkowa[0..*]
    out: danePoprawne : Boolean
    out: komunikatyBledow : String[0..*]
    ----
    **Sprawdzenie:**
    1. wartość Oceny Cząstkowej jest w zakresie 0–5
  end note

  |Warstwa prezentacji|
  backward :Prezentacja błędów walidacji;
  note left
    in: komunikatyBledow : String[0..*]
  end note
  |Warstwa logiki|
repeat while (danePoprawne == true) is ([False]) not ([True])

|Warstwa logiki|
if () then ([Ocena Cząstkowa już istnieje — RB4])
  :Aktualizacja istniejącej Oceny Cząstkowej;
  note left
    in: ocenyCzastkowe : OcenaCzastkowa[0..*]
    out: ocenyCzastkowe : OcenaCzastkowa[0..*]
  end note
else ([Ocena Cząstkowa nie istnieje])
  :Utworzenie nowej Oceny Cząstkowej;
  note right
    in: ocenyCzastkowe : OcenaCzastkowa[0..*]
    out: ocenyCzastkowe : OcenaCzastkowa[0..*]
  end note
endif

:Zapisanie Ocen Cząstkowych;
note right
  in: ocenyCzastkowe : OcenaCzastkowa[0..*] (wynik pętli)
  ==> <<datastore>> : OcenaCzastkowa
end note

|Warstwa prezentacji|
:<<PresentationMessage>>
Potwierdzenie zapisania Ocen Cząstkowych
{message = "Oceny Cząstkowe Projektu [wybranyProjekt.tytul] zostały zapisane."};
note left
  in: wybranyProjekt : Projekt
end note
stop
@enduml
```

**Wątki alternatywne:** (A) brak przydzielonych Projektów; (B) Recenzent poza Zespołem Oceniającym; (C) konflikt interesów (RB2); (D) Kryteria nieopublikowane; (E) Ocena już istnieje (RB4); (F) Ocena Finalna wyznaczona — blokada (RB10).

### 3.4 UC6_5 — Przeglądanie ocen Projektu

```plantuml
@startuml
title UC6_5 — Przeglądanie ocen Projektu

skinparam shadowing false
skinparam defaultFontName Helvetica
skinparam ActivityBackgroundColor #FFFFFF
skinparam ActivityBorderColor #000000
skinparam NoteBackgroundColor #FFFFC0
skinparam NoteBorderColor #333333
skinparam ArrowColor #000000

|Członek Zespołu / Promotor|
start
|Warstwa prezentacji|
|Warstwa logiki|

:Weryfikacja uprawnień do przeglądania ocen
(US-1.7);
note right
  in: rola : Rola
  out: uprawnienia : Boolean
end note

if () then ([uprawnienia == false])
  |Warstwa prezentacji|
  :Poinformowanie o braku uprawnień do ocen;
  stop
else ([uprawnienia == true])
  |Warstwa logiki|
endif

if () then ([rola == Członek Zespołu])
  :Odczytanie Projektu Zespołu Członka
  i jego Ocen Cząstkowych;
  note left
    in: czlonek : CzlonekZespolu
    <== <<datastore>> : Projekt
    <== <<datastore>> : OcenaCzastkowa
    out: projekty : Projekt[0..*]
    out: ocenyCzastkowe : OcenaCzastkowa[0..*]
  end note
else ([rola == Promotor])
  :Odczytanie Projektów Zespołów Promotora
  i ich Ocen Cząstkowych;
  note right
    in: promotor : Promotor
    <== <<datastore>> : Projekt
    <== <<datastore>> : OcenaCzastkowa
    out: projekty : Projekt[0..*]
    out: ocenyCzastkowe : OcenaCzastkowa[0..*]
  end note
endif

:Odczytanie Ocen Finalnych Projektów;
note right
  in: projekty : Projekt[0..*]
  <== <<datastore>> : OcenaFinalna
  out: ocenyFinalne : OcenaFinalna[0..*]
end note

|Warstwa prezentacji|
if () then ([wszystkie Projekty w pełni ocenione — RB1])
  :Prezentacja Ocen Cząstkowych
  i Ocen Finalnych (per Zespół);
  note left
    in: projekty : Projekt[0..*]
    in: ocenyCzastkowe : OcenaCzastkowa[0..*]
    in: ocenyFinalne : OcenaFinalna[0..*]
  end note
else ([co najmniej jeden Projekt nie w pełni oceniony])
  :Prezentacja Ocen Cząstkowych i informacji
  o niewyznaczonych Ocenach Finalnych;
  note right
    in: projekty : Projekt[0..*]
    in: ocenyCzastkowe : OcenaCzastkowa[0..*]
    in: ocenyFinalne : OcenaFinalna[0..*]
  end note
endif

stop
@enduml
```

**Wątki alternatywne:** (A) rola nieuprawniona (Sponsor); (B) nie wszystkie Projekty w pełni ocenione (RB1); (C) co najmniej jeden Projekt bez Oceny Finalnej.

### 3.5 Zestawienie przepływów danych (piny → typy)

> W diagramach piny są reprezentowane notami `in:` / `out:` przy akcjach (PlantUML nie ma pinów); poniżej zestawienie zbiorcze. W ścisłej semantyce UML taki diagram jest przepływem sterowania — piny i `ObjectFlow` wymagają edytora, który je obsługuje (np. Visual Paradigm); noty dokumentują przepływy danych zgodnie z konwencją zajęć.

| UC | Przepływ | Pin | Typ (klasa) |
| :--- | :--- | :--- | :--- |
| UC2_5 | identyfikacja użytkownika | `członek` / `promotor` | CzłonekZespołu / Promotor |
| UC2_5 | wynik | `zespoly, dni` | ZespółProjektowy[0..*], DzieńPrezentacji[0..*] |
| UC6_1 | definicja | `nazwa, opis, waga` | String, String, Decimal |
| UC6_1 | wynik | `kryterium` | KryteriumOceniania |
| UC6_3 | wejście | `projekt, kryterium, wartość, komentarz` | Projekt, KryteriumOceniania, Decimal, String |
| UC6_3 | wynik | `ocena` | OcenaCząstkowa |
| UC6_5 | wynik | `projekty, ocenyCzastkowe, ocenyFinalne` | Projekt[0..*], OcenaCząstkowa[0..*], OcenaFinalna[0..*] |
| wszystkie | wybór użytkownika | `przycisk` | String (`btnAnuluj`, `btn…`) |

---

## 4. Model informacyjny

### 4.1 Co uszczegółowiono względem modelu domenowego

> Model domenowy: [etap1/diagram.md](../etap1/diagram.md). Poniżej tylko **zmiany wynikające ze scenariuszy oraz z interfejsu (P7)** (reszta klas i asocjacji pozostaje — model całościowy).

| Element | Zmiana | Uzasadnienie (UC / US) |
| :--- | :--- | :--- |
| `KryteriumOceniania` | **+ nazwa, opis, waga, status : StatusKryterium** | US-6.1/6.2 (definicja i publikacja) |
| `StatusKryterium` | **nowy enum** {robocze, opublikowane} | US-6.2 (publikacja) |
| `OcenaCząstkowa` | **+ wartość, dataWystawienia, komentarz** | US-6.8/6.9 |
| `OcenaFinalna` | **+ wartość, dataWyznaczenia, zatwierdzona** | US-6.13/6.14, RB10 |
| `DzieńPrezentacji` | **+ godzina** | US-2.6/2.7 (termin) |
| `ZespółProjektowy` | **+ nazwa** | US-2.6/2.7 (identyfikacja zespołu) |
| `Projekt` | **+ tytuł** | US-6.6/6.13 (identyfikacja projektu) |
| `CzłonekZespołu` | **+ imię, nazwisko** | US-2.6/6.13 (prezentacja) |
| `Pracownik` | **+ imię, nazwisko, tytuł** | P7: nazwa użytkownika („dr Nowak") i kolumna „Recenzent"; US-1.1 |
| `Edycja` | **+ rokAkademicki : String** | P7: identyfikator Edycji „2025/2026"; US-2.2 |
| `Zgoda` | **nowa klasa** {wyrażona, dataWyrażenia} | P7: zakładka „Zgody"; US-5.1–5.3, RB9 |
| **Asocjacja `Edycja – KryteriumOceniania`** | **+ „ma" 1 — 0..\*** | US-6.1 „Kryteria dla Edycji" (szybsza nawigacja) |

### 4.2 Diagram klas (model informacyjny)

> 🟨 klasy **rozważane** (występują w 4 PU); 🟩 klasy/typy **nowe lub uzupełnione** względem modelu domenowego (P7 / US-1.1 / US-5.1); ⬜ pozostałe klasy modelu (bez zmian). Model pozostaje całościowy.

```mermaid
classDiagram
  direction TB

  class Wydarzenie
  class StatusEdycji {
    <<enumeration>>
    trwajaca
    zakonczona
    zarchiwizowana
  }
  class Edycja {
    +rokAkademicki : String
    +dataRozpoczecia : Date
    +dataZakonczenia : Date
    +status : StatusEdycji
  }
  class DzienPrezentacji {
    +data : Date
    +godzina : Time
  }
  class ZespolProjektowy {
    +nazwa : String
  }
  class Projekt {
    +tytul : String
    +wPelniOceniony: Bool
  }
  class Praca
  class MaterialyPomocnicze
  class Fiszka
  class Prezentacja
  class Plakat
  class CzlonekZespolu {
    +imie : String
    +nazwisko : String
  }
  class Pracownik {
    +imie : String
    +nazwisko : String
    +tytul : String
  }
  class Zgoda {
    +wyrazona : Boolean
    +dataWyrazenia : Date
  }
  class Promotor
  class Recenzent
  class PrzewodniczacyRadyNaukowej
  class RadaNaukowa
  class ZespolOceniajacy
  class StatusKryterium {
    <<enumeration>>
    robocze
    opublikowane
  }
  class KryteriumOceniania {
    +nazwa : String
    +opis : String
    +waga : Decimal
    +status : StatusKryterium
  }
  class OcenaCzastkowa {
    +wartosc : Decimal
    +dataWystawienia : Date
    +komentarz : String
  }
  class OcenaFinalna {
    +wartosc : Decimal
    +dataWyznaczenia : Date
    +zatwierdzona : Boolean
  }
  class ProblemOrganizacyjny
  class KoordynatorKursu
  class Sponsor

  Sponsor "1" -- "1" Wydarzenie : organizuje
  Wydarzenie "1" -- "1..*" Edycja : obejmuje
  Edycja "1" -- "1..*" DzienPrezentacji : zawiera
  Edycja "1" -- "1..*" ZespolProjektowy : obejmuje
  Edycja "1..*" -- "1" RadaNaukowa : posiada
  Edycja "1" -- "0..*" KryteriumOceniania : ma

  ZespolProjektowy "1" -- "1" Projekt : realizuje
  ZespolProjektowy "1" -- "3..5" CzlonekZespolu : składa się z
  ZespolProjektowy "1..*" -- "1" DzienPrezentacji : prezentuje w
  ZespolProjektowy "1..*" -- "1" Promotor : opiekuje się

  Pracownik <|-- Promotor
  Pracownik <|-- Recenzent
  Pracownik <|-- KoordynatorKursu
  Recenzent <|-- PrzewodniczacyRadyNaukowej

  RadaNaukowa "1..*" -- "1" PrzewodniczacyRadyNaukowej : kierowana przez
  RadaNaukowa "1..*" -- "2..*" Recenzent : zawiera

  PrzewodniczacyRadyNaukowej "1" -- "1..*" ZespolOceniajacy : dobiera
  PrzewodniczacyRadyNaukowej "1" -- "0..*" KryteriumOceniania : wyznacza
  PrzewodniczacyRadyNaukowej "1" -- "0..*" OcenaFinalna : wyznacza

  ZespolOceniajacy "1..*" -- "2..*" Recenzent : zawiera
  ZespolOceniajacy "1" -- "1..*" Projekt : ocenia

  Recenzent "1" -- "0..*" OcenaCzastkowa : wystawia
  OcenaCzastkowa "0..*" -- "1" KryteriumOceniania : dotyczy
  OcenaCzastkowa "0..*" -- "1" Projekt : dotyczy
  OcenaFinalna "0..1" -- "1" Projekt : dotyczy

  CzlonekZespolu "1" -- "0..*" Zgoda : wyraża
  Projekt "1" -- "0..*" Zgoda : dotyczy

  Projekt "1" -- "1" Praca : zawiera
  Projekt "1" -- "1" MaterialyPomocnicze : zawiera
  MaterialyPomocnicze "1" -- "1" Fiszka : zawiera
  MaterialyPomocnicze "1" -- "1" Prezentacja : zawiera
  MaterialyPomocnicze "1" -- "1" Plakat : zawiera

  %% 🟨 klasy rozważane w 4 PU
  style Edycja fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style DzienPrezentacji fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style ZespolProjektowy fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style Projekt fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style CzlonekZespolu fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style Promotor fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style Recenzent fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style PrzewodniczacyRadyNaukowej fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style RadaNaukowa fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style ZespolOceniajacy fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style KryteriumOceniania fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style OcenaCzastkowa fill:#fff3c4,stroke:#d4a017,stroke-width:2px
  style OcenaFinalna fill:#fff3c4,stroke:#d4a017,stroke-width:2px

  %% 🟩 klasy/typy nowe lub uzupełnione względem modelu domenowego
  style Pracownik fill:#d3f9d8,stroke:#2f9e44,stroke-width:2px
  style Zgoda fill:#d3f9d8,stroke:#2f9e44,stroke-width:2px
  style StatusKryterium fill:#d3f9d8,stroke:#2f9e44,stroke-width:2px

  %% ⬜ pozostałe klasy modelu (bez zmian)
  style Wydarzenie fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style StatusEdycji fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style Praca fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style MaterialyPomocnicze fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style Fiszka fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style Prezentacja fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style Plakat fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style ProblemOrganizacyjny fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style KoordynatorKursu fill:#f1f3f5,stroke:#868e96,stroke-width:1px
  style Sponsor fill:#f1f3f5,stroke:#868e96,stroke-width:1px
```

### 4.3 Kolorowanie (wymóg zadania)

- 🟨 **Klasy rozważane w 4 PU** (żółte): `Edycja, DzieńPrezentacji, ZespółProjektowy, Projekt, CzłonekZespołu, Promotor, Recenzent, PrzewodniczącyRadyNaukowej, RadaNaukowa, ZespółOceniający, KryteriumOceniania, OcenaCząstkowa, OcenaFinalna`.
- 🟩 **Klasy/typy nowe lub uzupełnione względem modelu domenowego** (zielone): `Pracownik` (+ imię, nazwisko, tytuł — nazwa użytkownika w P7), `Zgoda` (zakładka „Zgody" w P7; US-5.1–5.3), `StatusKryterium` (US-6.2). Uzupełniony atrybut: `Edycja.rokAkademicki` (identyfikator „2025/2026" w P7).
- ⬜ **Pozostałe klasy modelu domenowego** (szare, bez zmian): `Wydarzenie, StatusEdycji, Praca, MateriałyPomocnicze, Fiszka, Prezentacja, Plakat, ProblemOrganizacyjny, KoordynatorKursu, Sponsor`.
- **PU rozważane** w edytorze: UC2_5, UC6_1, UC6_3, UC6_5 (pokoloruj również na diagramie UC).
- W Visual Paradigm / innym edytorze: ustaw `Fill` wg powyższych kolorów; pozostałe klasy zostaw w kolorze domyślnym (szarym).

---
---

## 5. Spójność wewnętrzna — checklist

- [ ] Każdy atrybut z sekcji 2 istnieje w modelu informacyjnym (sekcja 4).
- [ ] Każda wartość wyświetlana w widoku (P7) jest wyliczalna z modelu.
- [ ] Każda reguła RB użyta w scenariuszu ma odpowiednik w modelu (krotność / asocjacja / OCL).
- [ ] Klasy rozważane pokolorowane; model zawiera **wszystkie** klasy domenowe (całościowość).
- [ ] Wątki alternatywne mają tytuły i startują od punktu rozgałęzienia.
- [ ] Piny we/wy dopięte do typów (sekcja 3.5).

---

## 🔗 Powiązane

- [[ucd]] – diagram przypadków użycia (UC2_5, UC6_1, UC6_3, UC6_5)
- [[Etap2_szablon]] – historyjki US
- [[PO-P7-prototypy-interfejsu]] – prototypy dla tych samych PU
- [[PO-etap2-formy-specyfikacji-uc-transkrypcja]] – metodyka specyfikacji
- [[PO-etap2-scenariusze-model-informacyjny-i-prototypy-transkrypcja]] – wytyczne modelu i prototypów
- [[diagram]] – model domenowy (etap 1)