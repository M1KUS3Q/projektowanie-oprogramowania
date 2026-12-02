---
aliases:
  - "PO-etap2-usecase-diagram-transkrypcja"
  - "PO4.11-usecase-diagram transkrypcja"
  - "transkrypcja PO4.11-usecase-diagram"
  - "po diagram przypadkow uzycia"
  - "po use case transkrypcja"
  - "usecase diagram transkrypcja"
title: "Transkrypcja i Wytyczne: Etap II – Diagram Przypadków Użycia (Use Cases) & Mapowanie Historyjek (PO)"
date: 2026-11-04
course: Projektowanie Oprogramowania
recording_file: "PO4.11-usecase-diagram.m4a"
duration: "12:04"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, use-cases, diagram-przypadkow-uzycia, transkrypcja, etap2]
---

# Projektowanie Oprogramowania – Diagram Przypadków Użycia (Use Case Diagram) & Mapowanie Historyjek (Etap II)

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `PO4.11-usecase-diagram.m4a` (w `00-Attachments/`)
> - **Długość nagrania**: 12:04 (724 s)
> - **Prowadząca**: dr inż. Bogumiła Hnatkowska
> - **Uczestnicy**: Prowadząca oraz Studenci (konsultacje / laboratoria projektowe)
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Model**: `mlx-community/whisper-large-v3-mlx`
> - **Aktywność mowy (VAD)**: 597.9 s (82.5% całości w 216 segmentach)
> - **Metoda transkrypcji**: Audio preprocessing (FFmpeg `afftdn` + `dynaudnorm`), Silero VAD, Whisper Large-v3 (MLX)

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

### Szybka ściągawka (Quick Reference)

| Zagadnienie | Wskazówki, Reguły i Antywzorce (Prowadząca) |
| :--- | :--- |
| **Wymagania bieżącego etapu** | 1) **Diagram przypadków użycia (UML Use Case)**.<br>2) **Krótkie opisy streszczające** dla każdego przypadku (1–2 zdania wyjaśniające cel).<br>3) **Śladowanie (Traceability)** – jednoznaczne przypisanie historyjek użytkownika (US) do przypadków użycia. |
| **Ziarnistość (Granularity)** | Przypadki użycia mają **większe ziarno** niż pojedyncze User Stories. Zazwyczaj **2–3 historyjki wpadają w 1 przypadek użycia**. Relacja 1:1 występuje rzadko (tylko przy wyjątkowo dużych, złożonych historyjkach). |
| **Kompletność (Równoważność zbiorów)** | **Obustronne pokrycie**: Wszystkie historyjki z Etapu II muszą być pokryte przez przypadki użycia AND każdy przypadek na diagramie musi wynikać z wymagań/historyjek. Przy tworzeniu mapowania należy uzupełnić ewentualne brakujące historyjki. |
| **Strategia modelowania CRUD** | CRUD jest powtarzalny i różni się tylko encją. **Rekomendowane podejście zagregowane**: jeden use case typu *„Zarządzanie \<Encją\>”* (np. *Zarządzanie edycjami*), gdzie głównym celem jest zazwyczaj przeglądanie/odczyt (Read/List), a Create/Update/Delete stanowią scenariusze alternatywne. |
| **Obciążenie implementacyjne a CRUD** | Prowadząca uspokaja: zagregowanie CRUD w jednym use case **nie oznacza konieczności implementowania całości**. Na etapie analizy (za tydzień) zostanie indywidualnie uzgodniony realistyczny zakres implementacji na osobę (np. samo Create lub Read). |
| **Relacje `<<include>>` i `<<extend>>`** | **Kategoryczny zakaz modelowania przepływu sterowania (workflow / flow) i kolejności kroków** za pomocą `include`/`extend`! Diagram UC nie służy do opisywania algorytmów. |
| **Kolejność operacji (Pre-conditions)** | Zamiast łączyć przypadki relacjami include/extend (np. „najpierw zaloguj się, potem zrób X”), należy użyć **warunków wstępnych (Pre-conditions)** w opisie przypadku użycia (np. *Warunek wstępny: Użytkownik jest zalogowany*). |
| **Autentykacja i Logowanie** | Mimo że bezpieczeństwo to wymaganie niefunkcjonalne, w systemach interakcyjnych manifestuje się jako konkretna funkcja (okno logowania, testy błędnego hasła). **Zasada na zajęciach**: „Logowanie” / „Autentykacja” **ma pojawić się na diagramie jako jawny przypadek użycia**. |
| **Wielu aktorów do jednego Use Case'a** | **Krytyczny błąd semantyczny UML**: Podpięcie wielu aktorów (np. Student, Pracownik, Sponsor) do jednego przypadku (np. *Logowanie*) oznacza w UML, że **wszyscy ci aktorzy muszą brać udział w operacji fizycznie i jednocześnie**! |
| **Rozwiązanie problemu aktorów** | Zdefiniować **aktora uogólnionego / rolę bazową** (np. *Użytkownik* lub *Niezautentykowany użytkownik*) i zastosować relację generalizacji (dziedziczenia) ról lub podpiąć przypadek wyłącznie do roli bazowej. |
| **Aktorzy zewnętrzni / systemowi** | Aktorami mogą być inne systemy i zewnętrzne bazy danych (np. USOS do importu danych, uczelniane SSO/OAuth, zewnętrzna baza pracowników). Oznaczać ich odpowiednią rolą/stereotypem `<<system>>`. |

