---
aliases:
  - "po etap 2 scenariusze model i prototypy"
  - "po model informacyjny"
  - "po prototypy interfejsu"
  - "po scenariusze i prototypy"
  - "transkrypcja po scenariusze"
  - "po etap2 wytyczne prototypy"
title: "Transkrypcja i Wytyczne: Etap II – Scenariusze Użycia, Model Informacyjny i Prototypy Interfejsu (PO)"
date: 2026-11-24
course: Projektowanie Oprogramowania
recording_file: "po.aac / po.ogg"
duration: "15:01 (aac) / 14:43 (ogg)"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, przypadki-uzycia, scenariusze, model-informacyjny, prototypy, transkrypcja, etap2]
---

# Projektowanie Oprogramowania – Etap II: Scenariusze Użycia, Model Informacyjny i Prototypy Interfejsu

> [!INFO] Metadane nagrania
> - **Pliki źródłowe**: `po.aac` (15:01, 901 s) + `po.ogg` (14:43, 883 s) — dwa nagrania tej samej sesji
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Studenci
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Model**: `mlx-community/whisper-large-v3-mlx` (język `pl`)
> - **Segmenty / słowa**: 165 / 1962 (aac) · 195 / 1947 (ogg)
> - **Aktywność mowy (VAD)**: 769.3 s (86.2% w 212 segmentach) · 633.4 s (71.7% w 270 segmentach)
> - **Czas transkrypcji**: 62.9 s (14.3× realtime) · 64.3 s (13.7× realtime)
> - **Metoda**: FFmpeg denoise (`afftdn` + `dynaudnorm`) + Silero VAD + Whisper MLX
> - **Uwaga**: transkrypcja scalona z dwóch plików; przekłamania Whisper uzupełniono i poprawiono na podstawie kontekstu obu nagrań.

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

> [!NOTE] Kontekst
> Nagranie dotyczy **etapu 2** projektu: scenariuszy użycia, **modelu informacyjnego (diagramu klas)** jako uściślenia modelu domenowego oraz **prototypów interfejsu**. To kontynuacja wcześniejszych zajęć o formach specyfikacji przypadków użycia.

### 1. Punkt wyjścia — scenariusze użycia

- Dla każdego przypadku użycia opisujemy **pełne wejście i wyjście procesu**.
- Dozwolone są **dwie formy zapisu**:
  - **tekstowa** — za pomocą **pakietów danych** (zbiory rekordów),
  - **przez powiązanie z modelem informacyjnym** — czyli z **diagramem klas**.
- Niezależnie od formy, w scenariuszu zawsze występuje **jakiś model danych**.

### 2. Model informacyjny = uściślony model domenowy

- To **nie jest zupełnie nowy diagram** — kopiujemy model domenowy z poprzedniego etapu i go modyfikujemy.
- Uściślenie polega na:
  - **dodaniu atrybutów** wynikających ze scenariuszy (których wcześniej brakowało),
  - **usunięciu klas / atrybutów zbędnych** (poza zakresem zainteresowania),
  - **dodaniu lub modyfikacji asocjacji** — by szybciej nawigować i odczytywać zapytania,
  - **czyszczeniu modelu** pod planowany sposób komunikacji z oprogramowaniem.
- **Zakres**: ograniczamy atrybuty do **własnych przypadków użycia**. Klasy mogą pozostać, ale **niewypełnione treścią**, jeśli jeszcze ich nie rozważaliśmy.

### 3. Spójność wewnętrzna — główne kryterium oceny

- **Wejście/wyjście ze scenariusza musi być w pełni mapowalne** na model informacyjny.
- Każdy **atrybut**, na który powołuje się opis, musi **istnieć w modelu**; każda **wartość** (np. średnia ocen) musi **dać się z modelu wyliczyć**.
- Sprawdzana jest spójność: **widok ↔ model danych ↔ scenariusz**.
- Przy **diagramie aktywności** piny są doczepiane do **typów** z diagramu; wskazany **korzeń grafu** (punkt startu nawigacji) wystarcza do identyfikacji kontekstu.

### 4. Prototypy interfejsu

