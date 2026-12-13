---
aliases:
  - "po2 transkrypcja"
  - "transkrypcja po2"
  - "po etap 3 baza danych i orm"
  - "po etap 3 repozytorium"
title: "Transkrypcja i Wytyczne: Etap III – Baza Danych, ORM (code first) i Repozytorium (PO)"
date: 2026-12-02
course: Projektowanie Oprogramowania
recording_file: "po2.aac / po2.ogg"
duration: "14:20 (aac) / 14:10 (ogg)"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, baza-danych, orm, erd, repozytorium, transkrypcja, etap3]
---

# Projektowanie Oprogramowania – Etap III: Baza Danych, ORM (code first) i Repozytorium

> [!INFO] Metadane nagrania
> - **Pliki źródłowe**: `po2.aac` (14:20, VAD 350,9 s / 41,3%) + `po2.ogg` (14:10, VAD 162,7 s / 19,1%) — dwa nagrania tej samej sesji
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Studenci
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Model**: `mlx-community/whisper-large-v3-mlx`
> - **Język**: `pl`
> - **Metoda**: FFmpeg denoise (`afftdn` + `dynaudnorm`) + Silero VAD + Whisper MLX
> - **Scalanie**: dwie transkrypcje tego samego nagrania — w miejscach nakładania się wybrano czytelniejszy wariant, a fragmenty uchwycone tylko przez jeden plik uzupełniono z drugiego. Znaczniki czasu są przybliżone (±10 s).
> - **Mówcy**: etykiety `Prowadząca` / `Uczestnik` / `W tle` są przybliżone — diaryzacja w obu źródłach była niespójna.

> [!NOTE] Konwencja
> - `[...]` — uzupełnienie redakcyjne: czytelny odpowiednik zniekształconego fragmentu.
> - `[?]` — fragment niepewny; żadne ze źródeł nie dało jednoznacznego odczytu.

---

## 📌 Podsumowanie Wykonawcze

- Zajęcia projektowe: najpierw **wspólny schemat bazy dla całego zespołu**, dopiero potem indywidualne *use case'y*.
- Dwie drogi do schematu: ręczne modelowanie oraz **automatyczne przejście model → schemat bazy** (za taki automat ok. 2–2,5 pkt).
- Podejście ***code first*** z ORM: piszemy encje w kodzie z adnotacjami, ORM sam generuje schemat.
- Na dziś: uruchomić środowisko bazodanowe, przygotować schemat i **wspólne repozytorium**.
- Demonstracja narzędzia: klasy → diagram związku encji → wybór docelowej bazy (Oracle / PostgreSQL) → wygenerowanie schematu.
- W związkach **jeden do wielu** trzeba nazywać role.
- Dokumentację projektu robimy **później**, po implementacji.
- Do uzgodnienia w zespole: technologia bazodanowa i technologie implementacyjne. Wspólne dane testowe to problem, gdy każdy ma osobną bazę.

### ✅ Do zrobienia na dziś

- [ ] Ustalić technologię bazodanową i implementacyjną
- [ ] Przygotować wspólne repozytorium
- [ ] Uruchomić środowisko bazodanowe
- [ ] Zbudować wspólny schemat bazy

---

## 🎧 Zapis rozmowy

### `[00:00 – 05:00]`

