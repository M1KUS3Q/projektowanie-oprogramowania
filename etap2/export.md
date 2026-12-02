# **Wyniki etapu II: Specyfikacja i analiza wymagań na oprogramowanie**

# **ZPI-Hub**

# **Projektowanie oprogramowania**

Skład zespołu: Mikołaj Popik, Oliwia Guzik				Prowadzący: dr inż. Bogumiła Hnatkowska

# **Specyfikacja wymagań**

### Epiki

| ID | Epik | Główna domena | Cechy z Etapu I |
| :--- | :--- | :--- | :--- |
| **E1** | Konta, role i dostęp do systemu | konto, rola, uprawnienia | C0.1, C0.2, C0.6, W1 |
| **E2** | Wydarzenie, Edycje i Dni Prezentacji | wydarzenie, edycja, harmonogram | C0.3, C0.5, C5.4, C5.5 |
| **E3** | Zespoły Projektowe i Projekty | zespół, projekt, skład, opieka | C0.4, C2.1 |
| **E4** | Prace i Materiały Pomocnicze | pliki projektu | C1.1, C2.1, C2.3, C3.1, C5.1 |
| **E5** | Zgody i publiczne udostępnianie | zgoda, publikacja, archiwum publiczne | C1.2, C7.1, RB9 |
| **E6** | Ocena Projektów | kryteria, zespoły oceniające, oceny | C1.3, C2.2, C3.1–C3.3, C4.1–C4.4, RB1, RB2, RB4, RB7, RB10, RB12 |
| **E7** | Archiwum i obsługa organizacyjna | problemy organizacyjne, archiwizacja | C5.1–C5.3 |
| **E8** | Rozliczenie kursu | zestawienie i eksport ocen finalnych | C6.1, C6.2 |

---

## E1. Konta, role i dostęp do systemu

- **US-1.1** — Jako użytkownik chcę zalogować się do systemu, aby uzyskać dostęp wyłącznie do funkcji przewidzianych dla mojej roli. *(C0.1)*
- **US-1.2** — Jako użytkownik chcę się wylogować, aby zakończyć sesję i zabezpieczyć dane na współdzielonym komputerze. *(C0.1)*
- **US-1.3** — Jako Sponsor chcę zaimportować bazę Pracowników i Studentów z pliku CSV, aby szybko wprowadzić dane wszystkich uczestników. *(C0.2)*
- **US-1.4** — Jako Sponsor chcę ręcznie dodać lub edytować konto Pracownika albo Studenta, aby uzupełnić dane pominięte w imporcie. *(C0.2)*
- **US-1.5** — Jako Sponsor chcę nadać Pracownikowi rolę Promotora, Recenzenta lub Koordynatora Kursu w ramach Edycji, aby mógł on realizować obowiązki przypisane do tej roli. *(C0.6)*
- **US-1.6** — Jako Sponsor chcę, aby system ograniczał dostęp do danych i operacji do zakresu mojej roli, aby chronić pliki i oceny przed nieuprawnionym wglądem. *(C0.1, W1)*
- **US-1.7** — Jako Przewodniczący Rady Naukowej chcę, aby Oceny Cząstkowe i Ocena Finalna były niewidoczne dla Sponsora i Widza, aby zachować poufność oceniania. *(W1)*

## E2. Wydarzenie, Edycje i Dni Prezentacji

- **US-2.1** — Jako Sponsor chcę utworzyć Wydarzenie ZPI-day, aby zgrupować w nim wszystkie edycje. *(C5.4)*
- **US-2.2** — Jako Sponsor chcę dodać Edycję z datą rozpoczęcia i zakończenia, aby wyznaczyć ramy czasowe danej odsłony Wydarzenia. *(C0.3)*
- **US-2.3** — Jako Sponsor chcę zdefiniować Dni Prezentacji w ramach Edycji, aby zaplanować terminy wystąpień Zespołów Projektowych. *(C0.3, RB8)*
- **US-2.4** — Jako Sponsor chcę zmienić status Edycji (trwająca, zakończona, zarchiwizowana), aby odzwierciedlić aktualny etap jej realizacji. *(C5.5, RB11)*
- **US-2.5** — Jako Sponsor chcę powołać Radę Naukową z co najmniej dwóch Recenzentów i wskazać Przewodniczącego, aby zapewnić obsadę oceniającą w Edycji. *(C0.5)*
- **US-2.6** — Jako Członek Zespołu chcę sprawdzić termin mojego Dnia Prezentacji, aby przygotować się do wystąpienia. *(P1)*
- **US-2.7** — Jako Promotor chcę sprawdzić terminy Dni Prezentacji moich Zespołów Projektowych, aby zaplanować obecność. *(C2.1)*
- **US-2.8** — Jako Widz chcę poznać informacje o Wydarzeniu i harmonogram Dni Prezentacji, aby wiedzieć, kiedy i gdzie odbywa się wydarzenie. *(P7)*

## E3. Zespoły Projektowe i Projekty

- **US-3.1** — Jako Sponsor chcę zarejestrować Zespół Projektowy w Edycji i utworzyć realizowany przez niego Projekt, aby formalnie rozpocząć jego udział w wydarzeniu. *(C0.4)*
- **US-3.2** — Jako Sponsor chcę przypisać od 3 do 5 Członków do Zespołu Projektowego, aby odwzorować faktyczny skład zespołu. *(C0.4)*
- **US-3.3** — Jako Sponsor chcę przypisać Promotora do Zespołu Projektowego, aby zapewnić zespołowi opiekę merytoryczną. *(C0.4)*
- **US-3.4** — Jako Sponsor chcę przypisać Zespół Projektowy do Dnia Prezentacji, aby ustalić harmonogram wystąpień. *(C0.4, RB5)*
- **US-3.5** — Jako Członek Zespołu chcę zobaczyć skład mojego Zespołu, Promotora i przypisany Dzień Prezentacji, aby wiedzieć, z kim i kiedy realizuję Projekt. *(P1)*
- **US-3.6** — Jako Promotor chcę zobaczyć listę Zespołów Projektowych, którymi się opiekuję, aby mieć bieżący obraz moich obowiązków. *(C2.1)*

## E4. Prace i Materiały Pomocnicze

- **US-4.1** — Jako Członek Zespołu chcę przesłać plik Pracy, aby przekazać główny wytwór Projektu do oceny. *(C1.1)*
- **US-4.2** — Jako Członek Zespołu chcę przesłać Fiszkę, Prezentację i Plakat jako Materiały Pomocnicze, aby dopełnić dokumentację Projektu. *(C1.1)*
- **US-4.3** — Jako Członek Zespołu chcę zastąpić przesłany plik nową wersją, aby poprawić Projekt przed oceną. *(C1.1)*
- **US-4.4** — Jako Członek Zespołu chcę przeglądać i pobierać pliki mojego Projektu, aby zweryfikować, co zostało przesłane. *(C1.1)*
- **US-4.5** — Jako Promotor chcę przeglądać Pracę i Materiały Pomocnicze Zespołów, którymi się opiekuję, aby sprawować nadzór merytoryczny. *(C2.1)*
- **US-4.6** — Jako Promotor chcę przeglądać Prace i Materiały Pomocnicze innych Zespołów z bieżącej i poprzednich Edycji, aby porównywać poziom prac i czerpać wzorce. *(C2.3)*
- **US-4.7** — Jako Recenzent chcę przeglądać Pracę i Materiały Pomocnicze przydzielonych Projektów, aby rzetelnie je ocenić. *(C3.1)*
- **US-4.8** — Jako Sponsor chcę mieć wgląd w Prace i Materiały Pomocnicze wszystkich Projektów w Edycji, aby kontrolować kompletność zgłoszeń. *(C5.1)*
- **US-4.9** — Jako Sponsor chcę móc usuwać Prace i Materiały Pomocnicze, aby kontrolować przestrzeganie obowiązujących regulaminów i praw. *(nowa względem Etapu I — moderacja treści wykryta przy budowie diagramu PU; rozszerza C5.1, dotyczy usuwania, a nie edycji plików, więc nie narusza W1)*

## E5. Zgody i publiczne udostępnianie