- Można użyć **dowolnego narzędzia** (Visual Paradigm, Figma, cokolwiek).
- **Nie oceniamy typografii, kolorów, czcionek** — liczy się **layout i znaczenie elementów** (co jest zdjęciem, imieniem, nazwiskiem itd.).
- **Zasada 1 — punkt startu**: prototyp startuje z **miejsca/okna, w którym użytkownik wyraża intencję** uruchomienia przypadku — pokaż, **jak go uruchomić**.
- **Zasada 2 — mapa nawigacji**: jeśli przebieg obejmuje **wiele okien**, pokaż **mapę nawigacji między oknami** (np. notacja maszyny stanu). Przy **jednym oknie** mapa jest zbędna.
- **Zasada 3 — pomiń szczegóły typograficzne** (kolory, czcionki, paleta).
- **Zasada 4 — przykładowe dane**: formularze wypełnij **realistycznymi danymi** (nie „lorem ipsum”), by z kontekstu było widać, **gdzie dane trafiają do modelu**.
- **Zasada 5 — zakres punktowany**: można pokryć **tylko wątki główne** albo **także alternatywne**; objęcie wątków alternatywnych prototypami **zwiększa punktację** (sterowanie zakresem = sterowanie punktami).

### 5. Organizacja i ocena

- **Za tydzień konsultacje**; ostateczny **deadline wyznaczony na weekend**.
- **Model informacyjny jest wspólny** dla zespołu — trzeba złożyć materiały **w jeden dokument / zestaw**.
- Sprawdzić, czy **wszystkie historie** z epików **zostały pokryte**.
- **Słownik pojęć**: używać terminów ze słownika, **nie wprowadzać synonimów**; nie trzeba ich specjalnie wyróżniać typograficznie.

---

## 🎧 Zapis rozmowy

### `[00:00 – 05:00]`

