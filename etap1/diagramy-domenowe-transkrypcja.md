---
aliases: [po transkrypcja, model domenowy audio, po konsultacje, po reguly biznesowe]
title: "Transkrypcja i Wytyczne: Diagramy Domenowe i Reguły Biznesowe (PO)"
date: 2026-10-21
course: Projektowanie Oprogramowania
recording_file: "PO-diagramy-domenowe.m4a"
duration: "27:02"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, model-domenowy, reguly-biznesowe, transkrypcja]
---

# Projektowanie Oprogramowania – Konsultacje: Diagramy Domenowe & Reguły Biznesowe

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `PO-diagramy-domenowe.m4a` (Attachments)
> - **Długość nagrania**: 27 minut 02 sekundy
> - **Uczestnicy**: Prowadząca zajęcia (laboratorium/projekt PO) oraz Studenci
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Metoda transkrypcji**: Audio preprocessing (odszumianie FFT `afftdn`, filtr pasmowo-przepustowy 80-8000 Hz, dynamiczna normalizacja dynamiki `dynaudnorm`), Silero VAD, Whisper Large-v3 (MLX).

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

### Szybka ściągawka (Quick Reference)

| Obszar                         | Wskazówki i Pułapki                                                                                                                                                                                                          |
| :----------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Model Domenowy**             | Modeluje **rzeczywistość dziedziny**, a **NIE system informatyczny**. Zakaz umieszczania elementów technicznych (loginy, hasła, tokeny, tabele łącznikowe).                                                                  |
| **Atrybuty i Typy**            | Atrybuty umieszczamy **tylko wtedy, gdy nakładamy na nie reguły biznesowe**. Dziedziny definiujemy wyłącznie dla typów wyliczeniowych (`enum`, np. dni tygodnia, stopnie/stanowiska naukowe: *asystent*, *adiunkt*).         |
| **Spójność (Kryterium Oceny)** | ⚠️ **Prowadząca bardzo mocno obcina punkty za brak spójności wewnętrznej**: *Każdy element narysowany na diagramie domenowym MUSI znaleźć się w słowniku pojęć* (i odwrotnie w zakresie pojęć rzeczownikowych).              |
| **Reguły Biznesowe**           | Obowiązuje **żelazna reguła słownika**: do formułowania reguł wolno używać **WYŁĄCZNIE pojęć i czasowników z diagramu/słownika**. Słowa spoza diagramu to tylko operatory (*musi, może, tylko wtedy gdy, większy/mniejszy*). |
| **Wymóg Ilościowy**            | Minimum **5 sensownych reguł biznesowych na osobę** (czyli dla zespołu 2-osobowego = **min. 10 reguł**).                                                                                                                     |
| **Krotności a Czas**           | Krotności wynikające z momentu cyklu życia / inicjalizacji (np. program studiów przed naborem vs po naborze) należy **opisać w notatce do diagramu wyjaśniającej przyjęty kontekst** – prowadząca to respektuje.             |
| **Cechy Produktu**             | Nie wolno ograniczać się tylko do cech rozwiązujących główny problem biznesowy – wymagana jest pełna lista cech wspierających (**supportive / must-have**, np. zarządzanie/import studentów).                                |

Poniższe punkty to szczegółowe rozwinięcie wymagań, reguł oceny i pułapek wskazanych przez Prowadzącą:

### 1. Model Domenowy (Diagram Klas Pojęciowych)
* **Domena vs System**: Model domenowy ma modelować **rzeczywistość dziedzinową biznesu**, a NIE system informatyczny.
  - ❌ **Kategoryczny błąd**: Wprowadzanie klas i atrybutów technicznych/systemowych (np. login, hasło, hash, sesja, token, baza danych, tabele łącznikowe).
  - Model opisuje stan funkcjonowania dziedziny, tak jakby systemu informatycznego w ogóle jeszcze nie było.
* **Klasy i Słownik**: Tylko rzeczowniki ze słownika dziedziny.
* **Związki i Operacje**:
  - Czynności/czasowniki (np. *„zapisuje się”*, *„realizuje”*, *„nadzoruje”*) zapisujemy jako **asocjacje** z nazwą i zaznaczonym kierunkiem czytania.
  - Nie wolno zamieniać czasowników w rzeczowniki do słownika (chyba że chodzi o dokumenty/prace).
  - **Role przy asocjacjach**: Warto podawać przy końcach relacji, jeśli planujemy używać ich jako synonimów w dokumentacji lub w regułach biznesowych.
  - **Agregacja / Kompozycja**: Traktowane jako „cukier syntaktyczny” zastępujący nazwę relacji „składa się z”. Zawsze dopuszczalne jest użycie zwykłej asocjacji, jeśli zwiększa to czytelność.
* **Atrybuty i Dziedziny**:
  - Na diagramie domenowym atrybuty umieszczamy **tylko wtedy, kiedy nakładamy na nie reguły biznesowe lub ograniczenia**.
  - Dziedziny (typy) atrybutów definiujemy **wyłącznie dla typów wyliczeniowych (enum / zbiory zamknięte)** – np. dni tygodnia, stopnie/stanowiska naukowe (*asystent*, *adiunkt*, *profesor*).
  - Pozostałych atrybutów technicznych nie wypisujemy na tym etapie.

---

### 2. Spójność Dokumentu – Najważniejsze Kryterium Oceniania
* **Zgodność z dziedziną**: Prowadząca wybacza drobne braki merytoryczne dotyczące samej dziedziny (studenci nie są ekspertami domeny).
* ⚠️ **Spójność wewnętrzna (Klucz do zaliczenia)**: Za brak spójności wewnętrznej dokumentu **prowadząca bezwzględnie i mocno obcina punkty**!
  - **Zasada spójności**: *Każdy element narysowany na diagramie domenowym MUSI znaleźć się w słowniku pojęć.*
  - Nie ma prawa pojawić się na diagramie żadna klasa ani rola, której nie zdefiniowano w słowniku dziedziny.

---

### 3. Reguły Biznesowe (Business Rules)
* **Czym są**: Zdania w języku naturalnym (polskim) wprowadzające ograniczenia na strukturę modelu domenowego (jak model może być instancjonowany) lub na zachowanie/operacje.
* 🔒 **Żelazna zasada słownictwa reguł**:
  - Do formułowania reguł wolno używać **WYŁĄCZNIE pojęć (rzeczowników) i relacji (czasowników) obecnych na diagramie domenowym i w słowniku**!
  - Słowa spoza diagramu mogą być wyłącznie operatorami logicznymi / relacyjnymi: *musi, może, tylko wtedy gdy, dla każdego, nie może, większy, mniejszy, równy*.
  - Cel: analityk przekazuje programiście specyfikację „kawa na ławę”, bez miejsca na domysły.