- **US-5.1** — Jako Członek Zespołu chcę wyrazić zgodę na publiczne udostępnienie mojego Projektu, aby umożliwić jego prezentację Widzom. *(C1.2, RB9)*
- **US-5.2** — Jako Członek Zespołu chcę wycofać wcześniej wyrażoną zgodę, aby zachować kontrolę nad publikacją mojej pracy. *(C1.2, RB9)*
- **US-5.3** — Jako Członek Zespołu chcę widzieć, którzy Członkowie mojego Zespołu wyrazili zgodę, aby wiedzieć, czy Projekt może być publiczny. *(C1.2, RB9)*
- **US-5.4** — Jako Widz chcę przeglądać Prace i Materiały Pomocnicze Projektów udostępnionych publicznie, aby poznać dorobek zespołów. *(C7.1, RB9)*
- **US-5.5** — Jako Widz chcę pobierać udostępnione publicznie pliki, aby zapoznać się z nimi poza systemem. *(C7.1, RB9)*
- **US-5.6** — Jako Widz chcę przeglądać Projekty z archiwalnych Edycji, aby śledzić rozwój prac z poprzednich lat. *(C7.1)*

## E6. Ocena Projektów

- **US-6.1** — Jako Przewodniczący Rady Naukowej chcę zdefiniować Kryteria Oceniania dla Edycji, aby ujednolicić podstawę oceny wszystkich Projektów. *(C4.1)*
- **US-6.2** — Jako Przewodniczący Rady Naukowej chcę opublikować Kryteria Oceniania, aby Recenzenci mieli do nich dostęp przed rozpoczęciem oceniania. *(C4.1)*
- **US-6.3** — Jako Przewodniczący Rady Naukowej chcę utworzyć Zespoły Oceniające z co najmniej dwóch Recenzentów, aby rozdzielić ocenianie między członków Rady Naukowej. *(C4.2)*
- **US-6.4** — Jako Przewodniczący Rady Naukowej chcę przypisać Zespoły Oceniające do Projektów, aby każdy Projekt miał wyznaczonych oceniających. *(C4.2)*
- **US-6.5** — Jako Przewodniczący Rady Naukowej chcę, aby system blokował udział Recenzenta będącego Promotorem ocenianego Zespołu, aby wyeliminować konflikt interesów. *(C4.2, RB2, RB3)*
- **US-6.6** — Jako Recenzent chcę zobaczyć listę przydzielonych Projektów wraz z terminami ich Dni Prezentacji, aby zaplanować ocenianie. *(C3.1)*
- **US-6.7** — Jako Recenzent chcę mieć dostęp do aktualnych Kryteriów Oceniania, aby oceniać według obowiązujących zasad. *(C3.2, RB7)*
- **US-6.8** — Jako Recenzent chcę wystawić Ocenę Cząstkową dla Projektu w ramach każdego Kryterium Oceniania, aby wyrazić swoją ocenę merytoryczną. *(C3.3, RB4, RB12)*
- **US-6.9** — Jako Recenzent chcę edytować wystawioną Ocenę Cząstkową do momentu wyznaczenia Oceny Finalnej, aby poprawić ocenę po namyśle. *(C3.3, RB12)*
- **US-6.10** — Jako Przewodniczący Rady Naukowej chcę monitorować postęp oceniania, aby interweniować, gdy Recenzenci zalegają z Ocenami Cząstkowymi. *(C4.3)*
- **US-6.11** — Jako Przewodniczący Rady Naukowej chcę przeglądać zestawienie Ocen Cząstkowych, aby przygotować podstawę do wyznaczenia Oceny Finalnej. *(C4.3)*
- **US-6.12** — Jako Przewodniczący Rady Naukowej chcę wyznaczyć i zatwierdzić Ocenę Finalną Projektu, aby zakończyć proces jego oceny. *(C4.4, RB1, RB10)*
- **US-6.13** — Jako Członek Zespołu chcę widzieć Oceny Cząstkowe i Ocenę Finalną mojego Projektu, aby poznać wynik i uzasadnienie oceny. *(C1.3)*
- **US-6.14** — Jako Promotor chcę widzieć Oceny Cząstkowe i Oceny Finalne moich Zespołów Projektowych, aby zweryfikować szczegółową ocenę. *(C2.2)*

## E7. Archiwum i obsługa organizacyjna

- **US-7.1** — Jako Członek Zespołu chcę zgłosić problem organizacyjny dotyczący Dnia Prezentacji, aby uzyskać wsparcie organizatora. *(C5.2)*
- **US-7.2** — Jako Pracownik chcę zgłosić problem organizacyjny dotyczący Dnia Prezentacji, aby usprawnić przebieg wydarzenia. *(C5.2)*
- **US-7.3** — Jako Sponsor chcę przeglądać zgłoszone problemy organizacyjne, aby reagować na bieżąco. *(C5.2)*
- **US-7.4** — Jako Sponsor chcę archiwizować Edycję wraz z Pracami i Materiałami Pomocniczymi, aby zachować dorobek dla przyszłych edycji. *(C5.3)*
- **US-7.5** — Jako Sponsor chcę przeglądać strukturę Edycji, harmonogram Dni Prezentacji i kompletność plików, aby kontrolować organizację wydarzenia. *(C5.1)*

## E8. Rozliczenie kursu

- **US-8.1** — Jako Koordynator Kursu chcę zobaczyć zestawienie Ocen Finalnych wszystkich Projektów w Edycji, aby zatwierdzić zaliczenie kursu. *(C6.1)*
- **US-8.2** — Jako Koordynator Kursu chcę wyeksportować Oceny Finalne do pliku CSV lub XLSX, aby przenieść je do systemów uczelnianych. *(C6.2)*

# **Diagramy przypadków użycia**

## Mapowanie pakietów

| Pakiet | Epik | Przypadki użycia | Historyjki | Aktorzy |
| :--- | :--- | :--- | :--- | :--- |
| **E1** | Konta, role i dostęp do systemu | UC1_1–UC1_4 | US-1.1–US-1.5 (US-1.6, US-1.7 jako ograniczenia) | Niezalogowany, Zalogowany, Sponsor, Baza |
| **E2** | Wydarzenie, Edycje i Dni Prezentacji | UC2_1–UC2_6 | US-2.1–US-2.8 | Sponsor, Uczestnik Zespołu Projektowego (Członek Zespołu / Promotor), Widz |
| **E3** | Zespoły Projektowe i Projekty | UC3_1–UC3_2 | US-3.1–US-3.6 | Sponsor, Uczestnik Zespołu Projektowego (Członek Zespołu / Promotor) |
| **E4** | Prace i Materiały Pomocnicze | UC4_1–UC4_4 | US-4.1–US-4.9 | Członek Zespołu, Promotor, Recenzent, Sponsor |
| **E5** | Zgody i publiczne udostępnianie | UC5_1–UC5_2 | US-5.1–US-5.6 | Członek Zespołu, Widz |
| **E6** | Ocena Projektów | UC6_1–UC6_5 | US-6.1–US-6.14 | Przewodniczący Rady Naukowej, Recenzent, Uczestnik Zespołu Projektowego (Członek Zespołu / Promotor) |
| **E7** | Archiwum i obsługa organizacyjna | UC7_1–UC7_4 | US-7.1–US-7.5 | Sponsor, Zgłaszający problem organizacyjny (Członek Zespołu / Pracownik) |
| **E8** | Rozliczenie kursu | UC8_1 | US-8.1–US-8.2 | Koordynator Kursu |

## Opisy streszczające przypadków użycia