---

### Kluczowe Zasady i Wytyczne z Konsultacji

#### 1. Zakres zadania i format oddania
- **Cel zadania**: Przygotowanie kompletnego diagramu przypadków użycia dla systemu oraz powiązanie go ze specyfikacją wymagań wypracowaną w Etapie II.
- **Wymagane elementy**:
  1. **Diagram Use Case**: Przejrzysty model w notacji UML.
  2. **Opisy streszczające**: Każdy przypadek użycia musi posiadać 1–2 zdania precyzujące, co dana funkcjonalność oznacza w kontekście systemu.
  3. **Śladowanie (Traceability)**: Odnośniki do identyfikatorów User Stories (np. `US-1.1`, `US-1.2`) wklejone do opisów streszczających lub w formie tabeli mapowania.
- **Weryfikacja kompletności**: Mapowanie pozwala zweryfikować, czy żadne wymaganie nie zostało pominięte. Jeśli na etapie budowy diagramu pojawi się funkcjonalność, której brakowało w Etapie II – należy dopisać odpowiednią historyjkę.

#### 2. Modelowanie operacji CRUD – Rekomendowane strategie
W historyjkach użytkownika każda operacja CRUD (Create, Read, Update, Delete) stanowi zwykle odrębny element atomowy. W diagramie przypadków użycia stosuje się większe ziarno. Dopuszczalne strategie:
- **Strategia 1 (Zalecana – Podejście zagregowane)**:
  - Tworzymy jeden przypadek użycia: *„Zarządzanie \<Encją\>”* (np. *Zarządzanie kontami użytkowników*, *Zarządzanie zespołami*).
  - Jako scenariusz główny przyjmuje się zazwyczaj przeglądanie / listę / odczyt (Read/Grid), a operacje Create, Update, Delete traktowane są jako scenariusze alternatywne.
- **Strategia 2 (Podzbiór dopuszczalnych operacji)**:
  - Gdy encja nie wspiera pełnego CRUD (np. brak usuwania), stosujemy nazwę odzwierciedlającą dozwolony zakres (np. *„Przeglądanie i edycja \<Encji\>”* lub konwencję typu *CRU*).
- **Strategia 3 (Zorientowana na punkt wejścia)**:
  - Oparcie use case'a o najczęstszy punkt startowy użytkownika (np. *„Wyszukiwanie projektów”*).
- **Ważne**: Wybraną strategię należy stosować jednolicie i konsekwentnie w całym dokumencie.

#### 3. Czego unikać (Antywzorce w Use Case Diagram)
- ❌ **Antywzorzec 1: „Pajęczyna” z `<<include>>` i `<<extend>>`**:
  - Studenci często próbują odwzorować kolejność procesów (przepływ sterowania / workflow / algorytm) za pomocą relacji include i extend, np. łącząc logowanie z każdą kolejną czynnością.
  - **Zasada**: Diagram przypadków użycia **nie modeluje przepływu w czasie**!
  - **Prawidłowe rozwiązanie**: Do określenia kolejności służą **warunki wstępne (Pre-conditions)** w specyfikacji tekstowej przypadku użycia (np. *Pre-condition: Użytkownik jest zalogowany*).