- **Prowadząca** (`00:00`): Ostatni punkt wyjścia — naszym punktem wyjścia są przypadki użycia. W przypadku użycia powinniście w dowolny sposób opisać **scenariusze**; macie trzy możliwości.
- **Prowadząca** (`00:09`): Mamy informacje o scenariuszach i ustaliliśmy się, że te scenariusze będą opisywały nam **pełne wejście i wyjście procesu** — albo w sposób **tekstowy, za pomocą pakietów danych**, albo **poprzez dołączenie do modelu informacyjnego**, który jest w diagramie klas.
- **Prowadząca** (`00:27`): Ja o tym wtedy nie mówiłam, ale niezależnie od tego, w naszym scenariuszu jest **jakiś model danych**.
- **Prowadząca** (`00:44`): Ten model danych to jest **diagram klas**, który jest **uściśloną wersją** tego, co było robione w poprzednim etapie. Dlaczego uściśloną?
- **Prowadząca** (`00:54`): Po pierwsze, **dokłada nam atrybuty**, których brakowało, a które wynikają z wejścia ze scenariuszy. Po drugie, możecie stwierdzić, że **pewne klasy są nam niepotrzebne**, bo są poza zakresem naszego zainteresowania, a inne są potrzebne.
- **Prowadząca** (`01:08`): Na przykład na modelu domenowym mieliśmy w ogóle klasę **konta**, a tu już jej nie potrzebujemy, bo nie kopiujemy i nie potrzebujemy.
- **Prowadząca** (`01:14`): Możecie też zdecydować się na **wprowadzenie pewnych asocjacji**, których nie było w modelu domenowym, żeby szybciej sobie nawigować i szybciej odczytywać pewne zapytania.
- **Prowadząca** (`01:25`): Czyli to nie jest tak, że ten model to jest zupełnie nowy diagram — nie. Raczej sugerowałam, żebyście sobie **skopiowali poprzedni i go zmieniali**.
- **Prowadząca** (`01:34`): Ta zmiana to jest **dodanie atrybutów wynikających ze scenariuszy**, **modyfikacja niektórych asocjacji**, **usunięcie zbędnych asocjacji**. Takie **czyszczenie modelu**, które wynika już z planowanego sposobu komunikacji z oprogramowaniem.
- **Prowadząca** (`01:49`): I teraz, jak mamy te scenariusze, to jakie tutaj są **kryteria**, które będą przeze mnie sprawdzane, jeżeli chodzi o **spójność wewnętrzną**?
- **Prowadząca** (`01:58`): Ustaliliśmy sobie, że tutaj **opisujemy wejście-wyjście**. I to wejście-wyjście **musi być w pełni mapowane** na ten diagram klas.
- **Prowadząca** (`02:06`): Tak po prostu będę sprawdzać, czy w tych opisach, które definiujecie, **atrybuty**, do których chcecie się odwołać, **w tym modelu są**, albo czy **wartości**, które wpisujecie, **da się z tego modelu wyliczyć**.
- **Prowadząca** (`02:19`): Bo czasami to jest tak, że liczymy **średnią ocen** czy coś jeszcze i tylko wyświetlamy — ale tutaj muszę wiedzieć, że mam dane, żeby to wyliczyć.
- **Prowadząca** (`02:26`): Jeżeli ktoś robi **diagram aktywności**, to jego **piny są doczepiane do typów** z tego diagramu. Więc jak wskazuje mi taki **korzeń grafu**, po którym będzie ta osoba nawigować, to jest dla mnie wystarczające, żeby wiedzieć, z którym diagramem mam do czynienia.
- **Prowadząca** (`02:45`): No i te listy, które tutaj mają **wpisy tekstowe** — będziecie do nich budować **prototypy interfejsu**.
- **Prowadząca** (`02:54`): Te prototypy interfejsu mogą być zrobione w **dowolnym narzędziu prototypowania**, w szczególności możecie użyć tego **Visual Paradigma** albo dowolnego innego narzędzia, jak **Figma** — czyli czego chcecie.
- **Prowadząca** (`03:11`): Visual Paradigm jest wystarczający, dlatego że ma wszystko — macie wszystko w jednym modelu. Ale nie ma w nim takiego [wbudowanego] prototypowania.
- **Prowadząca** (`03:17`): Teraz **nie zwracajcie uwagi na elementy typograficzne**, czyli kolory i takie rzeczy. Raczej na **layout** i na [rozmieszczenie].
- **Prowadząca** (`03:25`): Czyli może to być taki prototyp, który **udaje, że jest rysowany ręcznie**. Bardziej mi zależy na tym, żebyście **poukładali elementy na ekranie i wskazali, czym one są**.
- **Prowadząca** (`03:37`): Na przykład, że tutaj będzie **zdjęcie, imię, nazwisko**. Natomiast nie musi to być zrobione kolorowo, nie musicie się zajmować czcionkami, paletą barw — to w tej sytuacji **nie jest istotne**.
- **Prowadząca** (`03:51`): Teraz te prototypy interfejsu powinny mieć **punkt startu**. Jeżeli mam scenariusz, który mówi, że ja chcę... wy zajmujecie się... Powiem tylko, że chciałabym zdefiniować sobie **komitet do oceny**.
- **Prowadząca** (`04:03`): Chciałabym, żeby prototypy **startowały od miejsca, kiedy ja mam dopiero chęć wyrazić** [intencję] — czyli na przykład od okna do tego. A nie, żebym od razu wchodziła do okna, w którym jestem i tam definiuję tę komisję.
- **Prowadząca** (`04:21`): Tylko żebym wiedziała, jak taki [przypadek uruchomić]. Czyli **pierwsza zasada: startujemy od miejsca, czyli od okna, w którym ja ten przypadek uruchamiam**.
- **Prowadząca** (`04:30`): Czyli **pokazać, jak uruchomić**. Takich sposobów może być więcej niż jeden, natomiast **przynajmniej jeden sposób pokażcie**.
- **Prowadząca** (`04:50`): **Druga zasada** jest taka, że jeżeli przebieg jest dość skomplikowany, jeżeli **mapa nawigacyjna jest w kilku oknach**, to **pokażcie mapę nawigacyjną**.

### `[05:00 – 10:00]`