| UC | Nazwa | Aktor | Opis streszczający | Historyjki |
| :--- | :--- | :--- | :--- | :--- |
| **UC1_1** | Logowanie | Niezalogowany użytkownik | Uwierzytelnienie użytkownika w systemie, po którym system udostępnia wyłącznie funkcje przewidziane dla jego roli. | US-1.1 |
| **UC1_2** | Wylogowanie | Zalogowany uczestnik | Zakończenie sesji użytkownika, aby zabezpieczyć dane na współdzielonym komputerze. | US-1.2 |
| **UC1_3** | Zarządzanie kontami | Sponsor, Zewnętrzna baza | Przeglądanie kont Pracowników i Studentów, import ich danych z pliku CSV (źródło: zewnętrzna baza) oraz ręczne dodawanie i edycja kont. | US-1.3, US-1.4 |
| **UC1_4** | Nadawanie ról w Edycji | Sponsor | Przypisanie Pracownikom ról Promotora, Recenzenta lub Koordynatora Kursu w ramach Edycji. | US-1.5 |
| **UC2_1** | Zarządzanie Wydarzeniem | Sponsor | Utworzenie i przeglądanie Wydarzenia ZPI-day, które grupuje jego Edycje. | US-2.1 |
| **UC2_2** | Zarządzanie Edycjami | Sponsor | Przeglądanie, dodawanie i edycja Edycji (daty rozpoczęcia i zakończenia) oraz zmiana jej statusu (trwająca, zakończona, zarchiwizowana). | US-2.2, US-2.4 |
| **UC2_3** | Zarządzanie Dniami Prezentacji | Sponsor | Definiowanie i przeglądanie Dni Prezentacji w ramach Edycji, z datą mieszczącą się w terminie Edycji. | US-2.3 |
| **UC2_4** | Powoływanie Rady Naukowej | Sponsor | Powołanie Rady Naukowej z co najmniej dwóch Recenzentów i wskazanie jej Przewodniczącego. | US-2.5 |
| **UC2_5** | Przeglądanie harmonogramu Zespołów | Uczestnik Zespołu Projektowego | Wyświetlenie terminów Dni Prezentacji: Członek Zespołu widzi termin własnego Zespołu, Promotor terminy opiekowanych Zespołów. | US-2.6, US-2.7 |
| **UC2_6** | Przeglądanie informacji o Wydarzeniu | Niezalogowany użytkownik / Widz | Publiczny wgląd w informacje o Wydarzeniu i harmonogram Dni Prezentacji. | US-2.8 |
| **UC3_1** | Zarządzanie Zespołami Projektowymi | Sponsor | Rejestracja Zespołu Projektowego w Edycji wraz z jego Projektem, przypisanie 3–5 Członków, Promotora i Dnia Prezentacji. | US-3.1–US-3.4 |
| **UC3_2** | Przeglądanie Zespołów Projektowych | Uczestnik Zespołu Projektowego | Podgląd składu Zespołu, Promotora i Dnia Prezentacji (Członek) albo listy opiekowanych Zespołów (Promotor). | US-3.5, US-3.6 |
| **UC4_1** | Zarządzanie plikami Projektu | Członek Zespołu | Przesyłanie Pracy oraz Materiałów Pomocniczych (Fiszka, Prezentacja, Plakat), zastępowanie ich nowymi wersjami oraz przeglądanie i pobieranie plików własnego Projektu. | US-4.1–US-4.4 |
| **UC4_2** | Przeglądanie plików przez Promotora | Promotor | Przeglądanie Prac i Materiałów Pomocniczych opiekowanych Zespołów oraz innych Zespołów z bieżącej i poprzednich Edycji. | US-4.5, US-4.6 |
| **UC4_3** | Przeglądanie plików przydzielonych Projektów | Recenzent | Przeglądanie Pracy i Materiałów Pomocniczych Projektów przydzielonych do oceny. | US-4.7 |
| **UC4_4** | Kontrola i moderacja plików Edycji | Sponsor | Wgląd w Prace i Materiały Pomocnicze wszystkich Projektów Edycji oraz usuwanie plików niezgodnych z regulaminami i prawami. | US-4.8, US-4.9 |
| **UC5_1** | Zgody na publikację | Członek Zespołu | Wyrażanie i wycofywanie zgody na publiczne udostępnienie Projektu oraz podgląd zgód pozostałych Członków Zespołu. | US-5.1–US-5.3 |
| **UC5_2** | Projekty udostępnione publicznie | Niezalogowany użytkownik / Widz | Przeglądanie i pobieranie Prac i Materiałów Pomocniczych Projektów, na których udostępnienie zgodzili się wszyscy Członkowie (RB9), także z archiwalnych Edycji. | US-5.4–US-5.6 |
| **UC6_1** | Kryteria Oceniania | Przewodniczący Rady Naukowej | Definiowanie Kryteriów Oceniania Edycji (nazwa, opis, waga) i ich publikacja dla Recenzentów. | US-6.1, US-6.2 |
| **UC6_2** | Zespoły Oceniające | Przewodniczący Rady Naukowej | Tworzenie Zespołów Oceniających z co najmniej dwóch Recenzentów i przypisywanie ich do Projektów, z blokadą konfliktu interesów (RB2, RB3). | US-6.3–US-6.5 |
| **UC6_3** | Ocenianie Projektu | Recenzent | Przegląd przydzielonych Projektów z terminami oraz wystawianie i edycja Ocen Cząstkowych w każdym opublikowanym Kryterium Oceniania. | US-6.6–US-6.9 |
| **UC6_4** | Ocena Finalna | Przewodniczący Rady Naukowej | Monitorowanie postępu oceniania, przegląd zestawienia Ocen Cząstkowych oraz wyznaczenie i zatwierdzenie Oceny Finalnej Projektu. | US-6.10–US-6.12 |
| **UC6_5** | Przeglądanie ocen Projektu | Uczestnik Zespołu Projektowego | Podgląd Ocen Cząstkowych i Oceny Finalnej: Członek Zespołu własnego Projektu, Promotor Projektów opiekowanych Zespołów. | US-6.13, US-6.14 |
| **UC7_1** | Zgłaszanie problemów organizacyjnych | Zgłaszający problem organizacyjny | Zgłoszenie problemu organizacyjnego dotyczącego Dnia Prezentacji przez Członka Zespołu lub Pracownika. | US-7.1, US-7.2 |
| **UC7_2** | Obsługa problemów organizacyjnych | Sponsor | Przeglądanie zgłoszonych problemów organizacyjnych i reagowanie na nie. | US-7.3 |
| **UC7_3** | Archiwizacja Edycji | Sponsor | Zarchiwizowanie zakończonej Edycji wraz z jej Pracami i Materiałami Pomocniczymi. | US-7.4 |
| **UC7_4** | Kontrola organizacyjna Edycji | Sponsor | Przegląd struktury Edycji, harmonogramu Dni Prezentacji i kompletności plików. | US-7.5 |
| **UC8_1** | Rozliczenie kursu | Koordynator Kursu | Przegląd zestawienia Ocen Finalnych wszystkich Projektów Edycji i ich eksport do pliku CSV lub XLSX. | US-8.1, US-8.2 |

## Aktorzy i hierarchia ról

Role dziedziczą uprawnienia po rolach nadrzędnych (`──▷`), przypadek użycia podpinamy do aktora najbardziej ogólnego, który ma do niego prawo. Wyjątkiem jest aktor zewnętrzny (system) przy imporcie danych (UC1_3), który uczestniczy w tym PU faktycznie.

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
actor Uczestnik("Uczestnik Zespołu Projektowego (rola abstrakcyjna)")
actor Zglaszajacy("Zgłaszający problem organizacyjny (rola abstrakcyjna)")
actor Baza("Zewnętrzna baza pracowników i studentów") <<External>>

Zalogowany --|> Niezalogowany
Sponsor --|> Zalogowany
Pracownik --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Recenzent --|> Pracownik
Przewodniczacy --|> Recenzent
Koordynator --|> Pracownik
Czlonek --|> Uczestnik
Promotor --|> Uczestnik
Czlonek --|> Zglaszajacy
Pracownik --|> Zglaszajacy
```

- **Uczestnik Zespołu Projektowego** to rola abstrakcyjna, po której dziedziczą Członek Zespołu i Promotor. Pozwala podpiąć do jednego PU (UC2_5, UC3_2, UC6_5) jednego aktora zamiast dwóch: Członka Zespołu i Promotora, którzy nie uczestniczą w tych PU jednocześnie.
- **Zgłaszający problem organizacyjny** to rola abstrakcyjna, po której dziedziczą Członek Zespołu i Pracownik (UC7_1).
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
actor Uczestnik("Uczestnik Zespołu Projektowego (rola abstrakcyjna)")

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
Czlonek --|> Uczestnik
Promotor --|> Uczestnik

Sponsor --> UC2_1
Sponsor --> UC2_2
Sponsor --> UC2_3
Sponsor --> UC2_4
Uczestnik --> UC2_5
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
actor Uczestnik("Uczestnik Zespołu Projektowego (rola abstrakcyjna)")

systemBoundary E3("E3. Zespoły Projektowe i Projekty")@{ type: package }
  UC3_1("Zarządzanie Zespołami Projektowymi — US-3.1–US-3.4")
  UC3_2("Przeglądanie Zespołów Projektowych — US-3.5, US-3.6")
end

Sponsor --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Pracownik --|> Zalogowany
Czlonek --|> Uczestnik
Promotor --|> Uczestnik

Sponsor --> UC3_1
Uczestnik --> UC3_2

note for UC3_1 "Edycja + Członkowie + Promotor"
```