* **Kategorie reguł**:
  1. *Ograniczenia strukturalne / niezmienniki (invariants)*: Stwierdzenia zawsze prawdziwe dla każdej instancji (np. format i długość kodu, ograniczenia krotności, zakazy kolizji).
  2. *Ograniczenia powiązań atrybutów*: Np. data oddania zamówienia nie może być wcześniejsza niż data złożenia.
  3. *Ograniczenia operacji / Warunki wstępne (preconditions)*: Co musi być spełnione, aby operacja zaszła (np. rejestracja na kurs możliwa tylko po zaliczeniu prerekwizytów; zmiana etapu dopuszczalna przy braku przekroczenia deficytu punktowego).
  4. *Reguły wyliczające / derywowane*: Precyzyjny wzór lub algorytm wyznaczania wartości (np. wyliczanie oceny końcowej na podstawie ocen cząstkowych i wag).
  5. *Nowe pojęcia wywiedzione*: Definiowanie pojęć dziedzinowych na podstawie reguł (np. *„Wypożyczenie jest przeterminowane, gdy minęło 7 dni roboczych od terminu zwrotu”*), a następnie użycie tego pojęcia w kolejnych regułach.
* **Wymóg ilościowy do projektu**:
  - **Minimum 5 sensownych reguł biznesowych na osobę w zespole** (dla 2-osobowego zespołu = **minimum 10 reguł**).

---

### 4. Krotności (Liczności) a Cykl Życia i Czas
* **Problem**: Krotności na diagramie często zmieniają się w czasie (np. nowy program studiów ma 0 studentów przed rekrutacją, ale w trakcie działania ma 1..* studentów).
* **Zalecenie Prowadzącej**:
  - Nie komplikować diagramu.
  - **Dodać notatkę do diagramu wyjaśniającą przyjęty kontekst czasowy/perspektywę** (np.: *„Diagram przedstawia model w stanie ustabilizowanym podczas trwania semestru / rozpatrujemy wyłącznie programy aktywnie uruchomione z zapisanymi studentami”*).
  - Prowadząca wyraźnie podkreśliła: jeśli intencja jest opisana w notatce, nie zakwestionuje krotności.

---

### 5. Cechy Produktu (Product Features) – Pułapka
* ⚠️ **Najczęstszy błąd**: Skupienie się wyłącznie na cechach rozwiązujących główne problemy biznesowe klienta, a zapomnienie o tzw. cechach wspierających (**supportive / must-have**).
* Przykład: System ma automatycznie generować testy i wystawiać oceny – cechą rozwiązującą problem jest algorytm testujący, ale **cechą konieczną (supportive)** jest import/zarządzanie bazą studentów. Bez tego system nie ma prawa zadziałać.
* Lista cech produktu musi być w pełni **kompletna**.

---

## 🎧 Pełny Zredagowany Zapis Konsultacji (Diarization)


### Część 1: Model domenowy, asocjacje, atrybuty i kryterium spójności dokumentu `[00:00 - 03:43]`

- **Prowadząca** (`00:00`): Zagadnienia w Wrocławiu, w tym momencie, gdy zaznaczymy się na kurs, mam relację, która wskazuje, że on się może zapisać, tak? Czyli w ten sposób reprezentuje też podniebną operację, która mogła zachodzić pomiędzy elementami.
- **Prowadząca** (`00:12`): Jeżeli potrzebujecie, możecie nadawać, identyfikować role, które podetestują i lokować je przy końcach asocjacji. Ale to raczej wtedy, kiedy planujecie ich użyć jako synonimów w dokumencie lub jako synonimów używanych w regulach biznesowych.
- **Prowadząca** (`00:30`): Czyli musimy mieć klasy, musimy mieć asociacje lub inne związki, bo to mogą być też generalizacje,
- **Prowadząca** (`00:37`): asociacje nazwane z zaznaczonym kierunkiem jak czytać tą nazwę, oczywiście liczności.
- **Prowadząca** (`00:43`): Kolejne pytanie, które się ma w adresach, to jak mamy atrybuty, czy musimy definiować ich dziedziny?
- **Prowadząca** (`00:50`): Odpowiedź jest tylko w przypadku, kiedy to jest dziedzina wyliczeniowa, czyli mamy zamknięte zbiory.
- **Student** (`00:55`): To znaczy na przykład?
- **Prowadząca** (`00:56`): Na przykład dni tygodnia, albo tytuły naukowe, czy tam stanowiska, asystent adiut.
- **Prowadząca** (`01:04`): Natomiast nie musicie tego robić, możecie, ale nie musicie, bo przypadka pozostała.
- **Prowadząca** (`01:10`): I teraz jaka jest zależność wspólnościowa między modelem dokumentu, bo będę sprawdzał wspólność tego dokumentu,
- **Prowadząca** (`01:18`): Zarówno pod kątem zgodności z dziedziną, ale tutaj jakieś braki czy dziury jestem w stanie wybaczyć, bo nie jesteśmy ekspertami dziedziny, pierwszy raz taki dokument tworzycie,
- **Prowadząca** (`01:28`): ale drugi element spójnościowy, który sprawdzam, to jest wewnętrzna spójność. Czy dokument w środku nie ma niespójności? No i za to każde bardzo, no bo to jesteście w stanie wychwycić.
- **Prowadząca** (`01:38`): Jeżeli chodzi o model domenowy, to on powinien być spójny ze słownikiem na tej zasadzie.
- **Prowadząca** (`01:45`): Każdy element, który jest na tym modelu, musi być w słowniku, ale nie odwrotny.
- **Prowadząca** (`01:51`): Wszystko co w słowniku musi być narysowane, ale wszystko co jest narysowane musi być w słowniku.
- **Prowadząca** (`01:57`): Oczywiście mówimy tutaj o wyborach rzeczownikowych, czyli o nazwach klas zawodów.
- **Prowadząca** (`02:04`): i to wytymujemy w ten sposób czasowników, czyli jak ja wspomniałam, zapisuje się, nie możecie prowadzić, zapisuje się dosłownie.
- **Prowadząca** (`02:13`): W tym razie jak ten produkt na każdą jest wyrozumiały.
- **Prowadząca** (`02:16`): Czyli jeżeli na przykład mamy cechę, że użytkownik musi mieć zweryfikowany numer telefonu, tak?
- **Prowadząca** (`02:21`): Podel domenowy dotyczy domeny, a nie systemu.
- **Prowadząca** (`02:25`): Więc opisujecie takie pojęcia, które występują w domenie i prawdopodobnie będą w systemie, ale nie skupiamy się w ogóle na rzeczach systemowych.
- **Prowadząca** (`02:35`): Czyli na przykład jeżeli planujecie w systemie oddychować użytkownika i planujecie, żeby był identyfikowany przez rogni i hasło, to domenu tego nie ma.
- **Prowadząca** (`02:43`): Bo na razie już poznajemy domenę tak jak ona jest, tak jak ona funkcjonuje, nawet kiedy systemu nie ma.
- **Student** (`02:49`): Okej, a może pani w takim razie podać przykład atrybutu, który trzeba opisać?
- **Prowadząca** (`02:53`): Powiem tak, tylko jeżeli pojawi się w regule biznesowej, a jak nie wystąpią atrybuty, do których będziecie nakładać ograniczenia, to w ogóle ich w tej chwili jeszcze nie ma.
- **Prowadząca** (`03:05`): Czyli tak, pierwsza rzecz to skupiamy się na zrozumieniu dziedziny i możecie sobie myśleć, że przycinamy ten model domenowy do takiej sytuacji jaka jest teraz.
- **Prowadząca** (`03:15`): Opisujemy pojęcia tak jak one są teraz używane.
- **Prowadząca** (`03:18`): Nawet jak nie ma systemu, to nie pojawią się rzeczy, które później dodacie, bo będą potrzebne w systemie.
- **Prowadząca** (`03:25`): Ok, gdyby były jeszcze jakieś pytania takie ogólne, to bardzo proszę, teraz spróbuję odpowiedzieć.
- **Prowadząca** (`03:31`): Natomiast mówię, to jest taki diagram klas prezentujący podjęcia związki pomiędzy nimi, a te buty tylko wtedy, kiedy nakładamy na nie ograniczenia.
- **Prowadząca** (`03:38`): W związku z tym ograniczenie możliwa wartościowanie, dlatego mówiłam o tych wyliczeniach.

