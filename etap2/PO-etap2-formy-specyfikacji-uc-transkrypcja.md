---
aliases: [po etap 2 formy specyfikacji, po scenariusze uzycia, po ocena etapu 1, popik transkrypcja]
title: "Transkrypcja i Wytyczne: Etap II – Formy Specyfikacji Scenariuszy Użycia (PO)"
date: 2026-11-13
course: Projektowanie Oprogramowania
recording_file: "popik.aac"
duration: "14:14"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, przypadki-uzycia, specyfikacja, transkrypcja]
---

# Projektowanie Oprogramowania – Etap II: Formy Specyfikacji Scenariuszy Użycia

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `popik.aac` (w `00-Attachments/`)
> - **Długość nagrania**: 14 minut 14 sekund (854 s)
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Studenci
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Segmenty / słowa**: 145 / 1693
> - **Aktywność mowy (VAD)**: 672.0 s (79.7% całości w 237 segmentach)
> - **Czas transkrypcji**: 56.3 s (15.2× realtime)
> - **Metoda**: Audio preprocessing (FFmpeg `afftdn` + `dynaudnorm`), Silero VAD, Whisper Large-v3 (MLX)

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

> [!NOTE] Kontekst
> Nagranie dotyczy **etapu 2** projektu (scenariusze/specyfikacje przypadków użycia) oraz omówienia **oceny etapu 1**. Transkrypcja ma sporo przekłamań (Whisper) — nazwy własne i punktacja do potwierdzenia na platformie.

### 1. Co trzeba zrobić

- Opracować **scenariusze użycia** dla **dwóch przypadków** (cyfrowe … odpady — nazwa zniekształcona w transkrypcji).
- Wybór formy dokumentacji jest **indywidualny** — nawet w zespole każda osoba decyduje za siebie.
- Materiały, wzory i przewodnik po narzędziach będą opublikowane na platformie („Orka”?).

### 2. Trzy opcje dokumentacji — punktacja

| Opcja | Punkty / przypadek | Kluczowe wymagania |
|---|---|---|
| **Diagram aktywności** (graficznie) | **7,5 pkt** | Tory odpowiedzialności (swimlane), przepływy danych, warstwy: użytkownik / prezentacja / logika biznesowa. Nie może to być diagram blokowy. Przykłady z wykładu. |
| **Specyfikacja tekstowa** (lista kroków / tabela) | **max 5 pkt** | Black-box, pełne wejście i wyjście, kroki „aktor robi → system odpowiada”, bez pseudokodu. |
| **Język kontrolowany + gramatyka bezkontekstowa** | równoważnie (wg prowadzącej) | Składnia wymuszona gramatyką, plugin do IntelliJ, walidacja **składni** (nie sensu), specyfikacje **po angielsku**, wymaga dodatkowej pracy. |

> Wyższa punktacja za diagram = wyższy koszt czasowy. Wybór = trade-off czas vs punkty.

### 3. Zasady specyfikacji tekstowej (lista kroków)

- [ ] Perspektywa **czarnej skrzynki** — opisz **całe wejście i całe wyjście** systemu.
- [ ] Kroki numerowane, w tabeli: **aktor** — **akcja**, **system** — **reakcja**.
- [ ] **Żadnego pseudokodu** i konstrukcji „jeżeli coś, to coś” w wątku głównym.
- [ ] Zamiast `if`: **„System stwierdza, że [warunek]”** → to jest punkt rozgałęzienia i źródło wątku alternatywnego.
- [ ] Wątek alternatywny:
  - [ ] **tytuł sugerujący powód** rozgałęzienia (np. „błędne dane”, „brak uprawnień”),
  - [ ] numeracja typu **3a**,
  - [ ] start **od momentu rozgałęzienia**, nie od początku scenariusza.
- [ ] **Pakiety danych / zbiory rekordów** opisuj osobno pod listą kroków:
  - pola, typy, zakresy (np. `0..30`), komunikaty błędów dla naruszonych reguł.
- [ ] To samo dla wyjścia — np. „system wyświetla katalog produktów” ⇒ zdefiniuj strukturę katalogu (`produkt 0..*`, jego pola itd.).

### 4. Diagram aktywności — różnica względem tekstu

- Przepływy danych opisane **formalnie przez typy / referencje** podpięte do przepływów — nie ma osobnych opisów tekstowych pakietów danych.
- W specyfikacji tekstowej te same dane trzeba opisać słownie — stąd różnica w punktacji.