## E4. Prace i Materiały Pomocnicze

Przesyłanie i wersjonowanie plików Projektu (Członek) oraz przeglądanie prac osobno dla każdej roli: Promotor, Recenzent i Sponsor (US-4.8 i US-4.9 należą tu, do domeny plików). Każdy PU ma jednego aktora, a Sponsor ma osobny PU moderacji — nie przesyła i nie edytuje plików (W1).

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
  UC4_1("Zarządzanie plikami Projektu — US-4.1–US-4.4")
  UC4_2("Przeglądanie plików przez Promotora — US-4.5, US-4.6")
  UC4_3("Przeglądanie plików przydzielonych Projektów — US-4.7")
  UC4_4("Kontrola i moderacja plików Edycji — US-4.8, US-4.9")
end

Sponsor --|> Zalogowany
Czlonek --|> Zalogowany
Promotor --|> Pracownik
Recenzent --|> Pracownik
Pracownik --|> Zalogowany

Czlonek --> UC4_1
Promotor --> UC4_2
Recenzent --> UC4_3
Sponsor --> UC4_4

note for UC4_3 "Projekt przydzielony Recenzentowi (UC6_2)"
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
actor Uczestnik("Uczestnik Zespołu Projektowego (rola abstrakcyjna)")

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
Czlonek --|> Uczestnik
Promotor --|> Uczestnik

Przewodniczacy --> UC6_1
Przewodniczacy --> UC6_2
Recenzent --> UC6_3
Przewodniczacy --> UC6_4
Uczestnik --> UC6_5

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
actor Zglaszajacy("Zgłaszający problem organizacyjny (rola abstrakcyjna)")

systemBoundary E7("E7. Archiwum i obsługa organizacyjna")@{ type: package }
  UC7_1("Zgłaszanie problemów organizacyjnych — US-7.1, US-7.2")
  UC7_2("Obsługa problemów organizacyjnych — US-7.3")
  UC7_3("Archiwizacja Edycji — US-7.4")
  UC7_4("Kontrola organizacyjna Edycji — US-7.5")
end

Czlonek --|> Zalogowany
Pracownik --|> Zalogowany
Sponsor --|> Zalogowany
Czlonek --|> Zglaszajacy
Pracownik --|> Zglaszajacy

Zglaszajacy --> UC7_1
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

# **Specyfikacja przypadków uzycia**

## 1. Mapowanie przypadków użycia

| UC | Nazwa | Historyjki | Aktorzy | Warunek wstępny |
| :--- | :--- | :--- | :--- | :--- |
| **UC2_5** | Przeglądanie harmonogramu Zespołów | US-2.6, US-2.7 | Uczestnik Zespołu Projektowego (Członek Zespołu, Promotor) | zalogowany użytkownik |
| **UC6_1** | Kryteria Oceniania | US-6.1, US-6.2 | Przewodniczący Rady Naukowej | Edycja z powołaną Radą Naukową |
| **UC6_3** | Ocenianie Projektu | US-6.6–US-6.9 | Recenzent | Recenzent w Zespole Oceniającym (UC6_2) |
| **UC6_5** | Przeglądanie ocen Projektu | US-6.13, US-6.14 | Uczestnik Zespołu Projektowego (Członek Zespołu, Promotor) | Projekt istnieje; dostęp wg roli (US-1.7) |

**Reguły powiązane:** RB1, RB2, RB4, RB5, RB6, RB7, RB8, RB10, RB12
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
 - **RB12 (Blokada edycji Oceny Cząstkowej po wyznaczeniu Oceny Finalnej)** — *reguła dodana w Etapie II, wynika z C3.3 („do momentu wyznaczenia Oceny Finalnej”)*  
 Recenzent może wystawić lub zmienić Ocenę Cząstkową dotyczącą Projektu tylko wtedy, gdy Przewodniczący Rady Naukowej nie wyznaczył jeszcze Oceny Finalnej dotyczącej tego Projektu.

---

## 2. Specyfikacja wejścia/wyjścia per historyjka

> Każdy wiersz to jeden pin wejściowy/wyjściowy dopięty do typu z modelu informacyjnego.

### UC2_5 — Przeglądanie harmonogramu Zespołów

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-2.6** | `członek: CzłonekZespołu` (z sesji) | `zespół: ZespółProjektowy.nazwa`, `dzień: DzieńPrezentacji {data, godzina}`, `edycja: Edycja.rokAkademicki` | RB5, RB8 | „Członek nie należy do żadnego Zespołu"; „Zespół bez przypisanego Dnia Prezentacji"; „Dzień poza granicami Edycji (RB8)" |
| **US-2.7** | `promotor: Promotor` (z sesji) | `lista: {ZespółProjektowy.nazwa, DzieńPrezentacji.data, godzina, Edycja.rokAkademicki}` | RB5, RB8 | „Promotor nie opiekuje się żadnym Zespołem"; „Brak Dnia Prezentacji dla Zespołu"; „Dzień poza granicami Edycji (RB8)" |

### UC6_1 — Kryteria Oceniania

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-6.1** | `przewodniczący: PrzewodniczącyRadyNaukowej` (z sesji), `nazwa: String`, `opis: String`, `waga: Decimal [0..100]`, `edycja: Edycja` | `kryterium: KryteriumOceniania {nazwa, opis, waga, status=robocze}` | RB7 + unikalność nazwy w Edycji | „Kryterium o tej nazwie już istnieje w Edycji"; „Waga poza zakresem 0–100"; „Edycja bez Rady Naukowej" |
| **US-6.2** | `przewodniczący`, `edycja: Edycja` | `kryterium.status: = opublikowane` (dla całego zestawu) | RB7 | „Brak zdefiniowanych Kryteriów"; „Kryteria już opublikowane" |

### UC6_3 — Ocenianie Projektu

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-6.6** | `recenzent: Recenzent` (z sesji) | `lista: {Projekt.tytuł, ZespółProjektowy.nazwa, DzieńPrezentacji.data, godzina}` | RB6, RB2 | „Recenzent nie jest w Zespole Oceniającym"; „Brak przydzielonych Projektów" |
| **US-6.7** | `recenzent`, `edycja: Edycja` | `lista: KryteriumOceniania[status=opublikowane]` | RB7 | „Kryteria nieopublikowane"; „Brak Kryteriów w Edycji" |
| **US-6.8** | `projekt: Projekt`, `kryterium: KryteriumOceniania`, `wartość: Decimal [0..5]`, `komentarz: String` | `ocena: OcenaCząstkowa {wartość, dataWystawienia, komentarz}` | RB4, RB7, RB2, RB6, RB12 | „Ocena już istnieje dla tego Kryterium (RB4) → edycja"; „Wartość poza skalą 0–5"; „Kryterium nieopublikowane"; „Konflikt interesów Recenzent–Promotor (RB2)"; „Ocena Finalna już wyznaczona (RB12)" |
| **US-6.9** | `ocena: OcenaCząstkowa`, `nowaWartość: Decimal [0..5]`, `nowyKomentarz: String` | `ocena: OcenaCząstkowa` (zaktualizowana) | RB12, RB4 | „Ocena Finalna już wyznaczona (RB12)"; „Brak Oceny Cząstkowej do edycji" |

### UC6_5 — Przeglądanie ocen Projektu

| Historyjka | Wejście (pin → typ) | Wyjście (pin → typ) | Reguły | Wątki alternatywne (tytuły) |
| :--- | :--- | :--- | :--- | :--- |
| **US-6.13** | `członek: CzłonekZespołu` (z sesji) | `ocenyCząstkowe: OcenaCząstkowa* {kryterium, wartość, komentarz, data}`, `ocenaFinalna: OcenaFinalna {wartość, dataWyznaczenia}` | RB1, RB10, US-1.7 | „Projekt nie w pełni oceniony (RB1)"; „Ocena Finalna jeszcze nie wyznaczona"; „Brak uprawnień — Sponsor (US-1.7)" |
| **US-6.14** | `promotor: Promotor` (z sesji) | `lista per Zespół: {Projekt, OcenaCząstkowa*, OcenaFinalna}` | RB1, RB10, RB2 | „Promotor bez opiekowanych Zespołów"; „Zespół nie w pełni oceniony" |