- ❌ **Antywzorzec 2: Wielu aktorów podpiętych do jednego przypadku**:
  - Przypadek logowania lub wspólnej operacji połączony osobnymi asocjacjami do 4 różnych ról.
  - W semantyce UML oznacza to konieczność synchronicznego udziału wszystkich podpiętych aktorów.
  - **Prawidłowe rozwiązanie**: Wprowadzenie aktora nadrzędnego (np. *Użytkownik*) i relacji generalizacji (`──▷`), ewentualnie podpięcie wyłącznie roli wspólnej. Wielu aktorów dopuszcza się wyłącznie przy rzeczywistych procesach wielostronnych (np. narada komisji).

#### 4. Dalsze kroki i harmonogram
- **Na bieżących zajęciach**: Przygotowanie diagramu, opisów streszczających oraz mapowania z historyjkami z Etapu II.
- **Na kolejnych zajęciach (za tydzień)**: Konsultacja i formalne uzgodnienie zakresu szczegółowej analizy implementacyjnej na poszczególnych członków zespołu.

---

## 🎧 Zapis rozmowy

### `[00:00 – 05:00]`

- **Prowadzący / Prowadząca** (`00:00`): Na naszym historiowaniu jest takie, że jest to relatywnie krótkie zadanie,
- **Prowadzący / Prowadząca** (`00:05`): chociaż chciałabym zwrócić Waszą uwagę, że żeby zadanie uznać za zakończone,
- **Prowadzący / Prowadząca** (`00:11`): to te przypadki powinny mieć krótkie opisy streszczające, czyli co otrzymamy na myśli.
- **Prowadzący / Prowadząca** (`00:16`): Możecie też zrobić śladowanie w przypadku, które historyjki,
- **Prowadzący / Prowadząca** (`00:19`): żeby wiedziały, które historyjki będą w ramach takiego przypadku rejestrowane.
- **Prowadzący / Prowadząca** (`00:23`): Przypadki u dzieciaków bez definicji mają pewne większe ziarno niż jakieś historyjki
- **Prowadzący / Prowadząca** (`00:28`): i często się zdarza, że dwie czy trzy historyki wpadają w jeden przypadek.
- **Prowadzący / Prowadząca** (`00:31`): Jeżeli historyka jest duża, no to jedna taka, ale to jest raczej wyjątkowa zasada.
- **Prowadzący / Prowadząca** (`00:38`): Czyli chciałbym, żebyście dzisiaj w ramach tych zajęć najlepszych
- **Prowadzący / Prowadząca** (`00:42`): wypracowali nad tymi przypadkami. Jeżeli na to pytanie od poprzedniego etapu
- **Prowadzący / Prowadząca** (`00:46`): te tekturze przejdę i jeszcze spróbuję odpowiedzieć.
- **Prowadzący / Prowadząca** (`00:49`): Jednocześnie śladując, tak, te przypadki, w ten sposób sprawdzicie,
- **Prowadzący / Prowadząca** (`00:56`): czy mszydł jest w glicie i czy to mapowanie jest kompletne.
- **Prowadzący / Prowadząca** (`00:59`): Światując Wasze historyki do tych przypadków, na zasadzie kopiowanie dinast do opisów podeszczających
- **Prowadzący / Prowadząca** (`01:05`): i jeżeli uznacie, że coś jeszcze warto tam dodać, jeszcze podpis jedno, dwa zdania,
- **Prowadzący / Prowadząca** (`01:10`): to trzeba w tym przypadku też służę komatopisom zrobić. Tak rozumiemy?
- **Prowadzący / Prowadząca** (`01:14`): Teraz zresztą, żeby się podnieść, aktorami naszej aplikacji mogą być nie tylko ludzie, ale także inne systemy.
- **Prowadzący / Prowadząca** (`01:23`): Nie wiem czy tak, którzy przeżywali pewien import jak i tak z USOS-a, albo jakieś loggowanie on Skype uczelnianym.
- **Prowadzący / Prowadząca** (`01:31`): Jeżeli tego typu funkcjonalności planujecie, to wtedy wśród aktorów naszej aplikacji będą również inne systemy.
- **Prowadzący / Prowadząca** (`01:42`): Jeżeli nie, to należy właśnie pod okresy, bo one będą tylko wyświetlone.
- **Prowadzący / Prowadząca** (`01:46`): W szczególności tym zewnętrznym aktorem może być zewnętrzna baza danych, jeżeli chcielibyśmy pokonać danego pracownika zewnętrznego źródła.
- **Prowadzący / Prowadząca** (`01:56`): I jeszcze taka uwaga, czego unikać, jakieś takie sugestie, jak takie rzeczy można modelować.
- **Prowadzący / Prowadząca** (`02:08`): W wielu systemach, w tym pewnie i dwaj, duża część ulicy narodzi się w postaci jednoduchości fundowej,
- **Prowadzący / Prowadząca** (`02:15`): gdzie coś musimy zapisać, odczytać, zmodyfikować, skasować.
- **Prowadzący / Prowadząca** (`02:20`): No i teraz jak do tych kródów podchodzić, bo jeszcze nie mówię, że historyjki,
- **Prowadzący / Prowadząca** (`02:24`): bo historyjki z definicją każdego elementu C praktycznie biorą osobę,
- **Prowadzący / Prowadząca** (`02:28`): tego króda biorą osobę. Natomiast jeżeli chodzi o East Facing,
- **Prowadzący / Prowadząca** (`02:32`): no to mamy większy ziarno i teraz co możemy z takim kródem zrobić?
- **Prowadzący / Prowadząca** (`02:37`): Powiem Wam, że one są bardzo przewidywalne i bardzo powtarzamy w zasadzie,
- **Prowadzący / Prowadząca** (`02:41`): wydarza mi w zasadzie jedyne czym się różnią to ten wytwór zarządzany.
- **Prowadzący / Prowadząca** (`02:45`): Zamiast studenta, pracownika, zespołu, cokolwiek,
- **Prowadzący / Prowadząca** (`02:49`): to w zasadzie różną się tylko enceom to możecie zrezygnować, motoryzować,
- **Prowadzący / Prowadząca** (`02:54`): czy tam oszukiwać. I więcej tam nie ma, nie ma możliwości.
- **Prowadzący / Prowadząca** (`02:56`): W związku z tym, jeżeli chodzi o te trudowe new spaces,
- **Prowadzący / Prowadząca** (`03:01`): to można przyjąć następujące strategie.
- **Prowadzący / Prowadząca** (`03:03`): Decyzy zostawiam Wam, natomiast chciałabym, żeby ta strategia
- **Prowadzący / Prowadząca** (`03:07`): była spójna do tego, co od razu rozwiązamy.
- **Prowadzący / Prowadząca** (`03:10`): Jedno podejście to jest zarządzanie czymś i cały trud jest w jednym bólu.
- **Prowadzący / Prowadząca** (`03:21`): Jest to trochę, może niesprzeczne, ale wymaga pewnej takiej pielęgnacji na poziomie analizy,
- **Prowadzący / Prowadząca** (`03:30`): dlatego że jak zapytamy się jaki jest błąd, ból w takim przypadku, to musimy wybrać z tego
- **Prowadzący / Prowadząca** (`03:35`): czy to będzie REIT, czy to będzie CE, najczęściej, które istnieje,
- **Prowadzący / Prowadząca** (`03:40`): a potraktować te pozytywne komórki alternatywne.
- **Prowadzący / Prowadząca** (`03:44`): Problem, który tutaj ewentualnie widzę, to to, że te komórki alternatywne służą innym celom.
- **Prowadzący / Prowadząca** (`03:49`): Ale ponieważ jest to tak powtarzalny use case,
- **Prowadzący / Prowadząca** (`03:52`): w zasadzie, i tak jak jest u zróżnikownika wystarczyłby do zróżnienia scenariusza,
- **Prowadzący / Prowadząca** (`03:58`): no to jest to sens, który jest akceptowalny.
- **Prowadzący / Prowadząca** (`04:01`): Czasami jest tak, że z tego całego CEUD,
- **Prowadzący / Prowadząca** (`04:07`): jakaś pod część rzeczna występuje.
- **Prowadzący / Prowadząca** (`04:09`): Tak na pewno nie można nazwać, jakiś powodów,
- **Prowadzący / Prowadząca** (`04:11`): albo nie można aktualizować.
- **Prowadzący / Prowadząca** (`04:14`): Wtedy możecie,
- **Prowadzący / Prowadząca** (`04:16`): możecie musieć mieć sobie taką konwencję tutaj lokalnie,
- **Prowadzący / Prowadząca** (`04:19`): że wstawicie tylko te literki, które są dopuszczalne,
- **Prowadzący / Prowadząca** (`04:22`): na przykład Rubik's.
- **Prowadzący / Prowadząca** (`04:24`): Wtedy wiemy już na pewno, że nie ma tam pasowania
- **Prowadzący / Prowadząca** (`04:28`): i od razu mam skutek, że w środę widzę zakres.
- **Prowadzący / Prowadząca** (`04:30`): Niektórzy też chcąc mieć mniejszy światło w przypadku pożycia, wybierają ten, który jest tutaj najczęściej wykorzystywany, a najczęściej wykorzystywany, bo punktem startu najczęściej jest grid,
- **Prowadzący / Prowadząca** (`04:48`): Jak ktoś list odczytuje, więc zaczynają od tego era, a te inne są w bioroku, jako względy do tego era.
- **Prowadzący / Prowadząca** (`04:57`): Oczywiście mogą się rewizyjnie nazywać, więc utwórz studenta, natomiast to jest sama istota, czyli tutaj jest list.

