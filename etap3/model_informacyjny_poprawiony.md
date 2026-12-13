### Diagram klas (model informacyjny)

> 🟨 klasy **rozważane** (występują w 4 PU); 🟩 klasy/typy **nowe lub uzupełnione** względem modelu domenowego (P7 / US-1.1 / US-5.1); ⬜ pozostałe klasy modelu (bez zmian). Model pozostaje całościowy.

```mermaid
classDiagram
  direction TB

  class Wydarzenie {
    +nazwa : String
  }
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
  class TerminPrezentacji {
    +data : Date
    +godzina : Time
  }
  class ZespolProjektowy {
    +nazwa : String
  }
  class Projekt {
    +tytul : String
    +/wPelniOceniony : Bool
  }

  class Plik {
    <<abstract>>
    +nazwaPliku : String
    +dataUploadu : Date
  }
  class Praca
  class MaterialyPomocnicze
  class Fiszka
  class Prezentacja
  class Plakat

  class Uzytkownik {
    <<abstract>>
    +imie : String
    +nazwisko : String
    +czyAktywowany : Boolean
  }
  class CzlonekZespolu
  class Pracownik
  class Zgoda {
    +wyrazona : Boolean
    +dataWyrazenia : Date
  }
  class Promotor
  class Recenzent
  class PrzewodniczacyRadyNaukowej
  class KoordynatorKursu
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
  class StatusProblemu {
    <<enumeration>>
    roboczy
    przeslany
    potwierdzony
  }
  class ProblemOrganizacyjny {
    +opis : String
    +dataZgloszenia : Date
    +status : StatusProblemu
  }

  Wydarzenie "1" -- "0..*" Edycja : obejmuje
  Edycja "1" -- "0..*" TerminPrezentacji : zawiera
  Edycja "1" -- "0..*" ZespolProjektowy : obejmuje
  Edycja "1" -- "0..1" RadaNaukowa : posiada
  RadaNaukowa "1" -- "0..*" KryteriumOceniania : ma

  ZespolProjektowy "1" -- "0..1" Projekt : realizuje

  %% od 1..5 bo technicznie mozna zacząć zgłaszać zespol w pojedynke a pozniej go wypelnic, docelowo jakies validate() by sprawdzalo range 3-5
  ZespolProjektowy "0..1" -- "1..5" CzlonekZespolu : składa się z
  ZespolProjektowy "0..*" -- "0..1" TerminPrezentacji : prezentuje w
  ZespolProjektowy "1..*" -- "1" Promotor : opiekuje się

  Uzytkownik <|-- Pracownik
  Uzytkownik <|-- CzlonekZespolu
  Pracownik <|-- Promotor
  Pracownik <|-- Recenzent
  Pracownik <|-- KoordynatorKursu
  Recenzent <|-- PrzewodniczacyRadyNaukowej

  RadaNaukowa "1..*" -- "1" PrzewodniczacyRadyNaukowej : kierowana przez
  RadaNaukowa "1..*" -- "2..*" Recenzent : zawiera
  RadaNaukowa "1" -- "0..*" ZespolOceniajacy : tworzy

  PrzewodniczacyRadyNaukowej "1" -- "0..*" ZespolOceniajacy : dobiera
  PrzewodniczacyRadyNaukowej "1" -- "0..*" KryteriumOceniania : wyznacza
  PrzewodniczacyRadyNaukowej "1" -- "0..*" OcenaFinalna : wyznacza

  ZespolOceniajacy "1..*" -- "2..*" Recenzent : zawiera
  ZespolOceniajacy "0..1" -- "0..*" Projekt : ocenia

  Recenzent "1" -- "0..*" OcenaCzastkowa : wystawia
  OcenaCzastkowa "0..*" -- "1" KryteriumOceniania : dotyczy
  OcenaCzastkowa "0..*" -- "1" Projekt : dotyczy
  OcenaFinalna "0..1" -- "1" Projekt : dotyczy

  CzlonekZespolu "1" -- "0..*" Zgoda : wyraża
  Projekt "1" -- "0..*" Zgoda : dotyczy

  Plik <|-- Praca
  Plik <|-- Fiszka
  Plik <|-- Prezentacja
  Plik <|-- Plakat
  Projekt "1" -- "0..1" Praca : zawiera
  Projekt "1" -- "1" MaterialyPomocnicze : zawiera
  %% najwyżej po jednym materiale każdego typu, wgrywane później
  MaterialyPomocnicze "1" -- "0..1" Fiszka : zawiera
  MaterialyPomocnicze "1" -- "0..1" Prezentacja : zawiera
  MaterialyPomocnicze "1" -- "0..1" Plakat : zawiera

  ProblemOrganizacyjny "0..*" -- "1" Edycja : dotyczy
  ProblemOrganizacyjny "0..*" -- "1" Uzytkownik : zgłasza

  note for Pracownik "Role (promotor, recenzent, przewodniczący, koordynator) są przypisywane w ramach edycji."
  note for Projekt "wPelniOceniony jest pochodny - wynika z istniejących ocen."
```