- **Prowadząca** (`00:00`): ...[więc] o ile go używacie, jest w stanie z tego zrobić praktycznie automatycznie diagram związku encji, a później z tego diagramu schemat bazy — w zasadzie to macie na zdjęciach.
- **Prowadząca** (`00:13`): Za takie przejście, czyli za taki automat, możecie dostać — nie pamiętam, ile tam jest — ale między 2 i 2,5 [punktu].
- **Prowadząca** (`00:21`): Innym sposobem, który często studenci stosują, jest wykorzystanie ORM-ów, które są w stanie wygenerować schematy na podstawie kodu.
- **Prowadząca** (`00:30`): To jest tak zwane podejście *code first*: piszemy sobie nasze encje, opisujemy w kodzie, one są odpowiednio [nam] adnotowane
- **Prowadząca** (`00:37`): i ORM na tej podstawie sam [generuje] schematy. I też to traktuję jako element generacji.
- **Prowadząca** (`00:43`): I w zasadzie to, od czego powinniście w miarę szybko zacząć, to jest budowa schematu bazy, która jest wspólna dla zespołu,
- **Prowadząca** (`00:55`): bo później każdy może sobie zrobić sam już swój *use case*.
- **Prowadząca** (`00:58`): No i to jest to, czym możecie się dzisiaj zająć,
- **Prowadząca** (`01:02`): aczkolwiek mówicie, że chciałybyście zająć się innymi rzeczami — czyli jakby od was zależy, z której strony rozpocząć implementację.
- **Prowadząca** (`01:09`): Niektórzy robili już prototypy, jakby praktycznie gotowe [?], więc mogą od tej strony zacząć.
- **Prowadząca** (`01:17`): Inni robili takie bardzo, powiedziałabym, prototypy, które są tylko mockami, więc muszą być przepisane.
- **Prowadząca** (`01:28`): A jak ja bym miała coś sugerować, czym się dzisiaj zająć, to przygotowanie sobie, uruchomienie środowiska bazodanowego, przygotowanie schematu w tej bazie. To jest to, co na dzisiaj możecie zrobić.
- **Prowadząca** (`01:43`): I tak jak powiedziałam, przeskakujemy — wie Pani — ten jakby schemat naszych czynności.
- **Prowadząca** (`01:49`): Przeskakujemy tę część jakby projektową, nie dokumentując jej,
- **Prowadząca** (`01:54`): i możecie sobie o niej porozmawiać, i przeskakujemy od razu do części implementacji,
- **Prowadząca** (`01:58`): a później sobie, jak już powiedziałyście, po zaimplementowaniu wrócimy i sobie dokumentujemy.
- **Prowadząca** (`02:02`): Czyli dokumentacja — bo widać, o którym etapie ja mówię, jak widać, że jest punkt, o którym ja mówię. [?]
- **Prowadząca** (`02:13`): Tak, to jest spóźniona. [?]
- **Prowadząca** (`02:15`): Przepraszam... tutaj Pani Anita... ja bym pracowała z tym, co Pan mówił. [?]
- **Prowadząca** (`02:44`): W zasadzie to teraz to, że zawsze próbuję bazę danych zrobić albo ręcznie, albo automatem — i za tym automatem jest [ORM]. [?]
- **Prowadząca** (`02:54`): A później przechodzimy wtedy do tego, co tutaj było w [rozdziale] 14, i wrócimy później z naszą dokumentacją do tego etapu, który będzie planowany —
- **Prowadząca** (`03:07`): i tu będziecie mieli stabilną dokumentację. Czy dzisiaj macie jakieś pytania?
- **Prowadząca** (`03:09`): Myślę, że jest trochę czasu na pytania. [?]
- **Prowadząca** (`03:11`): Nie, po wytłumaczeniu, tak? A nie wiem, z której Pani strony... to jest okej? [?]
- **Prowadząca** (`03:18`): Ja chciałabym jeszcze raz [podpytać] o tej [skali], bo jeśli chodzi o te [obroty w sytuacji] [?] — to można je wykorzystać. Czy tam jeszcze możecie użyć jakiegoś pokoju, programu informacyjnego — to można jakoś... [?]
- **Prowadząca** (`03:25`): Tak, można go zamontować, jeżeli używaliście już akurat EMA [?]. Tam są stereotypy, które do tego służą.
- **Prowadząca** (`03:33`): Tak, to mogę [wam pokazać] na stronie. [?]
- **Prowadząca** (`03:36`): Później w zasadzie jednym kliknięciem da się z tego zrobić [schemat] związku encji, a z tego wybierzecie sobie [docelowy] sklep bazowy — znaczy SQL, czy to będzie Oracle, czy to będzie PostgreSQL —
- **Prowadząca** (`03:46`): i z tego w zasadzie drugim kliknięciem wygenerujecie naszą bazę.
- **Prowadząca** (`03:50`): Chciałam troszkę o tym [wspomnieć] — zanim jeszcze o tym powiem, może nawet znajdę [Panią], jak zapytać — tak żeby nie było [tego] do tylu etapów. [?]
- **Prowadząca** (`03:58`): Zakładam, że [nieobecność] Pani Anity mogła być [spowodowana] wykładem w czwartek. [?]
- **Prowadząca** (`04:02`): Okej, ale to jest to, co możecie [zrobić], bo to jest łatwe. Teraz tak.
- **Prowadząca** (`04:07`): Pani Oliwia [?] się spóźniła, Pan Popik [?] się spóźnił — jeszcze [ktoś] się spóźnił. [?]
- **Prowadząca** (`04:09`): Okej, ja tutaj najpierw jeszcze znajdę te referencje.
- **Prowadząca** (`04:14`): Mówiłam [tu] o podejściu *code first* — jeżeli używacie ORM-a,
- **Prowadząca** (`04:18`): czyli wtedy trzeba sobie napisać samemu [definicje] klas i odpowiednio je oznaczyć w kodzie,
- **Prowadząca** (`04:23`): a ORM wtedy resztę zrobi [automatycznie]. [?]

