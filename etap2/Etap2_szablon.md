# **Wyniki etapu II: Specyfikacja i analiza wymagań na oprogramowanie**

# **ZPI-Hub**

# **Projektowanie oprogramowania**

Skład zespołu: Mikołaj Popik, Oliwia Guzik				Prowadzący: dr inż. Bogumiła Hnatkowska

# **Specyfikacja wymagań**

## Przyjęte podejście i strategia grupowania

Wymagania przedstawiono w postaci **historyjek użytkownika (user stories)** pogrupowanych w **epiki**. Zgodnie z wytycznymi z zajęć zastosowano jedną, spójną strategię grupowania — **według domen biznesowych (encji)**. Nie mieszano kryteriów ról, encji i procesów: każdy epik obejmuje wymagania dotyczące jednej wyodrębnionej domeny systemu, a role występują wyłącznie w treści historyjek.

Każda historyjka ma postać:

> **Jako** \<rola\>, **chcę** \<akcja/funkcjonalność\>, **aby** \<wartość biznesowa\>.

Historyjki są na tyle drobne, aby mogły zostać zrealizowane w ramach jednej iteracji (1–2 tygodnie). Przy identyfikatorze każdej historyjki podano w nawiasie odwołanie do cechy z Etapu I (`Cx.y`) oraz — tam gdzie ma to zastosowanie — reguły biznesowej (`RBx`). Zapewnia to śledzenie wymagań (*traceability*) od problemów i potrzeb z Etapu I aż do pojedynczych historyjek.

### Epiki

| ID | Epik | Główna domena | Cechy z Etapu I |
| :--- | :--- | :--- | :--- |
| **E1** | Konta, role i dostęp do systemu | konto, rola, uprawnienia | C0.1, C0.2, C0.6, W1 |
| **E2** | Wydarzenie, Edycje i Dni Prezentacji | wydarzenie, edycja, harmonogram | C0.3, C0.5, C5.4, C5.5 |
| **E3** | Zespoły Projektowe i Projekty | zespół, projekt, skład, opieka | C0.4, C2.1 |
| **E4** | Prace i Materiały Pomocnicze | pliki projektu | C1.1, C2.1, C2.3, C3.1, C5.1 |
| **E5** | Zgody i publiczne udostępnianie | zgoda, publikacja, archiwum publiczne | C1.2, C7.1, RB9 |
| **E6** | Ocena Projektów | kryteria, zespoły oceniające, oceny | C1.3, C2.2, C3.1–C3.3, C4.1–C4.4, RB1, RB2, RB4, RB7, RB10 |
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
- **US-4.9** — Jako Sponsor chcę móc usuwać Prace i Materiały Pomocnicze, aby kontrolować przestrzeganie obowiązujących regulaminów i praw.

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
- **US-6.8** — Jako Recenzent chcę wystawić Ocenę Cząstkową dla Projektu w ramach każdego Kryterium Oceniania, aby wyrazić swoją ocenę merytoryczną. *(C3.3, RB4)*
- **US-6.9** — Jako Recenzent chcę edytować wystawioną Ocenę Cząstkową do momentu wyznaczenia Oceny Finalnej, aby poprawić ocenę po namyśle. *(C3.3)*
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
