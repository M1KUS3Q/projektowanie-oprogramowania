```mermaid
classDiagram
    direction TB

    %% ── Wydarzenie i edycja ─────────────────────────────────
    class Wydarzenie {
        +String nazwa
    }
    class Edycja {
        +String rokAkademicki
        +Date dataRozpoczecia
        +Date dataZakonczenia
    }
    class TerminPrezentacji {
        +Date data
        +Time godzina
    }

    %% ── Użytkownicy i role ──────────────────────────────────
    class Uzytkownik {
        +String imie
        +String nazwisko
        +String email
        +boolean czyAktywowany
        +aktywuj()
        +maRole(Rola, Edycja) boolean
    }
    class Rola {
        +String nazwaRoli
    }
    class PrzypisanieRoli

    %% ── Zespoły i projekty ──────────────────────────────────
    class ZespolProjektowy {
        +String nazwa
    }
    class Projekt {
        +String tytul
        +obliczOceneWazona() Decimal
    }
    class Zgoda {
        +boolean wyrazona
        +Date dataWyrazenia
        +wyraz()
    }

    %% ── Pliki ───────────────────────────────────────────────
    class Plik {
        <<abstract>>
        +String nazwaPliku
        +Date dataUploadu
    }
    class Praca
    class MaterialPomocniczy
    class TypMaterialu {
        +String nazwa
    }

    %% ── Rada naukowa i ocenianie ────────────────────────────
    class RadaNaukowa
    class ZespolOceniajacy
    class KryteriumOceniania {
        +String nazwa
        +String opis
        +Decimal waga
    }
    class StatusKryterium {
        +String nazwa
    }
    class OcenaCzastkowa {
        +Decimal wartosc
        +Date dataWystawienia
        +String komentarz
    }
    class OcenaFinalna {
        +Decimal wartosc
        +Date dataWyznaczenia
        +boolean zatwierdzona
        +zatwierdz()
    }

    %% ── Zgłoszenia i statusy ────────────────────────────────
    class ProblemOrganizacyjny {
        +String opis
        +Date dataZgloszenia
    }
    class StatusProblemu {
        +String nazwa
    }
    class StatusEdycji {
        +String nazwa
    }

    %% ── Wydarzenie / edycja ─────────────────────────────────
    Wydarzenie "1" *-- "0..*" Edycja : edycje
    Edycja "0..*" --> "1" StatusEdycji : status
    Edycja "1" *-- "0..*" TerminPrezentacji : terminy
    Edycja "1" *-- "0..*" ZespolProjektowy : zespoly
    Edycja "1" *-- "0..1" RadaNaukowa : rada

    %% ── Role (ternarne: użytkownik – edycja – rola) ─────────
    Uzytkownik "1" *-- "0..*" PrzypisanieRoli : role
    PrzypisanieRoli "0..*" --> "1" Edycja : edycja
    PrzypisanieRoli "0..*" --> "1" Rola : rola

    %% ── Zespół i projekt ────────────────────────────────────
    ZespolProjektowy "0..*" --> "1" Uzytkownik : promotor
    ZespolProjektowy "0..*" --> "1..*" Uzytkownik : studenci
    ZespolProjektowy "0..*" --> "0..1" TerminPrezentacji : termin
    ZespolProjektowy "1" *-- "0..1" Projekt : projekt
    Projekt "1" *-- "0..*" Zgoda : zgody
    Zgoda "0..*" --> "1" Uzytkownik : student

    %% ── Pliki ───────────────────────────────────────────────
    Plik <|-- Praca
    Plik <|-- MaterialPomocniczy
    Projekt "1" *-- "0..1" Praca : praca
    Projekt "1" *-- "0..*" MaterialPomocniczy : materialy
    MaterialPomocniczy "0..*" --> "1" TypMaterialu : typ

    %% ── Rada naukowa ────────────────────────────────────────
    RadaNaukowa "0..*" --> "1" Uzytkownik : przewodniczacy
    RadaNaukowa "0..*" --> "0..*" Uzytkownik : recenzenci
    RadaNaukowa "1" *-- "0..*" ZespolOceniajacy : zespoly oceniajace
    RadaNaukowa "1" *-- "0..*" KryteriumOceniania : kryteria
    KryteriumOceniania "0..*" --> "1" StatusKryterium : status
    ZespolOceniajacy "0..*" --> "0..*" Uzytkownik : recenzenci
    ZespolOceniajacy "0..1" o-- "0..*" Projekt : ocenia

    %% ── Oceny ───────────────────────────────────────────────
    Projekt "1" *-- "0..*" OcenaCzastkowa : oceny czastkowe
    Projekt "1" *-- "0..1" OcenaFinalna : ocena finalna
    OcenaCzastkowa "0..*" --> "1" Uzytkownik : recenzent
    OcenaCzastkowa "0..*" --> "1" KryteriumOceniania : kryterium
    OcenaFinalna "0..*" --> "1" RadaNaukowa : wyznacza (przewodniczacy)

    %% ── Zgłoszenia ──────────────────────────────────────────
    ProblemOrganizacyjny "0..*" --> "1" Uzytkownik : zglaszajacy
    ProblemOrganizacyjny "0..*" --> "1" Edycja : edycja
    ProblemOrganizacyjny "0..*" --> "1" StatusProblemu : status

    %% ── Notatki: ograniczenia do zaimplementowania jako checki ──
    note for PrzypisanieRoli "Unikalna trójka (edycja, użytkownik, rola).<br/> Użytkownik będący w edycji promotorem, studentem, <br/> przewodniczącym lub recenzentem ma w tej edycji odpowiednią rolę."
    note for ZespolProjektowy "Student należy do jednego zespołu w danej edycji.<br/> Termin prezentacji pochodzi z tej samej edycji co zespół.<br/> Zespół może powstać bez terminu i bez projektu."
    note for Edycja "Data rozpoczęcia nie jest późniejsza niż data zakończenia."
    note for Zgoda "Student musi należeć do zespołu, który realizuje projekt.<br/> Unikalna para (student, projekt)."
    note for MaterialPomocniczy "Najwyżej jeden materiał danego typu na projekt."
    note for OcenaFinalna "Rada pochodzi z tej samej edycji co oceniany projekt."
    note for ZespolOceniajacy "Docelowo ocenia kilka projektów, ale może powstać bez przypisań.<br/> Rada pochodzi z tej samej edycji co oceniane projekty.<br/> Recenzenci należą do recenzentów rady."
    note for OcenaCzastkowa "Recenzent należy do zespołu oceniającego projektu.<br/> Kryterium pochodzi z rady tego zespołu.<br/> Unikalna trójka (recenzent, projekt, kryterium)."
```