---

## 3. Diagramy aktywności (PlantUML)

### 3.0 Konwencja zapisu pinów i przepływów danych

PlantUML nie ma pinów, dlatego każdy pin zapisaliśmy dwukrotnie: (a) w nocie `in:` / `out:` przy akcji na diagramie, (b) w tabeli „Specyfikacja pinów" pod diagramem (akcja, pin, kierunek, typ, krotność, źródło/cel przepływu, atrybuty użyte). Obie formy są ze sobą zgodne.

- **Zapis pinu:** `nazwa : Typ[krotność]`. Typ to klasa z Modelu informacyjnego albo typ prosty (`String`, `Boolean`, `Decimal`). Brak krotności oznacza `[1]`.
- **`in:`** — pin wejściowy akcji. **`out:`** — pin wyjściowy akcji.
- **`<== <<datastore>> : Klasa`** — odczyt ze zbioru instancji klasy (magazyn danych). 
**`==> <<datastore>> : Klasa`** — zapis do magazynu.
- **Przepływ obiektowy:** pin `out` jednej akcji jest połączony z pinem `in` **o tej samej nazwie** w kolejnej akcji (wzdłuż krawędzi diagramu). Wszystkie takie połączenia wypisano w kolumnie „Przepływ" tabel. Pin bez źródła w tabeli to **parametr diagramu** (z sesji albo z działania użytkownika) — wypisany w „Parametrach wejściowych".
- **Korzeń grafu:** dla każdego diagramu wskazano obiekt, od którego nawigujemy po Modelu informacyjnym; atrybuty widoczne w interfejsie wypisano w kolumnie „Atrybuty / nawigacja".
- **Warunki decyzji** w `[ ]` są oparte na pinach typu `Boolean`, pinie `przycisk : String` albo na sprawdzeniu pustości pinu `[0..1]` / `[0..*]`.
- **Stereotypy akcji:** `<<EventDriven>>` — akcja użytkownika (tor aktora), `<<Validate>>` — walidacja, `<<PresentationMessage>>` — komunikat. Akcje komunikatów „Poinformowanie o …" nie mają pinów danych (komunikat o stałej treści).
- **Tory:** aktor — Warstwa prezentacji — Warstwa logiki.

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

|Uczestnik Zespołu Projektowego|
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
    <== <<datastore>> : Edycja
    out: zespoly : ZespolProjektowy[0..1]
    out: dni : DzienPrezentacji[0..1]
    out: edycje : Edycja[0..1]
  end note
else ([rola == Promotor])
  :Odczytanie Zespołów Promotora
  i ich Dni Prezentacji;
  note right
    in: promotor : Promotor
    <== <<datastore>> : ZespolProjektowy
    <== <<datastore>> : DzienPrezentacji
    <== <<datastore>> : Edycja
    out: zespoly : ZespolProjektowy[0..*]
    out: dni : DzienPrezentacji[0..*]
    out: edycje : Edycja[0..*]
  end note
endif

:<<Validate>>
Weryfikacja kompletności i spójności harmonogramu;
note right
  in: zespoly : ZespolProjektowy[0..*]
  in: dni : DzienPrezentacji[0..*]
  in: edycje : Edycja[0..*]
  out: zespolIstnieje : Boolean
  out: dniPrzypisane : Boolean
  out: dniZgodne : Boolean
  ----
  **Sprawdzenie:**
  1. zespoly niepuste
  2. każdy Zespół ma Dzień (dni niepuste)
  3. RB5, RB8: Dzień w tej samej Edycji
  i w jej granicach dat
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
Zespół → Dzień Prezentacji (data, godzina), Edycja;
note right
  in: zespoly : ZespolProjektowy[0..*]
  in: dni : DzienPrezentacji[0..*]
  in: edycje : Edycja[0..*]
end note