### `[05:00 – 10:00]`

- **Prowadząca** (`06:23`): ... *(długa przerwa w nagraniu)*
- **W tle** (`06:26`–`06:53`): „Niech to się zakończy", „Czy ona coś będzie mówiła?", „Czy ona coś wcześniej mówiła?", „Nie mam pytań", „To jest napisane". [?]
- **Prowadząca** (`06:56`): Tutaj jest takie coś nazywane *mapping object model* — pokazuje, jak trzeba oznaczyć klasy.
- **Prowadząca** (`06:58`): On później też ma opcję, jak to [zmapować] na [diagram] związku encji.
- **Prowadząca** (`07:04`): Ważne jest, żeby w rolach — tam, gdzie mamy związki jeden do wielu — nazywać role.
- **Prowadząca** (`07:10`): I w zasadzie tyle. A później jest osobny rozdział, który jest [o tym], jak to zamienić na schematy. [?]
- **W tle** (`07:40`–`10:10`): „Nie ma", „7,46", „Co?", „Zobaczycie", „Dzień dobry", „Dziękuję" — spóźnienia i wejścia do sali.

### `[10:00 – 14:10]`

- **Prowadząca** (`10:32`): Tutaj jedną z [faz], którą bym chciała [omówić] — to to, że [na rysunku]... to się wtedy wyłapało. [?]
- **Prowadząca** (`10:38`): Tutaj widać, że diagram musi być [czytelny] i [użyteczny], jakie [tabele] musi mieć — ok. [?] *(warianty źródłowe: „płatny i używany" / „poważny i formalny"; „stołki" / „skoroce")*
- **Prowadząca** (`10:44`): I jaki z tego wychodzi diagram związku encji.
- **Prowadząca** (`10:47`): A później osobno — jak [wygenerować] z tego programu schematy.
- **Prowadząca** (`10:53`): Poszukajcie — na pewno znajdziecie tam wsparcie.
- **Prowadząca** (`10:56`): A ja jeszcze sobie sprawdzę, kto się spóźnił.
- **Prowadząca** (`11:06`): Myślę, że to, co warto uzgodnić w zespole, to jest technologia bazodanowa i technologie implementacyjne.
- **Prowadząca** (`11:13`): Możecie też sobie dzisiaj przygotować [wspólne] repozytorium.
- **Prowadząca** (`11:18`): Pierwsze co? Repozytorium. Tak, żeby nie trwało nam [to] czasu.
- **Prowadząca** (`11:22`): Ja jeszcze patrzę, czy ktoś jeszcze z [korytarza]... Panie Grysiak, proszę słuchać — ja się pytam, czy jest [ktoś]. Dobra. [?]
- **Uczestniczka** (`12:02`): Ja mam pytanie: [czy] możemy sobie wybrać, jaką chcemy technologię [bazy]?
- **Uczestniczka** (`12:06`): Mamy zajęcia z projektowania [aplikacji] — Pan mówi, że SQL jest zbyt mało. Wystarczy? [?]
- **Prowadząca** (`12:06`): Wystarczy — przy czym nie powinniśmy [kombinować] z [inną bazą], bo jest to [baza], która jest razem z naszą aplikacją. No chyba, że... [?]
- **Prowadząca** (`12:18`): Tak, nie wiem, jak to [sobie] opowiadacie, co zrobicie. Oczywiście ja [nie zabraniam], ale... [?]
- **Prowadząca** (`12:20`): Okej, będzie to wystarczające, czy pewnie dostaniecie [za to] nic extra?
- **Prowadząca** (`12:28`): Tak, bo to jest model relacyjny... ma to, ale może być [różnie]. [?]
- **Prowadząca** (`12:34`): Nic extra.
- **Prowadząca** (`12:40`): Są jakby dwie opcje...
- **Prowadząca** (`12:43`): Czy są inne bazy? Ale to jest nie [skuteczne]. [?]
- **Prowadząca** (`12:51`): Czy istnieje opcja, w której można [sprawdzić], jaka jest ta [baza] — to jest rodzaj SQL?
- **Prowadząca** (`12:59`): A jest na przykład SQL Heavy?
- **Prowadząca** (`13:02`): No, będziecie mieli tylko problem, [jeżeli] chcecie [sobie] [przygotować] dane do testów, nie?
- **Prowadząca** (`13:06`): No to co, każdy [robiłby swoje]? [?]
- **Uczestnik** (`13:09`): W sensie wydaje mi się, że [są od tego] narzędzia.
- **Prowadząca** (`13:12`): Ok, problem jest taki, że jak będziecie sobie testować, to każdy osobno — tak, nie ma problemu,
- **Prowadząca** (`13:20`): [dopóki] nie będziecie [chcieli] pokazać jakichś wspólnych scenariuszy.
- **Prowadząca** (`13:23`): Aha, no to da się [na pewno] [zastosować], [żeby] to działało tak samo. Tylko że to nie jest na pewno, nie?
- **Prowadząca** (`13:30`): No ok, nie ma problemu.
- **Prowadząca** (`13:36`): Czemu Macieja nie ma? Nie wiem. Napisał ci, że nie będzie go?
- **Uczestnik** (`13:42`): Nie. Może [go] nie ma. [?]
- **Prowadząca** (`13:45`): Ja się zajmę tą ciężką [częścią].
- **Prowadząca** (`13:57`): To co się nazywa? A nie ZBiH? [?]

