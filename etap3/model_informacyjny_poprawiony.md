### Diagram klas (model informacyjny)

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


  Wydarzenie "1" -- "0..*" Edycja : obejmuje
  Edycja "1" -- "0..*" DzienPrezentacji : zawiera
  Edycja "1" -- "0..*" ZespolProjektowy : obejmuje
  Edycja "1..*" -- "0..1" RadaNaukowa : posiada
  Edycja "1" -- "0..*" KryteriumOceniania : ma

  ZespolProjektowy "1" -- "0..1" Projekt : realizuje
  
  %% od 1..5 bo technicznie mozna zacząć zgłaszać zespol w pojedynke a pozniej go wypelnic, docelowo jakies validate() by sprawdzalo range 3-5
  ZespolProjektowy "0..1" -- "1..5" CzlonekZespolu : składa się z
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