- **Prowadząca** (`05:03`): ...mapę nawigacyjną **między oknami**. Jeżeli tam jest **jedno okno**, to ta mapa jest dla mnie **niepotrzebna**.
- **Prowadząca** (`05:13`): Jak to można zrobić? Na różne sposoby — bo możecie użyć takiej **notacji maszyny stanu**, gdzie to jest widok pierwszy, to jest widok drugi, i pokazujecie mi, **co ja muszę zrobić**.
- **Prowadząca** (`05:24`): Załóżmy, **nacisnąć jakiś przycisk**, żeby zobaczyć, co jest w menu — tutaj nie wiem, przypiszcie cokolwiek. Ja wiem, że wtedy się **przełączę do drugiego okna**.
- **Prowadząca** (`05:40`): Tak żebym widziała, **gdzie się startuje**. To jest **okno startowe** — to tutaj z jedynki — a później, jeżeli tych widoków czy okien jest więcej, to pokazujecie, **jak przejść między nimi**.
- **Prowadząca** (`05:54`): Jeżeli jest jedno, to ta mapa jest zbędna, no to siłą rzeczy.
- **Prowadząca** (`05:59`): **Kolejna rzecz** — możecie pominąć szczegóły typograficzne, kolory. Natomiast **czego nie pomijać**?
- **Prowadząca** (`06:14`): Jeżeli będziecie robić prototypy interfejsu, to **formularze wejściowe**. Powiedzmy, chcę **zarejestrować zespół** i muszę podać **imiona, nazwiska członków zespołu** — to chciałabym, żebyście **wypełnili też te formularze przykładowymi danymi**.
- **Prowadząca** (`06:38`): I żeby to nie było na zasadzie **lorem ipsum**, tylko żebym ja mogła też **z kontekstu domyślić się, gdzie te dane trafiają do naszego modelu**. Czyli **pokażcie przykładowe dane**.
- **Prowadząca** (`06:56`): I teraz **piąta** [zasada]: jeżeli chodzi o to, co jest punktowane — **punktowany jest zakres** [pokrycia] scenariuszy. Możecie pokryć **tylko wątki główne** albo też **wątki alternatywne**.
- **Prowadząca** (`07:12`): **Objęcie wątków alternatywnych prototypami** zwiększa [punktację]... że to możliwe, żeby te wątki zrobić. Czyli trochę możecie **sterować zakresem**.
- **Prowadząca** (`07:21`): Jak skupicie się na **wątkach głównych**, to dostaniecie **mniej punktów**, niż [gdy pokażecie] wszystkie możliwości, jakie [wchodzą w grę] — to tutaj jest obsługa i podział.
- **Prowadząca** (`07:29`): To tutaj jakby ten punkt [się liczy], bo to jest **determinacja przedmiotu**. I w zależności od tego, jak **szczegółowe** będą te diagramy i te scenariusze, czy będą [pokrywały] te diagramy — jak nie, to od razu jakby **z innej puli punktujemy**.
- **Prowadząca** (`07:49`): I teraz tutaj będą jakieś dane znowu — będą się pojawiały **etykietki**, jakieś **pola wyliczone** etc.
- **Prowadząca** (`07:56`): I znowu, **co ja sprawdzam**? Sprawdzam, czy to, co się tu pojawiło, jest **zgodne ze specyfikacją wejścia i wyjścia** oraz czy jest **zgodne z modelem danych**, czyli czy model danych pozwoli mi to przeprowadzić.
- **Prowadząca** (`08:08`): Tak jest w spójności... **Czyli jeżeli tutaj pojawi się np. imię i nazwisko członka zespołu, to to imię i nazwisko powinno być w pakiecie danych i gdzieś w środku na diagramie**.
- **Prowadząca** (`08:21`): Rozumiem na razie intencje — to są **elementy spójnościowe**, sprawdzamy **spójność wewnętrzną**. Tutaj **nie sprawdzam takiej spójności zewnętrznej**, czyli jakby z regułami, w tym sensie tylko...
- **Prowadząca** (`08:29`): ...że jeżeli zapisaliście jakieś **reguły**, które dotyczą naszego przypadku, no to one **wpłyną pewnie na liczbę scenariuszy**. To jeszcze dopiero nie [błąd].
- **Prowadząca** (`08:41`): Natomiast głównie będę sprawdzać w tym zadaniu **spójność wewnętrzną między widokiem, modelem danych i scenariuszem**.
- **Prowadząca** (`08:51`): Czy z mojej strony macie jakieś pytania?
- **Student** (`08:58`): Tak, ja się [zapytam] — ten **model informacyjny** powinien być [omówiony] gdzieś [wcześniej]?
- **Prowadząca** (`09:00`): Formalnie powinnam [omówić] ten model informacyjny gdzieś wcześniej, ale stwierdziłam, że **odsunę to w czasie**, dlatego że i tak nie [byliście]... zanim [przejdziemy] do przypadku użycia.
- **Prowadząca** (`09:08`): A jeszcze jedna rzecz. Jeżeli chodzi o **zakres tego diagramu 2**, to powiedziałam, że on jest **uściślonym diagramem od poprzedniego [etapu]**. Ale to uściślenie, jeżeli chodzi o **atrybuty**, możecie **ograniczyć do swoich przypadków użycia**.
- **Prowadząca** (`09:20`): Czyli **tylko to, co Wam wyszło z Waszych przypadków użycia**. Być może niektóre **klasy nadal pozostaną**, bo są poza zakresem tego [rozważania].
- **Prowadząca** (`09:28`): Chciałabym, żeby **klasy były**, natomiast **mogą być niewypełnione treścią**, bo jeszcze nie rozważaliśmy tych scenariuszy.
- **Prowadząca** (`09:36`): I teraz, żeby Was uspokoić, bo trochę tej roboty jest: **za tydzień na zajęciach** będziecie jeszcze mogli **do Pani konsultować** to, co wrzuciliście [na platformę], i ja do tego **wyznaczę deadline gdzieś tam na weekend**.
- **Prowadząca** (`09:49`): Także teraz spokojnie, żebyście mogli sobie zacząć pracę... mogli przyjść z czymś, co Was jeszcze [niepokoi], popytać — i dopiero wtedy będziemy [to omawiać].