### `[05:00 – 10:00]`

- **Prowadzący / Prowadząca** (`05:05`): To jest o tyle dobre rozwiązanie, że każdy ludzki jest ma swój własny cel, a widzę też, że w ramach tej operacji, mogę ją wzbogacić.
- **Prowadzący / Prowadząca** (`05:19`): Jeżeli chodzi o próby, to też zostawię Wam. Nie bądźcie żałobni, niektórzy się obawiają, że podejścia takiego zagregowanego,
- **Prowadzący / Prowadząca** (`05:31`): bądźcie żałobni, żeby to było ucięte na to. Żeby ten zakres implementacji realistyczny był dokonywalny między osobami,
- **Prowadzący / Prowadząca** (`05:39`): to jeżeli takie podejścia stosujecie i będziemy uzgadniać co z niego będzie robione, to podejdę i uzgodnimy,
- **Prowadzący / Prowadząca** (`05:46`): Czy to będzie raczej C lub CREATE albo READ, natomiast zawiedźmy sobie ten zakres,
- **Prowadzący / Prowadząca** (`05:55`): nie powinniście się obawiać, że taką strategię przyjmiecie, że będziecie mieli więcej do roboty.
- **Prowadzący / Prowadząca** (`06:02`): I kolejna rzecz to starajcie się nie nadużywać opcji INCRUDE i EXTERN między USPACE'ami,
- **Prowadzący / Prowadząca** (`06:13`): jeżeli to nie jest rzeczywiście poprzednie.
- **Prowadzący / Prowadząca** (`06:17`): Bardzo często jest tak, że ja widzę diagram, w którym wszystko ze wszystkim jest poplątane.
- **Prowadzący / Prowadząca** (`06:22`): Jeżeli, bo na przykład, nie wiem, chcecie powiedzieć, że najpierw użytkownik się musi załatwiać,
- **Prowadzący / Prowadząca** (`06:26`): żeby mógł na przykład nieprzyjańskiego próba.
- **Prowadzący / Prowadząca** (`06:29`): O tym, o którym jeszcze powiem, tak, ale no.
- **Prowadzący / Prowadząca** (`06:32`): Więc w razie tych zmian tutaj mam robój jako use case,
- **Prowadzący / Prowadząca** (`06:36`): tak, a tutaj jakieś zaczynają się klątaniny, że tak, nie wiem,
- **Prowadzący / Prowadząca** (`06:40`): albo eksterny, albo ich kluby, bo chcecie wyrazić za pomocą diagramu w przypadku złożycia flow, organizacji, czyli przepływ operacji i powiedzieć, że ta musi być pierwsza, ta musi być druga, ta musi być trzecia.
- **Prowadzący / Prowadząca** (`06:54`): Więc jak nam to będzie służyć? I jeżeli są jakieś warunki wstępne do wykonania jednego i stwierdzasz, że jakiś inny musi być skończony,
- **Prowadzący / Prowadząca** (`07:04`): to nie róbcie tego ekstremalnie czy innymi rzeczami, tylko tutaj sobie przypniemy notatkę albo opisie tego przypadku użycia zaznaczycieli bardzo najwstępnie.
- **Prowadzący / Prowadząca** (`07:13`): Jest pre-conditioned i opcja dostępna tylko dla zadecydowanych użytkowników.
- **Prowadzący / Prowadząca** (`07:20`): I ten był albo tekst, który z powodzeniem wykonali lub nikt. Wtedy nie mamy tej siatki powiązanej.
- **Prowadzący / Prowadząca** (`07:25`): Czyli nie używamy inkludów i ekstremów, żeby opisać przepływ zdarzeń w systemie.
- **Prowadzący / Prowadząca** (`07:32`): I jeszcze, to bardzo dołożę.
- **Prowadzący / Prowadząca** (`07:39`): Autentykacja i autoryzacja użytkowników to są typowe wymagania nie funkcjonalne.
- **Prowadzący / Prowadząca** (`07:43`): Natomiast są one realizowane jako funkcje.
- **Prowadzący / Prowadząca** (`07:47`): Tak, no bo żeby najczęściej, tak zwane, jeżeli mamy rokowanie oparte nie o jakiś, nie wiem,
- **Prowadzący / Prowadząca** (`07:53`): że ja przychodzę i się samo dzieje, ja nic nie muszę, nie wiem, odczytuję, nie wiem,
- **Prowadzący / Prowadząca** (`07:58`): że ja nie wiem, chodzę, tutaj jest kamera, czytałam moją biometrię, rozpoznałam jej, niech puściła.
- **Prowadzący / Prowadząca** (`08:03`): No to ja nic nie muszę robić i z mojej perspektywy to nie jest funkcja.
- **Prowadzący / Prowadząca** (`08:07`): Ale w takich typowych aplikacjach pojawia się okno logowania, gdzie ja muszę podać logi w nasło i coś trzeba zaimplementować.
- **Prowadzący / Prowadząca** (`08:13`): I to jest taki przykład wywagań funkcjonalnych, które się manifestują jako funkcje i teraz są dwie szkoły.
- **Prowadzący / Prowadząca** (`08:19`): Jedni mówią, żeby tego tutaj na diagramie nie pokazywać, a drudzy, żeby pokazywać.
- **Prowadzący / Prowadząca** (`08:23`): Ponieważ przyjmijmy tutaj następującą konwencję, że jeżeli to jest coś, co szkodnik widzi i musi z tym manipulować, to będziemy to unaucznić, czyli to będzie prezentowane u tego szkoda.
- **Prowadzący / Prowadząca** (`08:36`): Możemy to normalnie testować, mamy zgodki mózg alternatywy, na coś.
- **Prowadzący / Prowadząca** (`08:42`): Całe zachowanie tak jak to była koniec.
- **Prowadzący / Prowadząca** (`08:45`): Aczkolwiek były całe szkoły, które i tak samo przyjęto, że jak tam jest ogół to i źle, koniec.
- **Prowadzący / Prowadząca** (`08:50`): Przyjmijmy, że to jest dobrze i jest to normalnie cień do zaimplementowania.
- **Prowadzący / Prowadząca** (`08:54`): Osobną rzeczą jest to, czy dostaniecie to do implementacji, ale przyjmijmy, że to w ogóle nie.
- **Prowadzący / Prowadząca** (`08:59`): modelu wielu. I jeszcze jedna rzecz. Bardzo często popełniamy błąd, jeżeli chodzi o wygadzania
- **Prowadzący / Prowadząca** (`09:06`): przypadków pożycia, że do jednego przypadku dopinacie wielu aktorów.
- **Prowadzący / Prowadząca** (`09:19`): Na przykład po słynnym rogu chcecie powiedzieć, że wszyscy się muszą zalotować,
- **Prowadzący / Prowadząca** (`09:24`): W związku z tym wszyscy są tutaj wyjęci.
- **Prowadzący / Prowadząca** (`09:26`): A jaka jest interpretacja takiego diagramu?
- **Prowadzący / Prowadząca** (`09:30`): Że potrzeba każdego z nich, żeby się zalogować.
- **Prowadzący / Prowadząca** (`09:34`): Tak naprawdę oni wszyscy muszą fizycznie być, żeby się zalogować.
- **Prowadzący / Prowadząca** (`09:38`): I teraz dlaczego, jak należy rozumieć, jak naprawdę oznacza to,
- **Prowadzący / Prowadząca** (`09:44`): że wszyscy ci ludzie spółdzielą pewną rolę,
- **Prowadzący / Prowadząca** (`09:50`): która jest reprezentowana przez jedno coś na diagramie, na przykład niezautentykowany użytkownik.
- **Prowadzący / Prowadząca** (`09:56`): Ok, więc tak jest OSH, czyli dwóch ad po'ów, czy trzech do jednego use case'a jest opuszczalne,