### 5. Język kontrolowany — jak to działa

1. Import gramatyki bezkontekstowej do IntelliJ (plugin).
2. Piszesz specyfikację → narzędzie na bieżąco sprawdza **zgodność z gramatyką**.
3. Nie sprawdza poprawności logicznej — tylko składnię (jak parser, nie kompilator semantyczny).
4. Gramatyka jest prosta, ale oparta o słowa angielskie → pisz po angielsku.

### 6. Ocena etapu 1 — co robić

- Poziom oceniony **bardzo dobrze**, poprawek niewiele.
- **Do etapu 2 przenieś tylko poprawki dotyczące modelu informacyjnego** — jeśli je uznasz za zasadne.
- Pozostałe uwagi można pominąć.
- Pytania do oceny / szczegółów — zgłaszać od razu na zajęciach.

### 7. Wątek poboczny: system oceniania prezentacji

- Oceniana jest **prezentacja + warstwa wizualna**.
- Zamiast jednej oceny (5/4) — wskazywać **oceny cząstkowe** składające się na końcową.
- Problem: **kryteria nie są powiązane z typem materiału** (plakat vs prezentacja vs raport vs fiszka).
- Postulat: powiązać **wymagania materiałowe z kryteriami oceny**; kryteria muszą być wspólne dla wszystkich.
- **Zadanie:** przygotować nową wersję i na następnych zajęciach przedstawić „na czysto”, co zostało poprawione.

### 8. Do zapamiętania w skrócie

> Diagram = 7,5 pkt, ale musi mieć tory + przepływy + warstwy. Tekst = 5 pkt, ale musi być black-box, bez `if`, z zatytułowanymi wątkami alternatywnymi i osobnymi pakietami danych. Język kontrolowany = dodatkowy narzut, walidacja składni po angielsku, punktacja równoważna.

---

## 🎧 Zapis rozmowy

### `[00:00 – 05:00]`