### Część 2: Wprowadzenie do reguł biznesowych i związki (asocjacja, agregacja, kompozycja) `[03:43 - 07:48]`

- **Prowadząca** (`03:43`): No to teraz przechodzimy do reguł biznesowych. Nie wiem czy już były na wykładzie, bardzo możliwe, że nie były, ale nie wiem ile teraz, zobaczę ile pani Anita od dostępu ma materiałów, bo ona ma zwykły,
- **Prowadząca** (`03:55`): zwyczaj, że od dostępu teraz dają do przodu, bo jest taki wielki plik i gdzieś to w tym pliku jest. Natomiast reguły biznesowe są to pewne stwierdzenia, czyli zdania,
- **Prowadząca** (`04:05`): będziemy używać tego języka polskiego do wyrażenia tych zdań,
- **Prowadząca** (`04:08`): które wprowadzają ograniczenia albo na strukturę tego modelu domenowego,
- **Prowadząca** (`04:13`): czyli na to jak on może być instansowany później,
- **Prowadząca** (`04:16`): albo na zachowanie, też związane z tym modelem domenowym.
- **Prowadząca** (`04:19`): Tak jak powiedziałam, te czasowniki, których używamy do nazwania operacji,
- **Prowadząca** (`04:23`): pośrednio wyznaczają nam jakie operacje możemy wykonać
- **Prowadząca** (`04:26`): i kiedy instancja takiej asociacji może powstać.
- **Prowadząca** (`04:30`): I teraz, żeby... Może się to służy, że ja już przykładem, żeby to było czytelne.
- **Prowadząca** (`04:45`): Załóżmy, że mam tutaj studia.
- **Prowadząca** (`04:52`): A tutaj mam...
- **Prowadząca** (`04:56`): ...studiów.
- **Prowadząca** (`05:00`): Nie wiem, czy tak będzie prosto, takie coś sensownie, szybko pokazać.
- **Prowadząca** (`05:07`): Tutaj student będzie na jakimś teplakie, który jest w obrębie tego programu.
- **Prowadząca** (`05:15`): Program studiów definiuje n traktów, no co najmniej jeden.
- **Prowadząca** (`05:19`): Jest wtórną ograniczenie, w naszym przypadku nie więcej niż 8.
- **Prowadząca** (`05:22`): nie ma z tym, że już nie, mamy teraz nawet synet.
- **Prowadząca** (`05:29`): To tylko było 8 maksymalnie tych etapów.
- **Prowadząca** (`05:32`): Student jest w danym momencie na konkretnym etapie,
- **Prowadząca** (`05:35`): etap to jest wasz semestr, tak, jak ktoś na pierwszy, drugi, trzeci,
- **Prowadząca** (`05:38`): taka jak to nazywa się bardzo słowa,
- **Prowadząca** (`05:40`): czyli student, jeżeli jest studentem, to jest na konkretnym jednym etapie,
- **Prowadząca** (`05:44`): musi mieć pisanie, tak, a na etapie mam wiele studentów,
- **Prowadząca** (`05:48`): przepraszam, jeśli jeszcze może nie mieć żadnego,
- **Prowadząca** (`05:50`): O, jeszcze nie doszliśmy do tego etapu, który się nie ułatwił.
- **Prowadząca** (`05:53`): No i teraz jakbym chciała to nazwać, tak, student tę stronę studiuje albo realizuje w takim żelaznym tempie.
- **Prowadząca** (`06:04`): Mogę też, tak, najpierw o tym powiedzieć.
- **Prowadząca** (`06:08`): Na ile na tyle opłat składa się? O, patrzcie, to jest taka sytuacja, że zawsze ma się problem, kiedy używać agregacji, kiedy muzycję, a kiedy zbiórkę asociacji.
- **Prowadząca** (`06:22`): Dla mnie, bo ta agregacja jest cyfrą syntaktyczną, która reprezentuje określony zbiór nazw dla asociacji.
- **Prowadząca** (`06:34`): Mogę z niego zrobić zygnał, to tak jak mam cztery pędy, tak?
- **Prowadząca** (`06:38`): Czyli mogę uczyć zawsze, ta jedna to jest live,
- **Prowadząca** (`06:41`): w nią jestem w stanie pokazać wszystko,
- **Prowadząca** (`06:43`): a tamte inne to pomagają mi zrobić to samo łatwiej.
- **Prowadząca** (`06:47`): Więc tak samo w ogóle traktuję agregacje,
- **Prowadząca** (`06:49`): że agregacja jest serw eksponatorem,
- **Prowadząca** (`06:52`): to znaczy jak widzę agregację, to od razu czytam,
- **Prowadząca** (`06:54`): składa się na takie, co Soniki sobie przypisuje.
- **Prowadząca** (`06:58`): Natomiast, gdybym tutaj,
- **Prowadząca** (`07:00`): to jest taka sytuacja, że program studiów mi
- **Prowadząca** (`07:03`): i te konkretne etapy w tej laty mówiąc w wiezie, konfronuje.
- **Prowadząca** (`07:09`): Jeżeli takie coś narysuje, to jest to sytuacja, kiedy ja lubię ten czasownik wiążąco ominąć, bo on jest seplec prowadory.
- **Prowadząca** (`07:16`): Mówi, że jak wywalę ten czasownik, to mi wszystkie kamy nie wpłyną.
- **Prowadząca** (`07:22`): Natomiast mówię, zawsze możecie użyć asocjacji i nawet wyrażenia w masce.
- **Prowadząca** (`07:28`): Więc tutaj omijam nazwę, bo wyście słabo w tym otrzymujecie.
- **Prowadząca** (`07:31`): Natomiast gdybym nie chciała tutaj opozycji, to bym opozycja nie składała się z radą.
- **Prowadząca** (`07:37`): Ja bym nie nazwę radą.
- **Prowadząca** (`07:39`): Student organizuje albo jest na sali.
- **Prowadząca** (`07:46`): To jest mój model domy.