### `[10:00 – 15:01]`

- **Prowadząca** (`10:00`): Wszystko jasne?
- **Student** (`10:03`): Jak teraz Pani wspomniała, odnośnie tego, co my już w tych [pracowniach]... wyłożyliśmy — chodzi o ten **model informacyjny**?
- **Prowadząca** (`10:11`): Tak. Do tej pory robiliśmy [diagram], który się nazywa **model domenowy**. I teraz de facto to jest nasz **punkt startu do modelu informacyjnego**.
- **Prowadząca** (`10:20`): My **czyścimy ten model domenowy**: [dodajemy] atrybuty, dokładamy związki, usuwamy [błędy], które zauważyliśmy, jeżeli jakieś były. To jest takie **uściślenie tego, co poprzednio zrobiliśmy**.
- **Prowadząca** (`10:33`): To uściślenie też polega na tym, że **wskazujemy wszystkie atrybuty ze scenariuszy**, których [wcześniej] nie było.
- **Prowadząca** (`10:41`): Pani [wspomniała] o **specyfikacji wejścia, wyjścia**. To jest — mówiłam o tym, że jeżeli robimy **diagramy aktywności**, to ta specyfikacja wejścia, wyjścia polega na **dopięciu odpowiednich pinów do klas** modelu informacyjnego.
- **Prowadząca** (`10:54`): Jeżeli używamy **notacji tekstowych**, to [tworzymy] **pakiety danych**. Przykład macie, jak wejdziecie sobie na nasz projekt, na **e-portalu** — ja podałam przykład, jak to zrobić. Tam jest taki **dokumencik**, żeby zilustrować intencje.
- **Prowadząca** (`11:09`): Tam jest przykład — **specyfikacja, przykład tekstowy**. Jakbyście chcieli robić **tekstowo**, to tutaj jest **scenariusz**, a tutaj jest **dokument**, jak on [wygląda].
- **Prowadząca** (`11:31`): Tyle z mojej strony. I teraz ja dzisiaj... może zacznę od środka, od Pana Grzegorza. Nie będę dzisiaj za bardzo [omawiać], bo to będzie [przesadzone] — nie chcę Was tym uszczęśliwiać.
- **Prowadząca** (`11:46`): Właśnie robicie sami swoje, ale później **przynieście to do jednego dokumentu**, żeby mi wysłać jako **zestaw**.
- **Prowadząca** (`11:59`): Pamiętajcie, że pewne rzeczy są u Was **wspólne** — ten **model informacyjny jest wspólny**, a pewne są **indywidualne**. I **musicie sobie to poskładać w jedną całość**.
- **Prowadząca** (`12:14`): Ja tutaj podejdę [do Pana]... czy tutaj ma Pan jakieś pytania do **pierwszego etapu**, czy na razie?
- **Student** (`12:21`): Tak. Nie wiem, raczej nie, aż takich nie mam. Super.
- **Student** (`12:29`): Natomiast [patrzę], że tak na **wygląd** bardzo podobne. Okej. Lubię ten kształt.
- **Student** (`12:46`): Ja mam w zasadzie takie główne pytanie: **czy w tych historyjkach, w epikach, powinny być tylko określenia słownikowe**?
- **Prowadząca** (`12:59`): Nie bardzo rozumiem pytania. Czy chodzi o tę **listę**, plakat, czy to...? Powiem tak...
- **Prowadząca** (`13:03`): Czy to ma być **wielkimi literami**? Nie, nie musi. Czy to ma być takie bardziej...? Nie, jest jak jest, jest okej.
- **Prowadząca** (`13:07`): Natomiast rozumiem, że te **pojęcia powinny być zdefiniowane w słowniku**.
- **Student** (`13:11`): Tak, one są zdefiniowane.
- **Prowadząca** (`13:12`): Okej, **nie trzeba ich jakoś specjalnie zaznaczać** czy tam [rozdzielać].
- **Prowadząca** (`13:15`): Tak, żeby **nie używać po prostu synonimów**, takich, których [nie ma w słowniku].
- **Student** (`13:19`): Dajcie, bo i tak możecie... A, okej. Możecie, bo ja sobie znajdę.
- **Student** (`13:23`): A, tylko że **one nie są zdefiniowane** wtedy. Po prostu, żeby **nazywać to tak jak**...
- **Student** (`13:27`): To znaczy **słownik jest synonimiczny**? No tak.
- **Student** (`13:31`): Dobra, okej. **Natomiast jeżeli nie musicie, to nie używajcie** [synonimów].
- **Student** (`13:41`): I to... czy ja tu jeszcze mam... Wydaje mi się, że na obecną chwilę to jest **wszystko**. Okej, no dobrze.
- **Student** (`13:45`): **Poprawiliśmy ten schemat**, ten diagram.
- **Prowadząca** (`13:47`): Bo tutaj wcześniej **nie było... użytkownika w ogóle**, okej.
- **Student** (`13:51`): W sensie... A, dobra, okej.
- **Prowadząca** (`13:55`): I **dodaliśmy ten podgląd oceny**, którego wcześniej brakowało i który ja tam **muszę zrobić teraz**.
- **Prowadząca** (`14:01`): Ok, no rozumiem. Ok, no to w takim razie **to jest jeden [wątek]**. Skupienie wymagania materiałowe, ok, skopiuj, ok, zatwierdź skład, ok, zarządzaj.
- **Prowadząca** (`14:12`): Zatwierdź skład, ok... Zobaczmy, czy nie ma czegoś, co by mnie tak jakby od razu... [zdziwiło]?
- **Prowadząca** (`14:18`): Tak, ale na razie nie widzę, bo to jest **podzielone jakby na paczki**, jest ok.
- **Prowadząca** (`14:23`): Jedyne, co sprawdźcie, czy **macie pokryte wszystkie... czy wszystkie historie gdzieś trafiły**, nie?
- **Prowadząca** (`14:29`): Tak, ok. Trafiły, no ok, znaczy [jest dobrze].
- **Prowadząca** (`14:32`): Ok, no to w takim razie **zajmujemy się tymi scenariuszami**, nie? Ok, super. Dziękuję.

---

## 🔗 Powiązane notatki

- [[PO-etap2-formy-specyfikacji-uc-transkrypcja]] — formy specyfikacji scenariuszy użycia (diagram aktywności vs tekst vs język kontrolowany)
- [[PO-etap2-usecase-diagram-transkrypcja]] — diagram przypadków użycia i mapowanie historyjek
- [[PO-etap2-uc-aktorzy-i-role-transkrypcja]] — aktorzy i role w diagramie UC
- [[PO-etap2-analiza-wymagan-transkrypcja]] — wprowadzenie do etapu II (user stories, epiki)
- [[ucd]] — diagram przypadków użycia ZPI-Hub