- **Rozmówca 1** (`00:00`): Zgodnie z Wami, to dwa przypadki, którymi się będziecie dalej zajmować.
- **Rozmówca 1** (`00:05`): No i teraz, co to znaczy zajmować się tymi przypadkami?
- **Rozmówca 1** (`00:08`): Po pierwsze, musimy opisać scenariusze użycia związanego z cyfrowymi i panach odpadów.
- **Rozmówca 1** (`00:14`): I te scenariusze, czy te specyfikacje, możemy zrobić na kilka sposobów.
- **Rozmówca 1** (`00:21`): Wy możecie wybrać sobie sposób, a koszt sposobu przeliczany jest na punkty.
- **Rozmówca 1** (`00:26`): Niektóre są bardziej czasopłonne, inne mniej czasopłonne.
- **Rozmówca 1** (`00:29`): No i wybór wyraża po Was.
- **Rozmówca 1** (`00:32`): Ja tutaj pokażę opcję.
- **Rozmówca 1** (`00:34`): W tym dokumencie, który widzicie na sproń, są dwie opcje,
- **Rozmówca 1** (`00:38`): ale ja jeszcze dołożę trzecią i za chwileczkę ją zdefiniuję.
- **Rozmówca 1** (`00:42`): To, co w tej chwili jest w tym dokumencie, to jest tak.
- **Rozmówca 1** (`00:44`): Możemy dokumentować graficznie diagramem aktywności.
- **Rozmówca 1** (`00:51`): Wtedy za jeden przypadek użycia można dostać 7,5 punkta, jeżeli wszystko jest dobrze.
- **Rozmówca 1** (`00:56`): Ale ten diagnoomatywności musi być zrobiony na odpowiednim poziomie szczegółowości.
- **Rozmówca 1** (`01:01`): Więc co tam musi być? Tam muszą być tory odpowiedzialności, tam muszą być przepływy danych.
- **Rozmówca 1** (`01:11`): To nie może być sobie taki diagram, że jest taka jak sema blokowa, tutaj ewentualnie jakiś tam branż.
- **Rozmówca 1** (`01:19`): Ja muszę widzieć odpowiedzialności w obrębie torów, gdzie tutaj jest użytkownik i tutaj Aneta pokazywała takie przykładowe zakresy odpowiedzialności, gdzie mamy użytkownika, warstwę prezentacji i logikę biznesową.
- **Rozmówca 1** (`01:35`): I to jest te poły, które chciałabym zamówić. Przykłady są na wykładzie, to jest nagłożona ziarna, na której się ma wiatr.
- **Rozmówca 1** (`01:44`): Jeżeli nie zostanie dochowany, to ja również umykam w tej chwili pytanie, czy się opłaca wersowa.
- **Rozmówca 1** (`01:49`): Druga opcja, którą mamy do dyspozycji, to są te napisy tekstowe.
- **Rozmówca 1** (`02:05`): I teraz to o czym mówiła Pani Anita, to jest zwykła specyfikacja kryzysowa w postaci listy kroków.
- **Rozmówca 1** (`02:15`): Ktoś może może odpowie w tle.
- **Rozmówca 1** (`02:21`): W szczególności może być w tabeli. Tak to może być tak. Jeden, aktor coś robi, znaczy coś robi.
- **Rozmówca 1** (`02:28`): Dwa, system coś odpowiada. To taka zwykła literatura.
- **Rozmówca 1** (`02:35`): Przy czym ta lista kroków, żeby ona była przytelna i żeby nie udawała, że jest pseudokodem, powinna być skonstruowana odpowiednio.
- **Rozmówca 1** (`02:47`): Normalnie w sporze takiej liście kroków będą pojawiać się jakieś rozwiązienia, ale jak to rozwiązać? Jak to zapisać?
- **Rozmówca 1** (`02:56`): Nie piszemy, jeżeli coś, to coś, tylko w wątku głównym zakładamy, że coś zachodzi,
- **Rozmówca 1** (`03:04`): więc żeby stwierdzić, że to coś zachodzi, tak robimy tak. System stwierdza, że...
- **Rozmówca 1** (`03:09`): stwierdza, że... i wyjdzie jakiś warunek, jeżeli ten warunek jest prawdziwy, no to dalej wyjdzie ten przepływ.
- **Rozmówca 1** (`03:18`): Stąd każdy taki stwierdza, że jest powodem rozgałęzienia i źródłem wątku alternatywnego.
- **Rozmówca 1** (`03:27`): Czy to jest ten wątek główny? No, czy będziemy pisać wątki alternatywne?
- **Rozmówca 1** (`03:35`): Dla każdego wątku alternatywnego chciałabym, abyście umieścili tytuł sugerujący, co jest powodem rozgałęzienia.
- **Rozmówca 1** (`03:46`): błędne dane lub inno cokolwiek, czyli powód, czyli typu sugerujący, wyjaśniający dlaczego taki wątek powstał.
- **Rozmówca 1** (`03:55`): I nie piszemy całego scenariusza od początku, tylko od momentu, od którego zmieniamy ten wątek, z którego się wychodzimy.
- **Rozmówca 1** (`04:03`): Więc tutaj może się pojawić wyraźnie 3a, będzie system stwierdza, że jakiś wątek przeciwny albo jakiś podtyp,
- **Rozmówca 1** (`04:11`): Zgodzić się, może być, że jest większy fakt, tak?
- **Rozmówca 1** (`04:13`): Stwierdza, że tutaj, czyli widzę, że idę tędy, tutaj to zawiodło, idę tutaj.
- **Rozmówca 1** (`04:22`): Jeżeli to będzie prawdziwe, to idę dalej.
- **Rozmówca 1** (`04:24`): Jeżeli to zawiedzie, to będę miała kolejny kontakt.
- **Rozmówca 1** (`04:27`): Zmieniamy tecje.
- **Rozmówca 1** (`04:28`): I teraz te scenariusze, w szczególności, mogą być upakowane w patelki,
- **Rozmówca 1** (`04:34`): co od razu ściąga z Was konieczne wpisania, co jest na którą stronę.
- **Rozmówca 1** (`04:40`): Bo jeżeli tą samą informację umieścimy w tabelce,
- **Rozmówca 1** (`04:44`): podmienia aktora, to nie wiem,
- **Rozmówca 1** (`04:47`): bo to być różnego, to ogólnie aktor, to jest system,
- **Rozmówca 1** (`04:50`): no to ja wtedy już wiem, jak my w kompisie stosujemy akcję, co robimy.
- **Rozmówca 1** (`04:53`): I tutaj kroki.
- **Rozmówca 1** (`04:59`): O czym należy pamiętać w takiej specyfikacji?

### `[05:00 – 10:00]`