### Część 3: Ograniczenia struktury, kodowanie danych i spójność przy cyklach `[07:48 - 14:10]`

- **Prowadząca** (`07:50`): I teraz ja chciałabym na niego nakładać ograniczenia.
- **Prowadząca** (`07:54`): To są moje regulacje.
- **Prowadząca** (`07:56`): Czy te ograniczenia mogą dotyczyć?
- **Prowadząca** (`07:58`): Albo czegoś co opisujemy w szczególny typ, na przykład określenie aktywów, konwencje w domenie, na przykład my mamy tutaj program studiów ma swój kod, który jest napisem i istnieją ograniczenia obowiązujące na tym, jak ten kod jest kodowany.
- **Prowadząca** (`08:17`): ma przynajmniej długość, zawsze ma taką małą i ma specjalny sposób kodowania,
- **Prowadząca** (`08:22`): w tym na przykład pierwsze trzy pozycje kodują i wyciągnie.
- **Prowadząca** (`08:26`): W tym jest następny rozpisanie, w którym powiedziałbym, jest ten program.
- **Prowadząca** (`08:29`): Więc tylko to ograniczenie, jeżeli rozpoznacie w biznesie,
- **Prowadząca** (`08:33`): możecie zaprosić się kodować w biznesową.
- **Prowadząca** (`08:35`): No i wtedy na to odpowie nam się, że tak,
- **Prowadząca** (`08:38`): Teraz może powiedzieć czy jakiś cech, albo cech aktualnych może dostąpić do tego
- **Prowadząca** (`08:45`): egwansu od programu studiów.
- **Prowadząca** (`08:51`): I teraz tak, są dwa typy akademii, które mamy bezpośrednio wyraźne w tym ekranie.
- **Prowadząca** (`08:57`): I wtedy w żonologii nie muszę tego zapisywać słownie, bo na przykład tak, że taki element
- **Prowadząca** (`09:02`): musi wystąpić, no to ja tutaj jestem w stanie wywalić liczność,
- **Prowadząca** (`09:07`): I to piszę i napiszę 1 do 1. Musi być.
- **Prowadząca** (`09:11`): Tak więc stał tak, że muszę zdefiniować jaki program jest dla mnie mniej interesujący,
- **Prowadząca** (`09:15`): bo jestem w stanie programy zapisać.
- **Prowadząca** (`09:17`): Ale wtedy już rozmiar, długość tego kodu jest istotna.
- **Prowadząca** (`09:21`): Jeżeli mam przyjęty sposób kodowania, to napiszę, musi mieć,
- **Prowadząca** (`09:26`): musi mieć,
- **Prowadząca** (`09:29`): ja bym pamięta, powiedzmy 20 znaków,
- **Prowadząca** (`09:33`): z których pierwsze trzy próbują wydział.
- **Prowadząca** (`09:35`): I mam sposób kodowania.
- **Prowadząca** (`09:37`): Przy pierwszej, to kod wydziału.
- **Student** (`09:43`): I to już tam bezpośrednio definiuje, jak trzymany jest kod w realnym produkcie?
- **Student** (`09:50`): Za kod ograniczenia będziecie musieli go składować w bazie.
- **Prowadząca** (`09:53`): Ale jest taka konwencja, żeby biznes sobie taką konwencję przyjął, my musimy ją zidentyfikować, żeby później to zapewnić.
- **Student** (`10:00`): Tak, ale w takim razie pytanie jest, bo to nie jest wymagane ze strony biznesu, żebyśmy my jakoś trzymali w bazie.
- **Student** (`10:06`): Jeżeli chcielibyśmy ten kod trzymać jako osobne składniki,
- **Student** (`10:09`): takie jak wydział i kolejne kody...
- **Student** (`10:12`): Jakosłownik kodów?
- **Student** (`10:13`): Nie, nie, nie.
- **Student** (`10:14`): W sensie, że jeden kod zawiera kilka składowych
- **Prowadząca** (`10:17`): i później ten faktyczny kod jest już liczony w runtime'ie tak naprawdę.
- **Prowadząca** (`10:21`): Powiem tak, moglibyście to już na poziomie systemu zrobić,
- **Prowadząca** (`10:26`): ale żeby to tak zrobić, najpierw musicie rozpoznać, jak biznes to robi.
- **Prowadząca** (`10:30`): Czyli to jest tak definiowane niezależnie.
- **Prowadząca** (`10:32`): Tak, na razie mówimy, jak biznes mówi tak.
- **Prowadząca** (`10:34`): Wszystkie kody są 20-znakowe.
- **Prowadząca** (`10:36`): Pierwsze trzy kodują mi.
- **Student** (`10:38`): Czyli to co tutaj napisamy jeszcze nie definiuje tak naprawdę tego, tylko ogranicza?
- **Prowadząca** (`10:42`): Ogranicza, to jest sposób implementacji, ale możecie zachowując to ograniczenie w
- **Prowadząca** (`10:47`): różny sposób to zrobić.
- **Prowadząca** (`10:50`): To jest przykład takiego ograniczenia struktury, które nazywamy tym wariantem, czyli
- **Prowadząca** (`10:55`): wariantem stwierdzenia, które zawsze muszą być prawdziwe w każdej instancji.
- **Prowadząca** (`11:01`): I ten jest przykład ograniczenia związanego z kodem.
- **Prowadząca** (`11:07`): Tutaj jeszcze zapomniałam napisać, że studiuję,
- **Prowadząca** (`11:09`): ale mogę studiować na wielu programach,
- **Prowadząca** (`11:12`): a program może mieć serwis studentów.
- **Prowadząca** (`11:15`): To jeszcze możecie nie pamiętać.
- **Prowadząca** (`11:17`): Mogę też, tak się zastanawiam,
- **Prowadząca** (`11:20`): zwłaszcza kiedy mam oparcie na kod,
- **Prowadząca** (`11:23`): mam na tej granicy taką tutaj antenę.
- **Prowadząca** (`11:25`): I moje ruchy biznesowe mogą określać poprawność tej anteny.
- **Prowadząca** (`11:31`): Czyli ja wtedy mogę powiedzieć, że student musi studiować na takim etapie, który jest jednym, który należy do programu studiów, na którym on studiuje.
- **Prowadząca** (`11:42`): Tak, czyli żeby nie było tak, że ja studenta przypiszę do etapu powiedzmy z architektury, a on w ogóle na architekturze nie studiuje.
- **Prowadząca** (`11:50`): Tak, czyli jak mam takie cykle, to już dnia to mi takiego ograniczenia nie pozwoli zrobić, ale ja mogę to zapisać, czyli mogę...
- **Student** (`11:57`): Ale wtedy jesteśmy w stanie zrestrukturyzować diagram tak, żeby on pokazał to?
- **Student** (`12:02`): Wydanie się w tym momencie nie da.
- **Student** (`12:04`): Jeżeli na przykład etap by był już...
- **Student** (`12:07`): Jeżeli każdy program studiów by miał na przykład osobne etapy?
- **Student** (`12:13`): On ma osobny decyzję.
- **Student** (`12:15`): No to wtedy etap już koduje program studiów, nie?
- **Student** (`12:18`): Etap wyznacza mi program studiów, ale ja nie mam gwarancji.
- **Prowadząca** (`12:24`): Na przykładzie, połóżmy, że mam studenta S, przynajmniej tak, bez instancji.
- **Prowadząca** (`12:29`): I ja mówię, że tak, że on tutaj studiuje na programie E1, który ma przymiot etaty E1.
- **Prowadząca** (`12:38`): Ale jeden program E2 ma etat E2.
- **Prowadząca** (`12:43`): Ja pozwolę, że tak. Wszystko jest to prawo.
- **Student** (`12:46`): No tak, ale to wtedy po prostu nie musimy trzymać w ogóle tej relacji studenta program studium, żeby to działało.
- **Student** (`12:52`): Ale trzymamy, tylko żeby nie brali powodu.
- **Student** (`12:55`): Tak, tak, ale jeżeli usuniemy ten link kompletnie, to połączenie.
- **Student** (`12:58`): No ale to wtedy.
- **Student** (`13:00`): To wtedy tylko przez etap.
- **Student** (`13:03`): Ale powiem tak, pierwsze pytanie,
- **Prowadząca** (`13:06`): to nie pytam się, czy jest Pan na pierwszym czy drugim etapie,
- **Prowadząca** (`13:10`): tylko na jakim kierunku Pan studiuje, prawda?
- **Student** (`13:12`): Okej, tak.
- **Student** (`13:13`): A może być też posiłkowana sprawa, nie wiem,
- **Student** (`13:16`): sprawa asociacyjna czy coś,
- **Student** (`13:18`): Czy to znaczy coś, co w tej asociacji nie mogło być?
- **Student** (`13:21`): Mogło być.
- **Student** (`13:22`): Czyli jak to się rozwiązało, to od razu ma to z tym zgodę?
- **Prowadząca** (`13:25`): Tak, tylko byłby inny rozwiązanie, w którym ten problem byłby taki.
- **Student** (`13:28`): Czyli tutaj jeden z was, asociacja, celu z etapem.
- **Student** (`13:31`): Tak.
- **Prowadząca** (`13:32`): Powiem tak, można tego typu problemu zapobiec, stosując różne triki,
- **Prowadząca** (`13:37`): eliminując asociacje, stosując inne konstrukcje,
- **Prowadząca** (`13:40`): ale gdyby takie coś pojawiło się, to dobrze jest pisać regułkę,
- **Prowadząca** (`13:45`): i niemożliwi błędu ustawienia. To wskazuje,
- **Prowadząca** (`13:48`): typy problemów, które mogą wystąpić.
- **Prowadząca** (`13:50`): Żeby w takiej sytuacji zachowiec,
- **Prowadząca** (`13:52`): ja to piszę tak.
- **Prowadząca** (`13:54`): Student musi studiować,
- **Prowadząca** (`13:56`): używam tego tych czasowników,
- **Prowadząca** (`13:58`): na programie studiów,
- **Prowadząca** (`14:00`): może inaczej tak,
- **Prowadząca** (`14:02`): student musi
- **Prowadząca** (`14:04`): być na etapie
- **Prowadząca** (`14:06`): wyznaczonym, czy należącym
- **Prowadząca** (`14:08`): do programu