### `[10:00 – 12:04]`

- **Prowadzący / Prowadząca** (`10:03`): ale tylko w sytuacji, kiedy rzeczywiście oni w ramach tego use case'a pełnią różne funkcje, różne rolę.
- **Prowadzący / Prowadząca** (`10:09`): Tak na przykład, nie wiem, mamy taki use case długotrwający, gdzie jeden występuje,
- **Prowadzący / Prowadząca** (`10:14`): występuje Europa II z Azjatem, to wszystko chcemy mieć w ramach jednego z case'a.
- **Prowadzący / Prowadząca** (`10:18`): Tak jest skomplikowany przepis.
- **Prowadzący / Prowadząca** (`10:20`): Ok.
- **Prowadzący / Prowadząca** (`10:22`): Tyle jeżeli chodzi o moje uwagi.
- **Prowadzący / Prowadząca** (`10:24`): Trzymajcie do tej części jakieś pytania.
- **Prowadzący / Prowadząca** (`10:26`): Czyli w ramach tych zajęć robimy diagram i specyfikację?
- **Prowadzący / Prowadząca** (`10:30`): Tylko diagram i śladowanie do tych historyjek, jeżeli je zrobicie,
- **Prowadzący / Prowadząca** (`10:34`): czyli sobie kopiujcie historieki, żeby sprawdzić, czy nie zgubiliście niczego.
- **Prowadzący / Prowadząca** (`10:38`): Na tym etapie też możecie wykryć, czy zgubiliście jakieś historyki,
- **Prowadzący / Prowadząca** (`10:41`): bo właśnie wam zapachnie tej mapy, a na szczęście jeszcze nic nie oddajecie, więc możecie wrzucić, poprawić.
- **Prowadzący / Prowadząca** (`10:47`): I wtedy jeszcze przed analizą, o tej analizie dokonujemy za tydzień, uzgodnimy, czego ta analiza będzie dotyczyć.
- **Prowadzący / Prowadząca** (`10:56`): I albo jesteśmy w stanie zrobić dzisiaj na zajęciach, jeżeli będziecie gotowi, a jak nie, to na początku kolejnych. Tak? Okej.
- **Prowadzący / Prowadząca** (`11:04`): No i teraz ja może przejdę, pójdę od takiej strony.
- **Prowadzący / Prowadząca** (`11:08`): Ja jeszcze mogę jedno pytanie, bo może to resztę też interesować.
- **Prowadzący / Prowadząca** (`11:11`): Ten diagram przypadku użycia ma być również w pełni 1 do 1 z historyjkami?
- **Prowadzący / Prowadząca** (`11:17`): Wszystkie mają być pokryte. Nie jeden, znaczy jeden use case.
- **Prowadzący / Prowadząca** (`11:21`): Tak, tak, tak. Będzie sprawdzana kompletnie.
- **Prowadzący / Prowadząca** (`11:25`): Natomiast jak macie use case 30, to może Wam wyjść na te 10 use case.
- **Prowadzący / Prowadząca** (`11:30`): To są 3 use case i idą na jedną historyjkę, ale to wszystkie dalej są uwzględnione.
- **Prowadzący / Prowadząca** (`11:35`): Dobra. I wszystko co jest na diagramie też musi być jako historyka?
- **Prowadzący / Prowadząca** (`11:42`): No dokładnie to obie strony.
- **Prowadzący / Prowadząca** (`11:44`): Dobrze, dobrze. Tylko się o to upewniam.
- **Prowadzący / Prowadząca** (`11:47`): Zbiory są równoważne w sensie, że każde wymaganie z historyki musi gdzieś trafić.
- **Student** (`11:53`): Jasne, dziękuję bardzo.
- **Student** (`11:54`): A już pięć nie mogą być w postępie przemyślane.
- **Student** (`11:58`): Tyle, jeżeli chodzi o mnie.
- **Prowadzący / Prowadząca** (`11:59`): Jeżeli mam teraz, jestem w stanie odpowiedzieć na pytania poprzedniego etapu.