- **Rozmówca 1** (`05:03`): Taka specyfikacja musi definiować nam działania systemu z perspektywy czarnej skrzynki,
- **Rozmówca 1** (`05:08`): w szczególności definiując całe wejście i całe wyjście.
- **Rozmówca 1** (`05:15`): Czyli jeżeli aktor musi dostarczyć jakieś dane,
- **Rozmówca 1** (`05:19`): i jak to jest danych z dołogowania, to danych z użytkowników,
- **Rozmówca 1** (`05:23`): to taka akcja może wyglądać przykładowo tak.
- **Rozmówca 1** (`05:27`): A to podaje, połóżmy, dane logowane, ale w osobnym miejscu, w osobnym miejscu, żeby ktoś wiedzieć, czym są te dane logowane,
- **Rozmówca 1** (`05:44`): bo na tym podstawie nie będą dawać interfejsu. Czyli gdzieś pojawi się później pod tymi listami, pojawią się takie pakiety danych.
- **Rozmówca 1** (`05:53`): Możemy też zrobić zbiory rekordów, gdzie pojawią się dane logowania.
- **Rozmówca 1** (`06:01`): I tutaj będziecie rekord opisywali. Login, cykl danych z określeniami, na przykład 0, 30.
- **Rozmówca 1** (`06:15`): i ewentualnymi komunikatami błędów, które pojawią się, jeżeli naruszamy coś w regułach.
- **Rozmówca 1** (`06:22`): Czyli w ten sposób dokumentujemy sobie pakiety danych. Jeżeli macie papier w jakimś regułze, coś nie chce chodzić, to tutaj od nas zapisujemy.
- **Rozmówca 1** (`06:32`): Podobnie będzie dla wyjścia, bo jeżeli system odpowiedzi na wyświetlanie katalogu produktów stałuszne,
- **Rozmówca 1** (`06:40`): czyli system wyświetla katało produktów, to ja też muszę zobaczyć, co to jest ten katał produktów.
- **Rozmówca 1** (`06:50`): Czyli wiesz, jak się patrzeć na katało produktów. No i tutaj zobaczę, że tam jest produkt na przykład.
- **Rozmówca 1** (`06:57`): I tam jest jego wielu, od zera do wiele. I gdzieś pod spodem zobaczyć, czy nie są do oczu.
- **Rozmówca 1** (`07:02`): Całe wylecie będziemy musieli opisać.
- **Rozmówca 1** (`07:06`): Pytanie dlaczego tego tutaj nie ma?
- **Rozmówca 1** (`07:08`): Dlatego, że tutaj przepływy danych są opisane w postaci pilnów i dopiętych do nich typów, które typy, ja zobaczę na jeden raz.
- **Rozmówca 1** (`07:18`): Tutaj jest to formalnie opisane poprzez odniesienie czy referencję do danych, a tutaj tekstowe.
- **Rozmówca 1** (`07:26`): Rozumiemy na razie?
- **Rozmówca 1** (`07:30`): Ok, to jeszcze, to podejście, wszystko jedno czy użyjecie tabelki czy listy kroków, ono jest mniej ważne, tu jest 5 punktów maksymalnie za przypadek, no bo koszt do stworzenia tekstu jest o wiele mniej śmieci tych rachunków.
- **Rozmówca 1** (`07:45`): I jeszcze jest trzecia opcja, mianowicie z kolegą z tej stacji, która też prowadzi grupy zainicjowe, opracowaliśmy taki język kontrolowany do opisu, specyfikacji przypadków użycia,
- **Rozmówca 1** (`08:00`): który narzuca użycie pewnej składni, tak jak kompilator języka narzuca użycie pewnej składni.
- **Rozmówca 1** (`08:08`): Ten język kontrolowany jest wspomagany przez gramatykę bezkontekstową,
- **Rozmówca 1** (`08:17`): którą można sobie w IntelJ, jeżeli macie jak w IntelJ, zaimportować.
- **Rozmówca 1** (`08:21`): I wtedy, jak napiszecie sobie taką specyfikację, to na życiu wam sprawdzi, czy ona jest zgodna z gramatyką.
- **Rozmówca 1** (`08:28`): Nie sprawdzi sensu, jak w kodzie programu kompilatywnego sprawdza, co ma robić, tylko sprawdzi, czy jest poprawnie zapisane.
- **Rozmówca 1** (`08:36`): Takie informacje o tym narzędziu i o jak tyczek, który pokazuje, jak go użyć opublikuję na orkału,
- **Rozmówca 1** (`08:46`): ale mówię, ponieważ tutaj trzeba wykonać dodatkowe czynności.
- **Rozmówca 1** (`08:49`): zainteresować sobie, zainteresować.
- **Rozmówca 1** (`08:52`): Zaciągnąć sobie plugin do Fidj, albo innego narzędzia,
- **Rozmówca 1** (`08:56`): który jest w stanie tą gramatykę bezkontekstową czytać i sprawdzić.
- **Rozmówca 1** (`09:00`): No i trzeba się dostosować do tej gramatyki.
- **Rozmówca 1** (`09:03`): I ona jest bardzo prosta, przy czym, no,
- **Rozmówca 1** (`09:06`): parę język jest ze słowem angielskiego, więc trzeba te specyfikacje wziąć po angielsku.
- **Rozmówca 1** (`09:10`): To możemy, proszę, tą stroną wyjście do punktu.
- **Rozmówca 1** (`09:14`): Czyli traktuję to równoważnie z bibliotekami.
- **Rozmówca 1** (`09:17`): To poleży na stronie. Decyzje każdy może podjąć indywidualnie, czyli nawet jak pracujecie w zespole, to każda osoba za siebie wybiera sposób.
- **Rozmówca 1** (`09:27`): Czy jakieś macie tutaj pytania? Mniej w pełni część z tych pytań publikuje, będzie mogła spokojnie sobie popatrzeć, czy wam to pracuje, czy nie.
- **Rozmówca 1** (`09:38`): I to tyle, jeżeli chodzi o zróżnotę aktywacji.
- **Rozmówca 1** (`09:42`): Jakieś pytania?
- **Rozmówca 1** (`09:44`): Wtedy, że wszystko jasne?
- **Rozmówca 1** (`09:46`): Również, że parę części z tej szkoły, a na tej nie są, bo nie widzieliście artykułu,
- **Rozmówca 1** (`09:49`): jak był przykład język, ale intencja jest taka, że wciągamy sobie taką gramatykę,
- **Rozmówca 1** (`09:56`): piszemy tekst, narzędzie jest w stanie od razu sprawdzić, czy ten tekst jest zgodny z tą gramatyką.