### Część 4: Czytelność diagramu vs tricki techniczne oraz język reguł biznesowych `[14:10 - 19:40]`

- **Prowadząca** (`14:10`): studium, jak on jest studiowany.
- **Prowadząca** (`14:12`): Tak? I za przykład
- **Prowadząca** (`14:14`): To jest na przykład innego ograniczenia struktury.
- **Student** (`14:17`): A tutaj teraz pani nie ma na tym nieścisłości?
- **Prowadząca** (`14:20`): W sensie nie wiem czy nieścisłości to już jest kompletnie błąd,
- **Prowadząca** (`14:22`): ale tutaj student może mieć wiele programów studiów, a tylko jeden etap?
- **Prowadząca** (`14:26`): To ma ból, reakcję.
- **Student** (`14:29`): To może być każdy etap?
- **Student** (`14:31`): Reakcję.
- **Student** (`14:35`): I wtedy te...
- **Student** (`14:38`): Ale to się daje ogólnie, czyli ten zbiór etapów
- **Student** (`14:41`): należy do tych programów, na których on jest.
- **Student** (`14:44`): To znaczy, że etap musi należeć do programu?
- **Student** (`14:48`): Etap należy do programu.
- **Prowadząca** (`14:51`): Bo tam mamy kompozycję, a przy kompozycji drugi koniec nie może być więcej niż jeden.
- **Student** (`14:56`): Czyli musimy mieć jakby reguły domachowe?
- **Student** (`15:00`): Nie, jeżeli jest kompozycja, kompozycja jest eksponatów,
- **Student** (`15:03`): nie trzeba tutaj niczego określić.
- **Student** (`15:05`): No wszystko to tak naprawdę widać już na diagramie.
- **Prowadząca** (`15:07`): Dokładnie, czyli umawiamy się, że rejestrujecie tylko takie reguły,
- **Prowadząca** (`15:10`): których nie widać albo się nie da wyrazić.
- **Prowadząca** (`15:12`): I są takie, których się nie da wyrazić np.
- **Prowadząca** (`15:16`): z innego podwórka mówimy o przedziale zajęć i reguła biznesowa mówi, że
- **Prowadząca** (`15:24`): do praw magisterskich nie mogą prowadzić osoby, które pracują na stanowisku
- **Prowadząca** (`15:29`): asystenta, albo majątkowego magistra.
- **Prowadząca** (`15:31`): Jest ograniczenie strukturalne
- **Prowadząca** (`15:33`): wskazujące o tym przypisanie kto co może robić.
- **Prowadząca** (`15:35`): Ja tego nie mam jak pokazać.
- **Student** (`15:38`): Chyba, że tutaj też trickami jakimiś typowymi.
- **Prowadząca** (`15:41`): No, trickami, ale nie wiem czy warto robić stricci kosztem czytelności diagramu.
- **Prowadząca** (`15:46`): Czyli robimy diagram jak najbardziej czytelny i po to nakładamy ograniczenia, żeby wskazać w jaki sposób prawidłowo go instantować,
- **Prowadząca** (`15:53`): ale żeby on był użyteczny. Nie wiem czy wyście się uczyli, że chce postosowanie.
- **Student** (`15:58`): Tak.
- **Prowadząca** (`15:59`): Jeszcze za moich czasów były takie, że bardziej chcę, konstrukcje jak napisać najkrótszy program albo najmniej czytelny program.
- **Prowadząca** (`16:07`): To mówię, czasami były takie rozwiązania, że później człowiek 15 minut myślał co te trzy linijki kodu robią.
- **Prowadząca** (`16:15`): No nie o to chodzi nam. Nam chodzi o utrzymanie czytelności, tak? A jeżeli potrzebujemy ograniczyć to sobie tekstem to sobie ograniczamy.
- **Prowadząca** (`16:22`): I teraz jeszcze, akurat ten przykład tego nie pokażę, bo tutaj nie mam czasownika, ale posłużę się innym.
- **Prowadząca** (`16:28`): Chcielibyśmy wskazywać na fakt kiedy student się może zarejestrować na zajęcia.
- **Prowadząca** (`16:35`): i chcemy mieć warunek wstępny do tego procesu, może się zapisać na zajęcia tylko kiedy spełnia prerekwizyty zdefiniowane dla tego kursu.
- **Prowadząca** (`16:45`): I tak mogę zdefiniować regułę, żeby mogła to zrobić, to wszystkie te elementy, jak prerekwizyty, muszą być na tym diagramie.
- **Prowadząca** (`16:56`): I teraz problem z regułami może być taki, jaka jest rola takiej osoby, która definiuje takie rozwiązanie, zrozumieć rzeczywistość i przytłumaczyć ją na sposób, który zrozumie informatyk.
- **Prowadząca** (`17:10`): To tłumaczenie polega na tym, że rysujemy diagram i dopisujemy teksty ograniczające sposób instytucji tego diagramu, korzystając tylko i wyłącznie z pojęć, które są na tym diagramie.
- **Prowadząca** (`17:23`): Nie wolno nam poza tym zbiór pojeść wyjście.
- **Prowadząca** (`17:26`): Dopuszczalne wyjścia to jest musi, może, tylko, czyli inne słowa, które są w takiej regule dotyczą tylko definiowania ograniczeń, jakichś relacji.
- **Prowadząca** (`17:39`): Musi być większy, mniejszy, mniejszy, równy, dokładnie.
- **Prowadząca** (`17:43`): Czyli reguła biznesowa, dlatego jak pisałam tą regułę biznesową, to wszystkie rzeczowniki i czasowy budynku,
- **Prowadząca** (`17:52`): który on te ograniczenia musi mieć, pochodziły ze tego diagramu.
- **Prowadząca** (`17:57`): Kod programu, kod to jest to, program studiów to, to jest ograniczenie, ograniczenie, ograniczenie.
- **Prowadząca** (`18:07`): Ale gdybym chciała zetknić to tutaj, co mówiliśmy sobie, że student musi być na etapie, czy może inaczej, każdy etap studenta, na którym on jest, musi należeć, albo być elementem składowym,
- **Prowadząca** (`18:29`): to ja tłumaczę kompozycję jednego z programów studiów na terenie studenckim.
- **Prowadząca** (`18:34`): Tak, to zmieniam ograniczenia, czyli słownik, który używam,
- **Prowadząca** (`18:40`): jeżeli chodzi o rzeczowniki, czasowniki,
- **Prowadząca** (`18:42`): tylko z tylu diagraficznym, co jest naprawdę na początku trudne,
- **Prowadząca** (`18:48`): bo trzeba, bo mamy regulacje, nie wiem, regulacje zarządzenia pracy i inne,
- **Prowadząca** (`18:54`): gdzie używacie języka biznesowego, a waszym zadaniem jest zrozumieć
- **Prowadząca** (`18:58`): i przetłumaczyć tak, żeby informatyk nie rozkminiał później, co autor miał na myśli i jaka jest interpretacja ustawodawcza, tylko dostaje to kawa na ławę.
- **Prowadząca** (`19:08`): Szczególnym typem reguł, bo na przykład u was wystarczy wyznaczenie oceny. Szczególnym typem reguły są reguły, które coś wyliczają, wyznaczają o tym wartości.
- **Prowadząca** (`19:19`): Na przykład jeżeli potraficie zdefiniować sposób wyznaczania oceny końcowej, to możemy na tę regułę powiedzieć, zdefiniować jak nie.
- **Prowadząca** (`19:28`): Czyli ocena końcowa z tego czy z tego jest wyliczana, wyznaczana i pokazujemy normalnie jak odwołując się do końca tego jak.
- **Prowadząca** (`19:36`): Jakoś jak na ocen składowych i tak ocen składowych dziesiątkowie się widzieć.