---

## 🔎 Uwagi redakcyjne

Oba źródła myliły te same terminy dziedzinowe — przy scalaniu ujednolicono je na podstawie kontekstu (ORM, encje, adnotacje, ERD, generowanie DDL):

| W zapisie ASR | Odczyt |
| --- | --- |
| „związku pensji", „związku poencji" | **związku encji** |
| „OLM", „RM", „ORL" | **ORM** |
| „podejście go first", „do twarzy", „kod PES", „kod-kresji" | ***code first*** |
| „pensje" | **encje** |
| „mokami" | **mockami** |
| „fazodronowa" | **bazodanowa** |
| „ORAP", „O-Lata" | **Oracle** |
| „POSG", „pozgłosacz" | **PostgreSQL** |
| „scenopasy", „scenę pracy" | **schematy** |
| „poodnotowane", „podnotowanym" | **adnotowane** |
| „przyskakujemy" | **przeskakujemy** |
| „wygranie środowiska" | **uruchomienie środowiska** |
| „smartfona", „smaku" | **schematu** |

**Odrzucone artefakty Whispera** (pojawiają się na ciszy/szumie, nie są treścią nagrania):

- `aac 13:55` — „Nie zapomnijcie zasubskrybować oraz zafollowować mnie na Facebooku i Twitterze" — klasyczna halucynacja modelu, niemal na pewno nie wypowiedziana.
- `aac 02:24` — „vielen dank" — artefakt na szumie.

**Miejsca sporne**: tam, gdzie źródła podawały różne, nieprzystające odczyty, oznaczono `[?]`; w jednym wypadku (`10:38`) zachowano oba warianty w przypisie.

Pliki źródłowe `po2.ogg.md` i `po2.aac.md` pozostawiono bez zmian.