### `[10:00 – 14:14]`

- **Rozmówca 1** (`10:02`): No to tyle, jeżeli chodzi o mnie.
- **Rozmówca 1** (`10:06`): I teraz może dzisiaj zacząć, jest to wydarzenie, że się tak posuwać.
- **Rozmówca 1** (`10:10`): Chciałabym, żebyśmy lepiej wyjaśnili ewentualne możliwości pochodzące z oceny etapu pierwszego,
- **Rozmówca 1** (`10:16`): bo mówiłam, że ja oceniam, ale mam czegoś nie zauważyć, źle to rozumieć itd.,
- **Rozmówca 1** (`10:22`): więc macie taką możliwość do pytania o szczegóły.
- **Rozmówca 1** (`10:26`): Jeżeli chodzi o poprawki, które trzeba tam nanieść, to tak naprawdę
- **Rozmówca 1** (`10:31`): Poziom jest w mojej ocenie bardzo dobry i tych poprawki w zasadzie niewiele trzeba zrobić.
- **Rozmówca 1** (`10:37`): Jedyne poprawki, które będą rzutować na kolejny etap to te, które by pojawiły się do modelu informacyjnego.
- **Rozmówca 1** (`10:43`): Jeżeli jakieś były i uznacie je za stosowne, to trzeba je zinkorporować, czyli przenieść do następnego etapu.
- **Rozmówca 1** (`10:49`): Inne w zasadzie możecie pomóc.
- **Rozmówca 1** (`10:51`): Także to ja idę tutaj do Was, jeżeli macie pytania do oceny, coś chcielibyście wyjaśnić, to jest ten moment, a później będę szła i wybierałam z tej strony.
- **Rozmówca 1** (`11:06`): Dostaliście ocenę? I co, odwiadacie się na czekanie?
- **Rozmówca 1** (`11:15`): Jeżeli macie, to idę dalej, bo mam nadzieję, że wyszły
- **Rozmówca 1** (`11:21`): do zapisów.
- **Rozmówca 1** (`11:24`): To idę do Was, czy jakieś pytania do oceny?
- **Rozmówca 1** (`11:31`): Chyba jeszcze się nie pojawiłaś.
- **Rozmówca 1** (`11:35`): Mamy tutaj do Panią Musa
- **Rozmówca 1** (`11:39`): czyja to perspektywa do tego? No bo nie mam autora.
- **Rozmówca 1** (`11:43`): Ale specyficznie się pytaliśmy właśnie o to, z czym zapisałaś zajęcie. No mówiłam, żebyście pisywali tam
- **Rozmówca 1** (`11:47`): ja wiem, cudem, nauczycie to. Tak, no to tak jest właśnie,
- **Rozmówca 1** (`11:51`): żeby następne to pisać. W tym jednym. Oceniam prezentację
- **Rozmówca 1** (`11:55`): i oceniam warstwę wizualną, więc warto jest
- **Rozmówca 1** (`11:59`): nie ograniczać tej oceny tylko do typu 5 albo 4,
- **Rozmówca 1** (`12:04`): tylko wskazywać rozliczone oceny cząstkowe,
- **Rozmówca 1** (`12:07`): z których się później poskłada ocena całkowitej.
- **Rozmówca 1** (`12:09`): Tak, w sensie my tu mamy wynik kryterium.
- **Rozmówca 1** (`12:14`): Założenie jest takie...
- **Rozmówca 1** (`12:15`): Dobra, ale jest wynik kryterium, a gdzie są kryteria?
- **Rozmówca 2** (`12:20`): W sensie to jest w ramach komentarza.
- **Rozmówca 2** (`12:23`): No nie, kryteria muszą być wspólne dla wszystkich.
- **Rozmówca 2** (`12:26`): O, to jest kryterium.
- **Rozmówca 1** (`12:27`): Tak, jest kryterium. To w takim razie idziemy do komentarza. Zobaczmy jeszcze raz na komentarz, bo jeżeli są kryteria, to po prostu powiązanie kryteriów oceny z typem materiału.
- **Rozmówca 1** (`12:39`): Dobra, już wiem o co mi chodziło. W zależności od tego, czy to jest plakat, czy to jest prezentacja, ja te kryteria mogę mieć inne.
- **Rozmówca 1** (`12:48`): Tak, czyli powinniśmy powiązać wymagania materiałowe z kryterium oceny.
- **Rozmówca 1** (`12:51`): Wymagania, tak na przykład. Także bo plakat to tylko oceniamy wersję wizualną, nie?
- **Rozmówca 1** (`12:58`): Czyli w teorii materiał można było wyrzucić wyżej i materiał zawiera wymagania, tak? Nie.
- **Rozmówca 1** (`13:04`): To założenie jest takie, że kryterium ogólnie dotyczy się materiału, ale ono jest w formie tekstu, dlatego można do raportu i do fiszki określić inne kryteria.
- **Rozmówca 1** (`13:13`): Ale chodzi o to, że nie są powiązane z materiałem aktualnie, z typem materiału.
- **Rozmówca 1** (`13:16`): No nie są.
- **Rozmówca 1** (`13:17`): No dlatego właśnie chciałabym móc rozdzielić, wyseparować to.
- **Rozmówca 1** (`13:20`): Dobrze.
- **Rozmówca 2** (`13:21`): Okej, to o to chodziło.
- **Rozmówca 2** (`13:23`): Czy to ma sens?
- **Rozmówca 2** (`13:25`): Okej.
- **Rozmówca 2** (`13:26`): Okej, no dobra.
- **Rozmówca 1** (`13:27`): To powiem tak, spokojnie mówię, spróbujcie jakby przygotować nową wersję i w następnym kółku, ja już na czysto powiecie co poprawiliście, ja powiem czy to jest okej czy nie okej.
- **Rozmówca 1** (`13:37`): Czy jakieś uwagi do oceny, do tych zgłaszanych uwag?
- **Rozmówca 1** (`13:42`): No poza tą gwiazdką tutaj.
- **Rozmówca 1** (`13:43`): No tak, tylko że i tak znaleźliśmy, że tam coś jest nie tak w sensie okej. I reszta się zgadzacie, tak?
- **Rozmówca 2** (`13:49`): Reszta tak.
- **Rozmówca 1** (`13:51`): No to w takim razie, tak chwileczkę, przejdę do punktu, gdzie widać skacey.
- **Rozmówca 1** (`13:55`): No na razie idę dalej.