### Część 5: Klasyfikacja reguł, przykłady dla projektu ZPI/PO i limit 5 reguł na osobę `[19:40 - 23:26]`

- **Prowadząca** (`19:41`): Kolejna rzecz, jakbyście zepnęli do materiału pamięci, te reguły w sensowie się kategoryzują. One trafiają do różnych kategorii.
- **Prowadząca** (`19:50`): Chciałabym, żebyście też umieli to zrobić, czyli skategoryzować te reguły, ale ponieważ nie chcemy się całej klasyfikacji wprowadzać, to odsyłam was do materiałów źródłowych.
- **Prowadząca** (`19:58`): Jak wejdziecie sobie na materiał, to pani Anita chyba już to opublikowała w materiałach. Nie ma? Na wykład. Nie wrzuciła jeszcze?
- **Prowadząca** (`20:08`): Nie ma. No to zakładam, że pewnie, bo przyszła, żeby ją zapisać, wiedzieć, cóż jej zapisać, to zakładam, że wkrótce to zrobi.
- **Prowadząca** (`20:15`): Więc na razie, dzisiaj, dopóki ona tego jeszcze nie powinna wypowiedzieć, po prostu spróbujcie takie zdania wypisywać, a później wrzucicie je do odpowiedniego kuszyka.
- **Prowadząca** (`20:24`): Tak, to mówię, jeden koszyk to są określenia struktury. Określenia związane właśnie z wartościowaniem atrybutów, tak jak tutaj.
- **Prowadząca** (`20:33`): albo zwartościowanie relacjami między atrybutami. Na przykład jak mam zamówienie i mam datę złożenia zamówienia i datę płatności, no to wiadomo, że data płatności nie może być wcześniejsza niż data zamówienia.
- **Prowadząca** (`20:46`): I to jest takie ograniczenie wiążącemi dwa atrybuty. Oprócz ograniczeń struktury mam ograniczenia operacji i te najczęściej związane są z warunkami wstępnymi.
- **Prowadząca** (`20:55`): wstępnymi. To znaczy co musi być spełnione, aby w ogóle operacja była możliwa.
- **Prowadząca** (`21:00`): Na przykład przeniesienie czy tam zmianę etapu, bo widać, że student jest na jednym etapie,
- **Prowadząca** (`21:07`): ale wiadomo, że studenta się próbuje na kolejny etap i ta zmiana etapu jest możliwa tylko wtedy,
- **Prowadząca** (`21:13`): kiedy student nie przekracza deficytu na przykład punktowego na poprzednim etapie.
- **Prowadząca** (`21:19`): Oczywiście muszę prowadzić jeden klas, żeby ten decyzję wyliczyć.
- **Prowadząca** (`21:23`): Mogę też wprowadzać nowe pojęcia, które w dziedzinie się wykorzystuje, na przykład w kontekście biblioteki mogłabym decyduje kiedy pożyczenie jest przeterminowane i na przykład trzeba naliczać kary.
- **Prowadząca** (`21:41`): Mogę powiedzieć, że pożyczenie jest przeterminowane, wprowadzam nowe pojęcie, to są takie wywiedzenia,
- **Prowadząca** (`21:47`): kiedy minęło z nami 7 dni roboczych od terminu oddania książek i te książki się nie pojawiły.
- **Prowadząca** (`21:54`): I później mogę korzystać z tego nowego pojęcia w innych regułach.
- **Prowadząca** (`21:58`): Czyli dla każdego przeterminowanego pożyczenia muszę naliczyć karę i tam wskazuję jak to naliczać.
- **Prowadząca** (`22:06`): To jest jakby ten koncept. Ja teraz chciałabym, żebyście dzisiaj spróbowali pomyśleć o tych pojęciach, które będziemy przetwarzać, które trafią na ten diagram
- **Prowadząca** (`22:18`): oraz o pierwszych zapisach reguł. Tak, tak powiem, że lepiej zacząć od diagramu, a później pomyśleć jak go ograniczać niż odwrotnie.
- **Prowadząca** (`22:26`): Natomiast możecie popatrzeć się na strukturę dokumentów, czy na inne rzeczy, jak, no na przykład co u was jako reguła biznesowa dobra mogłoby być.
- **Prowadząca** (`22:36`): Na przykład, że etyka mówi, żeby nie recenzować prac swoich dyplomatów, czy swoich podopiecznych.
- **Prowadząca** (`22:42`): Tego, bo to mówię, no nie można być cenią w swojej sprawie, tak.
- **Prowadząca** (`22:47`): Inna rzecz, takie ograniczenie strukturalne, jak macie harmonogram wystąpić, że one w obrębie jednego,
- **Prowadząca** (`22:53`): że zespół nie może być w dwóch miejscach, albo nie mogą się nachodzić w ramach jednego pokoju.
- **Prowadząca** (`22:59`): Więc tego typu ograniczenia łatwo tutaj wskazać.
- **Prowadząca** (`23:02`): Omawiamy się, że ta lista ograniczeń nie musi być kompletna, ale omawiamy się, że 5 na głowę.
- **Prowadząca** (`23:10`): Żeby były sensowne 5 na osobę.
- **Prowadząca** (`23:13`): Czyli będziemy raczej ilościowo niż...
- **Prowadząca** (`23:16`): To się reguł biznesowych, tak?
- **Prowadząca** (`23:18`): Tak, teraz w biznesowych 5 na osobę, jak macie wczoraj jeszcze od nich wypracowane zespoły,
- **Prowadząca** (`23:21`): zwykle ze sobą są 2 osoby, to trzeba wymyślić 10 sensownych reguł.

