# Model Domenowy – ZPI-day

> [!NOTE] Kontekst diagramu
> Diagram przedstawia model w stanie ustabilizowanym – rozpatrujemy edycję wydarzenia, w której zespoły projektowe są już utworzone, projekty są w trakcie realizacji lub zostały ukończone, a recenzenci zostali przydzieleni do oceniania.

```mermaid
classDiagram
    direction TB

    class Wydarzenie

    class StatusEdycji {
        <<enumeration>>
        trwająca
        zakończona
        zarchiwizowana
    }

    class Edycja { 
        data rozpoczęcia
        data zakończenia
        status : StatusEdycji
    }

    class DzienPrezentacji["Dzień Prezentacji"] { data }
    class Projekt
    class Praca
    class MaterialyPomocnicze["Materiały Pomocnicze"]
    class Fiszka
    class Prezentacja
    class Plakat
    class ZespolProjektowy["Zespół Projektowy"]
    class ZespolOceniajacy["Zespół Oceniający"]
    class CzlonekZespolu["Członek Zespołu"]
    class Pracownik
    class ProblemOrganizacyjny["Problem Organizacyjny"]
    class Promotor
    class RadaNaukowa["Rada Naukowa"]
    class Recenzent
    class PrzewodniczacyRadyNaukowej["Przewodniczący Rady Naukowej"]
    class KoordynatorKursu["Koordynator Kursu"]
    class Sponsor
    class Widz
    class OcenaCzastkowa["Ocena Cząstkowa"]
    class OcenaFinalna["Ocena Finalna"]
    class KryteriumOceniania["Kryterium Oceniania"]

    Sponsor "1" -- "1" Wydarzenie : organizuje
    Sponsor "1" -- "0..*" ProblemOrganizacyjny : przegląda

    Wydarzenie "1" -- "1..*" Edycja : obejmuje
    Edycja "1" -- "1..*" DzienPrezentacji : zawiera
    Edycja "1" -- "1..*" ZespolProjektowy : obejmuje
    Edycja "1..*" -- "1" RadaNaukowa : posiada

    ZespolProjektowy "1" -- "1" Projekt : realizuje
    ZespolProjektowy "1" -- "3..5" CzlonekZespolu : składa się z
    ZespolProjektowy "1..*" -- "1" DzienPrezentacji : prezentuje w

    CzlonekZespolu "0..*" -- "0..*" Projekt : zgadza się na udostępnienie

    Pracownik <|-- Promotor
    Pracownik <|-- Recenzent
    Pracownik <|-- KoordynatorKursu
    Recenzent <|-- PrzewodniczacyRadyNaukowej

    Promotor "1" -- "1..*" ZespolProjektowy : opiekuje się
    Promotor "0..*" -- "0..*" Praca : przegląda
    Promotor "0..*" -- "0..*" MaterialyPomocnicze : przegląda

    Projekt "1" -- "1" Praca : zawiera
    Projekt "1" -- "1" MaterialyPomocnicze : zawiera

    MaterialyPomocnicze "1" -- "1" Fiszka : zawiera
    MaterialyPomocnicze "1" -- "1" Prezentacja : zawiera
    MaterialyPomocnicze "1" -- "1" Plakat : zawiera

    RadaNaukowa "1..*" -- "1" PrzewodniczacyRadyNaukowej : jest kierowana przez
    RadaNaukowa "1..*" -- "2..*" Recenzent : zawiera

    PrzewodniczacyRadyNaukowej "1" -- "1..*" ZespolOceniajacy : dobiera
    PrzewodniczacyRadyNaukowej "1" -- "0..*" OcenaCzastkowa : pozyskuje
    PrzewodniczacyRadyNaukowej "1" -- "1..*" KryteriumOceniania : wyznacza
    PrzewodniczacyRadyNaukowej "1" -- "0..*" OcenaFinalna : wyznacza

    ZespolOceniajacy "1..*" -- "2..*" Recenzent : zawiera
    ZespolOceniajacy "1" -- "1..*" Projekt : ocenia

    Recenzent "2..*" -- "1..*" KryteriumOceniania : stosuje
    Recenzent "1" -- "0..*" OcenaCzastkowa : wystawia

    OcenaCzastkowa "0..*" -- "1" KryteriumOceniania : dotyczy
    OcenaCzastkowa "0..*" -- "1" Projekt : dotyczy

    OcenaFinalna "0..1" -- "1" Projekt : dotyczy

    KoordynatorKursu "1" -- "0..*" OcenaFinalna : pozyskuje

    Widz "0..*" -- "0..*" Praca : przegląda
    Widz "0..*" -- "0..*" MaterialyPomocnicze : przegląda

    Pracownik "1" -- "0..*" ProblemOrganizacyjny : zgłasza
    CzlonekZespolu "1" -- "0..*" ProblemOrganizacyjny : zgłasza
```