stop
@enduml
```

**Wątki alternatywne:** (A) Członek bez Zespołu; (B) Zespół bez Dnia Prezentacji; (C) Dzień poza granicami Edycji (RB8).

**Parametry wejściowe diagramu (korzeń grafu):** `czlonek : CzlonekZespolu [0..1]` albo `promotor : Promotor [0..1]` — dokładnie jeden z nich jest ustawiony (zalogowany użytkownik, z sesji); rozgałęzienie `[rola == …]` to sprawdzenie, który pin jest ustawiony. Nawigacja po modelu: `CzlonekZespolu → ZespolProjektowy` (składa się z) `→ DzienPrezentacji` (prezentuje w) oraz `→ Edycja` (obejmuje); `Promotor → ZespolProjektowy` (opiekuje się) `→ …` analogicznie.

**Specyfikacja pinów — UC2_5**

| Akcja | Pin | Kier. | Typ[krotność] | Przepływ (źródło → cel) | Atrybuty / nawigacja |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Odczytanie Zespołu Członka i Dnia Prezentacji | `czlonek` | in | CzlonekZespolu[1] | parametr diagramu (sesja) | korzeń grafu |
| | ZespolProjektowy, DzienPrezentacji, Edycja | in (datastore) | zbiory klas | odczyt | nawigacja j.w. |
| | `zespoly` | out | ZespolProjektowy[0..1] | → Weryfikacja.`zespoly`, → Prezentacja.`zespoly` | `nazwa` |
| | `dni` | out | DzienPrezentacji[0..1] | → Weryfikacja.`dni`, → Prezentacja.`dni` | `data`, `godzina` |
| | `edycje` | out | Edycja[0..1] | → Weryfikacja.`edycje`, → Prezentacja.`edycje` | `rokAkademicki`, `dataRozpoczecia`, `dataZakonczenia` |
| Odczytanie Zespołów Promotora i ich Dni | `promotor` | in | Promotor[1] | parametr diagramu (sesja) | korzeń grafu |
| | ZespolProjektowy, DzienPrezentacji, Edycja | in (datastore) | zbiory klas | odczyt | nawigacja j.w. |
| | `zespoly`, `dni`, `edycje` | out | ZespolProjektowy[0..*], DzienPrezentacji[0..*], Edycja[0..*] | jak wyżej (gałąź alternatywna łączy się w węźle scalającym przed Weryfikacją) | atrybuty jak wyżej |
| Weryfikacja kompletności i spójności harmonogramu | `zespoly` | in | ZespolProjektowy[0..*] | ← akcja odczytu (obie gałęzie) | |
| | `dni` | in | DzienPrezentacji[0..*] | ← akcja odczytu | `data`, `godzina` |
| | `edycje` | in | Edycja[0..*] | ← akcja odczytu | `dataRozpoczecia`, `dataZakonczenia` (RB8) |
| | `zespolIstnieje` | out | Boolean | → warunek 1. decyzji | `zespoly` niepuste |
| | `dniPrzypisane` | out | Boolean | → warunek 2. decyzji | każdy Zespół ma Dzień |
| | `dniZgodne` | out | Boolean | → warunek 3. decyzji | RB5, RB8 |
| Poinformowanie o braku Zespołu / braku Dnia / błędzie spójności | — | — | brak pinów danych | komunikaty stałe | — |
| Prezentacja harmonogramu | `zespoly` | in | ZespolProjektowy[0..*] | ← akcja odczytu | `nazwa` |
| | `dni` | in | DzienPrezentacji[0..*] | ← akcja odczytu | `data`, `godzina` |
| | `edycje` | in | Edycja[0..*] | ← akcja odczytu | `rokAkademicki` |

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
  in: przewodniczacy : PrzewodniczacyRadyNaukowej
  in: edycja : Edycja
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

**Parametry wejściowe diagramu (korzeń grafu):** `przewodniczacy : PrzewodniczacyRadyNaukowej [1]` (z sesji) oraz `edycja : Edycja [1]` (Edycja, w której Przewodniczący kieruje Radą Naukową — kontekst sesji). Nawigacja po modelu: `Edycja → RadaNaukowa` (posiada), `Edycja → KryteriumOceniania` (ma), `PrzewodniczacyRadyNaukowej → KryteriumOceniania` (wyznacza).

**Specyfikacja pinów — UC6_1**

| Akcja | Pin | Kier. | Typ[krotność] | Przepływ (źródło → cel) | Atrybuty / nawigacja |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Odczytanie Edycji i powołanej Rady Naukowej | `edycja` | in | Edycja[1] | parametr diagramu | korzeń grafu |
| | RadaNaukowa | in (datastore) | zbiór klasy | odczyt | `Edycja → RadaNaukowa` |
| | `rada` | out | RadaNaukowa[0..1] | → warunek decyzji „Edycja bez Rady" (`rada` puste) | — |
| Odczytanie Kryteriów Oceniania Edycji | `edycja` | in | Edycja[1] | parametr diagramu | |
| | KryteriumOceniania | in (datastore) | zbiór klasy | odczyt | |
| | `kryteria` | out | KryteriumOceniania[0..*] | → Prezentacja listy.`kryteria`; → Weryfikacja.`kryteria` | `nazwa`, `opis`, `waga`, `status` |
| Prezentacja listy Kryteriów | `kryteria` | in | KryteriumOceniania[0..*] | ← Odczytanie Kryteriów | `nazwa`, `opis`, `waga`, `status` |
| Wybór operacji na liście | `przycisk` | out | String | → warunki decyzji | wartości: `btnAnuluj`, `btnOpublikujKryteria`, `btnNoweKryterium` |
| Odczytanie Kryteriów roboczych | `edycja` | in | Edycja[1] | parametr diagramu | |
| | KryteriumOceniania | in (datastore) | zbiór klasy | odczyt | filtr `status = robocze` (StatusKryterium) |
| | `kryteriaRobocze` | out | KryteriumOceniania[0..*] | → decyzja „brak Kryteriów roboczych" (puste); → Zmiana statusu | |
| Zmiana statusu na „opublikowane" | `kryteriaRobocze` | in | KryteriumOceniania[0..*] | ← Odczytanie Kryteriów roboczych | |
| | KryteriumOceniania | out (datastore) | zbiór klasy | zapis | `status := opublikowane` |
| | `kryteriaOpublikowane` | out | KryteriumOceniania[0..*] | → Potwierdzenie opublikowania | |
| Potwierdzenie opublikowania | `kryteriaOpublikowane` | in | KryteriumOceniania[0..*] | ← Zmiana statusu | komunikat: „Kryteria Oceniania zostały opublikowane." |
| Umożliwienie wprowadzenia danych Kryterium | — | — | brak pinów danych | formularz z polami `nazwa`, `opis`, `waga` | |
| Wprowadzenie danych Kryterium | `daneKryterium` | out | KryteriumOceniania[1] | → Weryfikacja.`daneKryterium`; → Zapisanie.`daneKryterium` | użytkownik podaje `nazwa : String`, `opis : String`, `waga : Decimal [0..100]`; `status` nie jest wprowadzany |
| | `przycisk` | out | String | → warunki decyzji | `btnZapisz`, `btnAnuluj` |
| Weryfikacja poprawności danych Kryterium | `daneKryterium` | in | KryteriumOceniania[1] | ← Wprowadzenie danych | `nazwa`, `waga` |
| | `kryteria` | in | KryteriumOceniania[0..*] | ← Odczytanie Kryteriów Oceniania Edycji | `nazwa` (sprawdzenie unikalności w Edycji) |
| | `danePoprawne` | out | Boolean | → warunek pętli | |
| | `komunikatyBledow` | out | String[0..*] | → Prezentacja błędów walidacji | treści błędów: duplikat nazwy, waga poza 0–100 |
| Prezentacja błędów walidacji | `komunikatyBledow` | in | String[0..*] | ← Weryfikacja | |
| Zapisanie Kryterium ze statusem „robocze" | `daneKryterium` | in | KryteriumOceniania[1] | ← Wprowadzenie danych (ostatnia iteracja pętli) | |
| | `przewodniczacy` | in | PrzewodniczacyRadyNaukowej[1] | parametr diagramu | wiąże Kryterium relacją „wyznacza" (RB7) |
| | `edycja` | in | Edycja[1] | parametr diagramu | wiąże Kryterium relacją „ma" |
| | KryteriumOceniania | out (datastore) | zbiór klasy | zapis | `status := robocze` |
| | `zapisaneKryterium` | out | KryteriumOceniania[1] | → Potwierdzenie zapisania | |
| Potwierdzenie zapisania Kryterium | `zapisaneKryterium` | in | KryteriumOceniania[1] | ← Zapisanie | komunikat: „Kryterium [`nazwa`] zostało zapisane." |
| Poinformowanie o braku Rady / o rezygnacji / o braku Kryteriów do publikacji | — | — | brak pinów danych | komunikaty stałe | — |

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
  in: projekty : Projekt[0..*]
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
  <== <<datastore>> : ZespolOceniajacy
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
  <== <<datastore>> : ZespolProjektowy
  <== <<datastore>> : Promotor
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
  in: wybranyProjekt : Projekt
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
  Ocen Cząstkowych (RB12);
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
  in: wybranyProjekt : Projekt
  in: ocenaFinalna : OcenaFinalna[0..1]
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
    in: ocenyIstniejace : OcenaCzastkowa[0..*]
    out: ocenyDoZapisu : OcenaCzastkowa[0..*]
  end note
else ([Ocena Cząstkowa nie istnieje])
  :Utworzenie nowej Oceny Cząstkowej;
  note right
    in: ocenyCzastkowe : OcenaCzastkowa[0..*]
    in: recenzent : Recenzent
    in: wybranyProjekt : Projekt
    out: ocenyDoZapisu : OcenaCzastkowa[0..*]
  end note
endif

:Zapisanie Ocen Cząstkowych;
note right
  in: ocenyDoZapisu : OcenaCzastkowa[0..*]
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

**Wątki alternatywne:** (A) brak przydzielonych Projektów; (B) Recenzent poza Zespołem Oceniającym; (C) konflikt interesów (RB2); (D) Kryteria nieopublikowane; (E) Ocena już istnieje (RB4); (F) Ocena Finalna wyznaczona — blokada (RB12).

**Parametry wejściowe diagramu (korzeń grafu):** `recenzent : Recenzent [1]` (z sesji). Pozostałe obiekty wyprowadzane przez nawigację: `Recenzent → ZespolOceniajacy` (zawiera) `→ Projekt` (ocenia) `→ ZespolProjektowy` (realizuje) `→ DzienPrezentacji` (prezentuje w) oraz `→ Edycja` (obejmuje) `→ KryteriumOceniania` (ma). Edycja Projektu jest więc osiągalna z pinu `wybranyProjekt` i nie jest osobnym parametrem.

**Specyfikacja pinów — UC6_3**

| Akcja | Pin | Kier. | Typ[krotność] | Przepływ (źródło → cel) | Atrybuty / nawigacja |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Odczytanie Projektów przydzielonych Recenzentowi | `recenzent` | in | Recenzent[1] | parametr diagramu (sesja) | korzeń grafu |
| | ZespolOceniajacy, Projekt | in (datastore) | zbiory klas | odczyt | `Recenzent → ZespolOceniajacy → Projekt` |
| | `projekty` | out | Projekt[0..*] | → Prezentacja listy.`projekty`; → Wybór Projektu.`projekty` | `tytul`; przez nawigację `ZespolProjektowy.nazwa`, `DzienPrezentacji.data`, `godzina` |
| Prezentacja listy Projektów z terminami | `projekty` | in | Projekt[0..*] | ← Odczytanie Projektów | `tytul`, `ZespolProjektowy.nazwa`, `DzienPrezentacji.data/godzina` |
| Wybór Projektu z listy | `projekty` | in | Projekt[0..*] | ← Odczytanie Projektów | lista, z której użytkownik wybiera |
| | `wybranyProjekt` | out | Projekt[1] | → akcje: Weryfikacja dostępu, RB2, Odczytanie Kryteriów, Odczytanie Oceny Finalnej, Odczytanie Ocen Cząstkowych, Prezentacja Karty, Utworzenie oceny, Potwierdzenie | |
| | `przycisk` | out | String | → warunki decyzji | `btnWybierzProjekt`, `btnAnuluj` |
| Weryfikacja dostępu (RB6) | `recenzent`, `wybranyProjekt` | in | Recenzent[1], Projekt[1] | parametr diagramu; ← Wybór Projektu | |
| | ZespolOceniajacy | in (datastore) | zbiór klasy | odczyt | czy `recenzent` ∈ Zespół Oceniający, który ocenia `wybranyProjekt` |
| | `dostep` | out | Boolean | → warunek decyzji | |
| Weryfikacja braku konfliktu interesów (RB2) | `recenzent`, `wybranyProjekt` | in | Recenzent[1], Projekt[1] | j.w. | |
| | ZespolProjektowy, Promotor | in (datastore) | zbiory klas | odczyt | `Projekt → ZespolProjektowy → Promotor` ≠ `recenzent` |
| | `brakKonfliktu` | out | Boolean | → warunek decyzji | |
| Odczytanie Kryteriów Oceniania (RB7) | `wybranyProjekt` | in | Projekt[1] | ← Wybór Projektu | `Projekt → ZespolProjektowy → Edycja → KryteriumOceniania` |
| | KryteriumOceniania | in (datastore) | zbiór klasy | odczyt | filtr `status = opublikowane` |
| | `kryteria` | out | KryteriumOceniania[0..*] | → decyzja „brak Kryteriów" (puste); → Prezentacja Karty.`kryteria` | `nazwa`, `opis`, `waga` |
| Odczytanie Oceny Finalnej Projektu | `wybranyProjekt` | in | Projekt[1] | ← Wybór Projektu | |
| | OcenaFinalna | in (datastore) | zbiór klasy | odczyt | `Projekt → OcenaFinalna` |
| | `ocenaFinalna` | out | OcenaFinalna[0..1] | → decyzja „Ocena Finalna wyznaczona" (niepuste, RB12); → Prezentacja Karty | `wartosc` |
| Odczytanie istniejących Ocen Cząstkowych | `recenzent`, `wybranyProjekt` | in | Recenzent[1], Projekt[1] | j.w. | |
| | OcenaCzastkowa | in (datastore) | zbiór klasy | odczyt | oceny wystawione przez `recenzent` dla `wybranyProjekt` |
| | `ocenyIstniejace` | out | OcenaCzastkowa[0..*] | → Prezentacja Karty; → Wprowadzenie ocen; → Aktualizacja oceny | `wartosc`, `komentarz`, `dataWystawienia`, `KryteriumOceniania` |
| Prezentacja Karty Projektu i formularza | `wybranyProjekt` | in | Projekt[1] | ← Wybór Projektu | `tytul`, `ZespolProjektowy.nazwa` (nagłówek karty) |
| | `ocenaFinalna` | in | OcenaFinalna[0..1] | ← Odczytanie Oceny Finalnej | puste → „— (nie wyznaczona)" |
| | `kryteria` | in | KryteriumOceniania[0..*] | ← Odczytanie Kryteriów | `nazwa`, `waga` |
| | `ocenyIstniejace` | in | OcenaCzastkowa[0..*] | ← Odczytanie Ocen Cząstkowych | `wartosc`, `komentarz` |
| Wprowadzenie wartości i komentarzy | `ocenyIstniejace` | in | OcenaCzastkowa[0..*] | ← Odczytanie Ocen Cząstkowych (wartości wstępne formularza) | |
| | `ocenyCzastkowe` | out | OcenaCzastkowa[0..*] | → Weryfikacja; → Aktualizacja / Utworzenie | użytkownik podaje `wartosc : Decimal [0..5]`, `komentarz : String` dla wybranego `KryteriumOceniania` |
| | `przycisk` | out | String | → warunki decyzji | `btnZapisz`, `btnAnuluj` |
| Weryfikacja poprawności Ocen Cząstkowych | `ocenyCzastkowe` | in | OcenaCzastkowa[0..*] | ← Wprowadzenie ocen | `wartosc` |
| | `danePoprawne` | out | Boolean | → warunek pętli | |
| | `komunikatyBledow` | out | String[0..*] | → Prezentacja błędów | „Wartość poza skalą 0–5" |
| Prezentacja błędów walidacji | `komunikatyBledow` | in | String[0..*] | ← Weryfikacja | |
| Aktualizacja istniejącej Oceny Cząstkowej (gałąź RB4) | `ocenyCzastkowe` | in | OcenaCzastkowa[0..*] | ← Wprowadzenie ocen | |
| | `ocenyIstniejace` | in | OcenaCzastkowa[0..*] | ← Odczytanie Ocen Cząstkowych | wskazuje oceny do nadpisania (to samo Kryterium, RB4) |
| | `ocenyDoZapisu` | out | OcenaCzastkowa[0..*] | → Zapisanie (węzeł scalający obu gałęzi) | `wartosc`, `komentarz` |
| Utworzenie nowej Oceny Cząstkowej | `ocenyCzastkowe` | in | OcenaCzastkowa[0..*] | ← Wprowadzenie ocen | |
| | `recenzent`, `wybranyProjekt` | in | Recenzent[1], Projekt[1] | parametr diagramu; ← Wybór Projektu | wiąże ocenę relacjami „wystawia" i „dotyczy" |
| | `ocenyDoZapisu` | out | OcenaCzastkowa[0..*] | → Zapisanie | `dataWystawienia := data bieżąca` |
| Zapisanie Ocen Cząstkowych | `ocenyDoZapisu` | in | OcenaCzastkowa[0..*] | ← Aktualizacja / Utworzenie | |
| | OcenaCzastkowa | out (datastore) | zbiór klasy | zapis | |
| Potwierdzenie zapisania | `wybranyProjekt` | in | Projekt[1] | ← Wybór Projektu | komunikat: „Oceny Cząstkowe Projektu [`tytul`] zostały zapisane." |
| Poinformowanie o braku Projektów / uprawnień / konflikcie / braku Kryteriów / blokadzie (RB12) / rezygnacji | — | — | brak pinów danych | komunikaty stałe | — |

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

|Uczestnik Zespołu Projektowego|
start
|Warstwa prezentacji|
|Warstwa logiki|

:Weryfikacja uprawnień do przeglądania ocen
(US-1.7);
note right
  in: czlonek : CzlonekZespolu[0..1]
  in: promotor : Promotor[0..1]
  out: uprawnienia : Boolean
  ----
  uprawnienia = (czlonek niepusty) lub (promotor niepusty)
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
    out: projekty : Projekt[0..1]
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

**Wątki alternatywne:** (A) rola nieuprawniona (np. Sponsor lub Widz — US-1.7); (B) nie wszystkie Projekty w pełni ocenione (RB1); (C) co najmniej jeden Projekt bez Oceny Finalnej.

**Parametry wejściowe diagramu (korzeń grafu):** `czlonek : CzlonekZespolu [0..1]` albo `promotor : Promotor [0..1]` (zalogowany użytkownik, z sesji; ustawiony co najwyżej jeden). Pierwsza akcja sprawdza, czy ustawiony jest któryś z nich — dzięki temu nie jest potrzebny typ „Rola" spoza Modelu informacyjnego. Nawigacja po modelu: `CzlonekZespolu → ZespolProjektowy → Projekt`, `Promotor → ZespolProjektowy → Projekt`, następnie `Projekt → OcenaCzastkowa`, `Projekt → OcenaFinalna`.

**Specyfikacja pinów — UC6_5**

| Akcja | Pin | Kier. | Typ[krotność] | Przepływ (źródło → cel) | Atrybuty / nawigacja |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Weryfikacja uprawnień (US-1.7) | `czlonek` | in | CzlonekZespolu[0..1] | parametr diagramu (sesja) | korzeń grafu |
| | `promotor` | in | Promotor[0..1] | parametr diagramu (sesja) | korzeń grafu |
| | `uprawnienia` | out | Boolean | → warunek decyzji | `true` ⇔ `czlonek` lub `promotor` niepusty |
| Poinformowanie o braku uprawnień / niepełnej ocenie | — | — | brak pinów danych | komunikaty stałe | — |
| Odczytanie Projektu Zespołu Członka i jego Ocen Cząstkowych | `czlonek` | in | CzlonekZespolu[1] | parametr diagramu | |
| | Projekt, OcenaCzastkowa | in (datastore) | zbiory klas | odczyt | `CzlonekZespolu → ZespolProjektowy → Projekt → OcenaCzastkowa` |
| | `projekty` | out | Projekt[0..1] | → Odczytanie Ocen Finalnych.`projekty`; → Prezentacja.`projekty` | `tytul`, `wPelniOceniony` (RB1) |
| | `ocenyCzastkowe` | out | OcenaCzastkowa[0..*] | → Prezentacja.`ocenyCzastkowe` | `KryteriumOceniania`, `wartosc`, `komentarz`, `dataWystawienia` |
| Odczytanie Projektów Zespołów Promotora i ich Ocen Cząstkowych | `promotor` | in | Promotor[1] | parametr diagramu | |
| | Projekt, OcenaCzastkowa | in (datastore) | zbiory klas | odczyt | `Promotor → ZespolProjektowy → Projekt → OcenaCzastkowa` |
| | `projekty` | out | Projekt[0..*] | j.w. (węzeł scalający gałęzi przed Odczytaniem Ocen Finalnych) | `tytul`, `wPelniOceniony`, `ZespolProjektowy.nazwa` |
| | `ocenyCzastkowe` | out | OcenaCzastkowa[0..*] | j.w. | j.w. |
| Odczytanie Ocen Finalnych Projektów | `projekty` | in | Projekt[0..*] | ← akcja odczytu (obie gałęzie) | |
| | OcenaFinalna | in (datastore) | zbiór klasy | odczyt | `Projekt → OcenaFinalna` |
| | `ocenyFinalne` | out | OcenaFinalna[0..*] | → Prezentacja (obie gałęzie) | `wartosc`, `dataWyznaczenia`, `zatwierdzona` |
| Prezentacja Ocen Cząstkowych i Finalnych (RB1 spełnione) | `projekty` | in | Projekt[0..*] | ← akcja odczytu | warunek decyzji: `Projekt.wPelniOceniony == true` dla wszystkich |
| | `ocenyCzastkowe` | in | OcenaCzastkowa[0..*] | ← akcja odczytu | |
| | `ocenyFinalne` | in | OcenaFinalna[0..*] | ← Odczytanie Ocen Finalnych | |
| Prezentacja Ocen Cząstkowych i informacji o niewyznaczonych Ocenach Finalnych | `projekty`, `ocenyCzastkowe`, `ocenyFinalne` | in | Projekt[0..*], OcenaCzastkowa[0..*], OcenaFinalna[0..*] | jak wyżej | dla Projektu bez Oceny Finalnej wyświetlany komunikat „w toku" |

### 3.5 Zestawienie wejść i wyjść diagramów

| UC | Wejście diagramu (parametry) | Wyjście diagramu |
| :--- | :--- | :--- |
| UC2_5 | `czlonek : CzlonekZespolu[0..1]` albo `promotor : Promotor[0..1]` | `zespoly : ZespolProjektowy[0..*]`, `dni : DzienPrezentacji[0..*]`, `edycje : Edycja[0..*]` (prezentacja) |
| UC6_1 | `przewodniczacy : PrzewodniczacyRadyNaukowej`, `edycja : Edycja`, dane z formularza `daneKryterium : KryteriumOceniania {nazwa, opis, waga}`, `przycisk : String` | `zapisaneKryterium : KryteriumOceniania` lub `kryteriaOpublikowane : KryteriumOceniania[0..*]` |
| UC6_3 | `recenzent : Recenzent`, wybór `wybranyProjekt : Projekt`, `ocenyCzastkowe : OcenaCzastkowa[0..*] {wartosc, komentarz}`, `przycisk : String` | `ocenyDoZapisu : OcenaCzastkowa[0..*]` (zapis do magazynu) |
| UC6_5 | `czlonek : CzlonekZespolu[0..1]` albo `promotor : Promotor[0..1]` | `projekty : Projekt[0..*]`, `ocenyCzastkowe : OcenaCzastkowa[0..*]`, `ocenyFinalne : OcenaFinalna[0..*]` (prezentacja) |
| wszystkie | wybór użytkownika | `przycisk : String` (`btnAnuluj`, `btn…`) |

---

# **Model informacyjny**

> 🟨 klasy **rozważane** (występują w 4 PU); 
> 🟩 klasy/typy **nowe lub uzupełnione** względem modelu domenowego (P7 / US-1.1 / US-5.1); 
> ⬜ pozostałe klasy modelu.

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
  Edycja "1" -- "0..1" RadaNaukowa : posiada
  Edycja "1" -- "0..*" KryteriumOceniania : ma

  ZespolProjektowy "1" -- "1" Projekt : realizuje
  ZespolProjektowy "0..1" -- "3..5" CzlonekZespolu : składa się z
  ZespolProjektowy "1..*" -- "0..1" DzienPrezentacji : prezentuje w
  ZespolProjektowy "0..*" -- "1" Promotor : opiekuje się

  Pracownik <|-- Promotor
  Pracownik <|-- Recenzent
  Pracownik <|-- KoordynatorKursu
  Recenzent <|-- PrzewodniczacyRadyNaukowej

  RadaNaukowa "1..*" -- "1" PrzewodniczacyRadyNaukowej : kierowana przez
  RadaNaukowa "1..*" -- "2..*" Recenzent : zawiera

  PrzewodniczacyRadyNaukowej "1" -- "1..*" ZespolOceniajacy : dobiera
  PrzewodniczacyRadyNaukowej "1" -- "0..*" KryteriumOceniania : wyznacza
  PrzewodniczacyRadyNaukowej "1" -- "0..*" OcenaFinalna : wyznacza

  ZespolOceniajacy "0..*" -- "2..*" Recenzent : zawiera
  ZespolOceniajacy "0..1" -- "1..*" Projekt : ocenia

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

**Korekty krotności względem modelu domenowego (wynikają z wątków alternatywnych scenariuszy UC2_5, UC6_1, UC6_3):**
- Edycja — Rada Naukowa: `1 — 0..1` (Rada należy do jednej Edycji, a Edycja może jeszcze nie mieć Rady — wątek „Edycja bez Rady Naukowej"). Poprawia też krotność z modelu domenowego, sprzeczną ze słownikiem („Edycja posiada własną Radę").
- Zespół Projektowy — Dzień Prezentacji: `1..* — 0..1` (Zespół bez przypisanego Dnia — wątek „Zespół bez Dnia Prezentacji").
- Zespół Projektowy — Promotor: `0..* — 1` (Promotor bez opiekowanych Zespołów).
- Zespół Projektowy — Członek Zespołu: `0..1 — 3..5` (Członek jeszcze bez Zespołu, np. tuż po imporcie kont).
- Zespół Oceniający — Recenzent: `0..* — 2..*` (Recenzent poza Zespołem Oceniającym).
- Zespół Oceniający — Projekt: `0..1 — 1..*` (Projekt, któremu jeszcze nie przypisano Zespołu Oceniającego).

# **Prototyp interfejsu**

## 1. Punkt startu i mapa nawigacji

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

**Komunikaty z P6 (poza mapą):** P6 modeluje komunikaty jako akcje prezentacji, nie osobne ekrany, dlatego nie są stanami mapy. Są wyświetlane na bieżącym ekranie: `Harmonogram` (brak Zespołu / brak Dnia / spójność RB5, RB8), `Kryteria` (brak Rady Naukowej, brak Kryteriów do publikacji, potwierdzenie publikacji), `FormularzKryterium` (duplikat nazwy, waga poza 0–100, potwierdzenie zapisu), `MojeProjekty` (brak przydzielonych Projektów, brak uprawnień RB6, konflikt RB2, brak opublikowanych Kryteriów, blokada RB12), `KartaProjektu` (wartość poza skalą 0–5, potwierdzenie zapisu), `MojeOceny` (brak uprawnień Sponsor/Widz, informacja o niepełnym ocenieniu RB1). Wyjścia: `[OK]` / `[Wróć]` zgodnie z powrotami danego ekranu.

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

### 4.3 Wątek alternatywny — blokada po wyznaczeniu Oceny Finalnej

> 🗺 **Mapa:** `MojeProjekty` — wariant komunikatu RB12 przed wejściem do `KartaProjektu`; wyjście: `MojeProjekty` ([Wróć do listy]).

```plantuml
@startsalt
{+
  <b>Komunikat</b>
  --
  Ocena Finalna została wyznaczona (4.5).
  Edycja Ocen Cząstkowych jest zablokowana (RB12).
  --
  [Wróć do listy]
}
@endsalt
```

**Przykładowe dane:** `OcenaCząstkowa {wartość=4.5, komentarz, dataWystawienia=2026-06-01}`; `KryteriumOceniania` opublikowane. Spójne z US-6.6–6.9, RB4, RB7, RB12.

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

## 6. Reguły przewodnika stylu

> Prototyp podstawowy pomija typografię.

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