### Część 6: Problem krotności wynikających z kolejności inicjalizacji i rola notatek `[23:26 - 25:42]`

- **Prowadząca** (`23:26`): Czy do tej części macie jakieś pytania?
- **Student** (`23:28`): Tak, ja mam jeszcze jedno. Bo tutaj czasami się zderzają takie,
- **Prowadząca** (`23:31`): ja nie wiem, czy tutaj konkretnie w tym przykładzie jest dobry,
- **Prowadząca** (`23:33`): ale tak generalnie czasami się zderzają takie przypadki, w których
- **Prowadząca** (`23:36`): te krotności, które zapisujemy, one wynikają wyłącznie z na przykład
- **Prowadząca** (`23:44`): kolejności inicjalizacji. W sensie na przykład tutaj robimy tak,
- **Prowadząca** (`23:48`): Także technicznie może być program studiów?
- **Prowadząca** (`23:52`): Napiszcie w jakim kontekście ten diagram należy przeczytać.
- **Prowadząca** (`23:57`): Czyli po prostu w jakim, bo tak naprawdę to jest kwestia momentu, tak?
- **Prowadząca** (`24:01`): Czyli w dowolnym dniu albo dokładnie na co dzień i dzień.
- **Student** (`24:05`): Dobrze rozumiem, tak? Bo tutaj na przykład program studiów nie musi mieć żadnych studentów.
- **Prowadząca** (`24:13`): Musi mieć, bo jest dopiero uchwalane albo już jest na naszym systemie, ale nabór będzie dopiero we wrześniu.
- **Student** (`24:20`): Tak, ale na przykład moglibyśmy zrobić to odwrotnie, że program studiów robi się wtedy, kiedy już są studenci.
- **Prowadząca** (`24:27`): No to wtedy mówimy, że to jest na dzień, czyli kiedy już zakładamy, że wszystkie programy są uchwalane.
- **Student** (`24:34`): Czyli musimy jakieś założenia zrobić, jak to czytać.
- **Student** (`24:37`): I całą domenę wtedy traktujemy.
- **Student** (`24:38`): Ewentualnie tutaj, jak Wam wychodzą też takie wolności,
- **Student** (`24:42`): to najprościej zrobić notatkę i wyjaśnić wkrotność,
- **Student** (`24:46`): z jakich perspektyw się oddefiniowali, żebym ja je rozumiała
- **Student** (`24:50`): i wtedy się nie czekam, że jest źle oddefiniowana.
- **Student** (`24:52`): Okej, czyli np. może być sytuacja, w której technicznie z poziomu kolejności instancjowania tych rzeczy
- **Student** (`25:00`): nie jesteśmy w stanie tego osiągnąć.
- **Student** (`25:02`): W sensie musielibyśmy podać dwie rzeczy naraz i od razu je połączyć, żeby one były przetrzymane.
- **Student** (`25:06`): Jeżeli byśmy opisali do studenta przy studiu, że jest 1 do nieskończoności, a nie że od 0.
- **Student** (`25:15`): Tutaj od prawej studenta, tutaj od 1.
- **Student** (`25:19`): Tak, no tak, to by się nie odnieść do toku.
- **Student** (`25:21`): Tak, ale to wtedy jest okej w tym diagramie?
- **Prowadząca** (`25:23`): Jeżeli napiszecie, że wyjaśnicie kontekst, czyli zakładają, że rozsądzamy tylko programy, które zostały uruchomione.
- **Prowadząca** (`25:33`): Więc nie mogą robić programy, gdy nie ma studentów.
- **Prowadząca** (`25:36`): Więc jak wyjaśnicie kontekst, no to...
- **Student** (`25:39`): To ja na tyle.

### Część 7: Cechy produktu (Product Features) – pułapka pomijania cech wspierających (supportive) `[25:42 - 27:03]`

- **Prowadząca** (`25:42`): Możecie zacząć pracę nad nowym etapem.
- **Prowadząca** (`25:45`): Czekając, jak podejdę, będę rozstrzygać
- **Prowadząca** (`25:48`): określone pytania z poprzedniego etapu.
- **Prowadząca** (`25:51`): Jeżeli uznam, że pytanie jest na tyle ważne,
- **Prowadząca** (`25:54`): że dotyczy wszystkich, to powiem właśnie.
- **Prowadząca** (`25:57`): Jeszcze jedna rzecz, nie wiem, czy o tym wspomniałam.
- **Prowadząca** (`26:00`): Jak będziecie wypisywać te cechy produktu, to najczęstszym błędem jest to, że skupiacie się tylko na tych cechach, które rozwiązują problemy, zapominając o wszystkich innych, które są must have, żeby w ogóle to działało.
- **Prowadząca** (`26:15`): Więc ta lista cech musi być kompletna, nawet jeżeli niektóre są takie supportive, to znaczy muszą być w ogóle, żeby ten problem rozwiązać.
- **Prowadząca** (`26:25`): Na przykład, nie wiem, muszę, potrzebuję, załóżmy, rozwiązuje problem z oceną studentów, robieniem testów i nie wiem, robię jakieś tam automatyczne testy, cokolwiek, ale zapomniałam w ogóle, co ja tych studentów wezmę.
- **Student** (`26:38`): Mhm, okej.
- **Student** (`26:39`): Tak, czyli żeby...
- **Student** (`26:40`): I wtedy, ale wtedy te cechy też muszą być częścią jakiejś potrzeby, tak?
- **Prowadząca** (`26:42`): No potrzeba jest, tak? Natomiast ona niekoniecznie adresuje problem.
- **Student** (`26:46`): Okej.
- **Prowadząca** (`26:47`): No, tak, nie, nie wprost może, tak? Jest taka cała partie, ale musi być.
- **Student** (`26:51`): Okej.
- **Student** (`26:52`): Dziękuję.

---

## 📋 Propozycje Reguł Biznesowych do Wklejenia do Projektu ZPI / PO

Na podstawie modelu domenowego w pliku `03-Areas/university/projektowanie-oprogramowania/PO model domenowy.md` oraz wskazówek prowadzącej, oto zestaw wzorcowych reguł biznesowych spełniających kryterium słownika:

1. **[Niezmiennik / Etyka]**: *Promotor projektu nie może być jednocześnie recenzentem tego samego projektu.*
2. **[Ograniczenie struktury / Skład zespołu]**: *Każdy członek zespołu musi należeć do dokładnie jednego zespołu w ramach danej edycji.*
3. **[Warunek wstępny / Zgłoszenie pracy]**: *Praca może zostać zarejestrowana w projekcie tylko wtedy, gdy projekt ma przypisanego promotora.*
4. **[Ograniczenie liczności / Recenzenci]**: *Do każdego projektu musi zostać przydzielonych co najmniej dwóch recenzentów przed wyznaczeniem oceny finalnej.*
5. **[Reguła derywowana / Wyznaczanie oceny końcowej]**: *Ocena finalna projektu jest wyznaczana przez przewodniczącego jako średnia ważona ocen cząstkowych wystawionych przez recenzentów zgodnie z wagami zdefiniowanych kryteriów oceny.*
6. **[Warunek operacji / Ocena cząstkowa]**: *Ocena cząstkowa może zostać wystawiona wyłącznie przez recenzenta przydzielonego do danego projektu.*
7. **[Integralność czasowa / Terminy]**: *Data wystawienia oceny finalnej nie może być wcześniejsza niż data rozpoczęcia edycji ani późniejsza niż data zakończenia edycji.*
8. **[Ograniczenie uprawnień / Komunikacja]**: *Komunikat publikowany na kanale informacyjnym musi posiadać autora będącego użytkownikiem o roli koordynatora lub władz katedry.*
9. **[Ograniczenie widoczności / Materiały]**: *Materiał pomocniczy projektu może posiadać status publiczny tylko wtedy, gdy praca zawarta w projekcie została oznaczona jako publiczna.*
10. **[Kompletność oceniania]**: *Ocena finalna projektu może zostać wystawiona tylko wtedy, gdy każdy przydzielony recenzent wystawił ocenę cząstkową dla każdego kryterium oceny obowiązującego w danej edycji.*
