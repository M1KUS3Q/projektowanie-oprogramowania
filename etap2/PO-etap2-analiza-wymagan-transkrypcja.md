---
aliases: [po etap 2 transkrypcja, analiza wymagan transkrypcja, user stories po, po wyklad wymagania]
title: "Transkrypcja i Wytyczne: Etap II – Analiza Wymagań i User Stories (PO)"
date: 2026-10-29
course: Projektowanie Oprogramowania
recording_file: "PO2-glowne.m4a"
duration: "09:41"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, wymagania, user-stories, epiki, transkrypcja]
---

# Projektowanie Oprogramowania – Wprowadzenie do Etapu II: Analiza Wymagań & User Stories

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `PO2-glowne.m4a` (w `00-Attachments/`)
> - **Długość nagrania**: 9 minut 41 sekund (581 s)
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Studenci
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Aktywność mowy (VAD)**: 489.2 s (84.1% całości w 168 segmentach)
> - **Metoda transkrypcji**: Audio preprocessing (FFmpeg `afftdn` + `dynaudnorm`), Silero VAD, Whisper Large-v3 (MLX).

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

### Szybka ściągawka (Quick Reference)

| Zagadnienie                   | Wskazówki i Pułapki                                                                                                                                                                                                                                                                                    |
| :---------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Przejście do Etapu II**     | Koniec elementarnego etapu analizy biznesowej (problemy i potrzeby na wysokim poziomie abstrakcji). Rozpoczyna się **analiza wymagań** – oczyszczenie wymagań i ujęcie ich w jednolitym szablonie.                                                                                                     |
| **Rekomendowane podejście**   | **Podejście tekstowe: User Stories pogrupowane w Epiki** (Prowadząca oficjalnie rekomenduje to podejście – punktacja jest identyczna jak za podejście graficzne, a oszczędza mnóstwo czasu).                                                                                                           |
| **Alternatywa graficzna**     | Diagram wymagań (np. SysML/UML w Visual Paradigm), gdzie każde wymaganie to klasa z atrybutami (`id`, `nazwa`, `tekst`). Stosowane głównie w przemyśle przy wymogu pełnego, automatycznego śladowania (*traceability*).                                                                                |
| **Szablon User Story**        | `Jako <rola/aktor>, chcę <akcja/funkcjonalność>, aby <wartość biznesowa/uzasadnienie>`.                                                                                                                                                                                                                |
| **Wartość biznesowa**         | Każda historyjka **musi posiadać jasne uzasadnienie biznesowe** („aby...”). Wymaganie bez wartości biznesowej jest błędem specyfikacji.                                                                                                                                                                |
| **Epiki (Epics)**             | Elementy grupujące wymagania. **Zasada spójności**: należy wybrać **jedną jednolitą strategię grupowania** dla całego projektu: <br>1) wg ról/aktorów, <br>2) wg encji/domen biznesowych (np. konto, profil), <br>3) wg procesów biznesowych (np. proces zakupowy, urlopy). Zakaz mieszania kryteriów! |
| **Ziarnistość (Granularity)** | Historyjki muszą mieścić się w ramach **pojedynczej iteracji** (1–2 tygodnie pracy). Zamiast wielkich bloków (np. *„zarządzanie profilem”*) rozbijać na atomowe akcje: *„zmiana hasła”*, *„dodanie zdjęcia profilowego”*, *„edycja danych osobowych”*.                                                 |
| **Termin Etapu I**            | Zamknięcie i wyczyszczenie dokumentu Etapu I (z uwzględnieniem uwag z konsultacji): **najpóźniej do soboty**.                                                                                                                                                                                          |

---

### Kluczowe Zasady Formułowania Historyjek Użytkownika

1. **Struktura szablonu**:
   - `Jako [rola] chcę [akcja], aby [wartość biznesowa]`.
   - Przykład z zajęć: *„Jako nauczyciel chcę odnotowywać obecność, aby sprawdzić czy studenci spełniają wymagania/prerekwozyty do wystawienia ocen.”*
2. **Dekompozycja ogólnych założeń**:
   - Jedno ogólne wymaganie z wizji biznesowej (*„System umożliwia obsługę projektów”*) powinno przekształcić się w serię powiązanych, precyzyjnych historyjek użytkownika.
3. **Traceability (Śladowanie)**:
   - Wymagania muszą być powiązane z problemami/potrzebami zidentyfikowanymi w Etapie I.

---

## 🎧 Zapis Rozmowy

### Segment 1 `[00:00 - 04:00]`

- **Prowadzący / Prowadząca** (`00:00`): ...odsourcingową, która w ten sposób definiuje wymagania i tak, jaki dokument przekazali krótkie ze twórców, no to żadne ze wspólnie stanicznych wymagań nie ma, bo wymagania są bardzo rozmięte, tak?
- **Prowadzący / Prowadząca** (`00:12`): Czyli brakuje wielu szczegółów, które określają warunki użytkowania.
- **Prowadzący / Prowadząca** (`00:17`): Stąd, że zakończyliśmy taki, powiedziałabym, elementarny etap analizy biznesowej, gdzie skazaliśmy problemy i potrzeby,
- **Prowadzący / Prowadząca** (`00:26`): idące z tego wymagania na bardzo wysokim poziomie abstrakcji i teraz przechodzimy do już fazy analizy wymagań.
- **Prowadzący / Prowadząca** (`00:34`): Na podstawie analizy wymagań zaczyna się najpierw od zdefiniowania wymagań, a później będziemy je analizować,
- **Prowadzący / Prowadząca** (`00:41`): zdobyć, wytymujące informacje z komerciów,
- **Prowadzący / Prowadząca** (`00:45`): albo jednego do tego nastąpi, to chciałabym powiedzieć, co się dzieje w tej fazie
- **Prowadzący / Prowadząca** (`00:49`): analizy wymagań. W pierwszym etapie
- **Prowadzący / Prowadząca** (`00:53`): oczyszczamy wymaganie zapisujemy w jednolitym formacie. Myśmy
- **Prowadzący / Prowadząca** (`00:57`): uzgodnili, że na poziomie wizji ten format
- **Prowadzący / Prowadząca** (`01:01`): dodaje takie zdania system coś tam, prawda? To jest jedno jak szablon
- **Prowadzący / Prowadząca** (`01:05`): stosowany powszechnie w liczbie oprogramowania do pisa wymagań.
- **Prowadzący / Prowadząca** (`01:09`): Ponieważ chcielibyśmy, żebyście używali różnych podejść do identyfikacji wymagań, a jednym z tych podejść poprzednio stosowanych w praktyce przedsiębiorstwa IT jest używanie innego szablonu zwanego historyjkami użytkownika, to teraz zabawimy się w taką aktywność, gdzie będziecie tłumaczyć wymagania z jednego języka na drugie,
- **Prowadzący / Prowadząca** (`01:34`): wskazując jednocześnie dlaczego uznajecie, że takie wymaganie jest potrzebne.
- **Prowadzący / Prowadząca** (`01:39`): Czyli, żeby to było czytelne, pokażę Wam dwie opcje, ale będę zamiast najwyższej, więc o tej więcej powiem.
- **Prowadzący / Prowadząca** (`01:46`): Jeżeli teraz przechodzimy do identyfikacji wymagań na określenie,
- **Prowadzący / Prowadząca** (`01:51`): to identyfikacja wymagań może przyjąć dwie postaci z takim dokumentem, albo być listą tekstowych wymagań i tekstów.
- **Prowadzący / Prowadząca** (`02:01`): Wybrzmienie historyjki u użytkownika, user stories, pogrupowane wypliki, czyli etik jest czymś, co grupuje na user stories.
- **Prowadzący / Prowadząca** (`02:12`): Albo, gdy wypracujemy podejście graficzne, i rysujemy diagram wymagań, gdzie każde wymaganie jest akceptowane jako plasa.
- **Prowadzący / Prowadząca** (`02:21`): Tak, wymagania są wykluczowane jako klasy, ale możemy zbierać wymagania w większe struktury.
- **Prowadzący / Prowadząca** (`02:33`): Na przykład tworzenie takiej klasy są wymagania na system, tutaj nie ma żadnego wymagania.
- **Prowadzący / Prowadząca** (`02:39`): No i tutaj grupujemy sobie wymagania, stawiając jakieś grupy, czyli coś, co odpowiadałoby epiką jako element grupujący,
- **Prowadzący / Prowadząca** (`02:49`): a później tutaj wynikające z tego wymagania opisywane w postaci klas.
- **Prowadzący / Prowadząca** (`02:57`): Taki wymiar wymagań jest dostępny w biżurze zapewnień.
- **Prowadzący / Prowadząca** (`03:00`): Ta klasa ma takie zetniewane elementy atrybuty, jak identyfikator, nazwa i tekst wymagania.
- **Prowadzący / Prowadząca** (`03:07`): I ten tekst wymagania, jako tekst mógłby być niczym innym niż taką historię.
- **Prowadzący / Prowadząca** (`03:14`): Czyli gdy tak, to mam graficzne reprezentacje tego, co sobie można zachwycać tekstowo.
- **Prowadzący / Prowadząca** (`03:19`): Ponieważ przy dużych systemach te graficzne reprezentacje się nie związają, to jest o wiele ogromne.
- **Prowadzący / Prowadząca** (`03:25`): Powiem tylko, że dla samolotu jakiegoś tam, list na wynik, to jakieś 14 tysięcy.
- **Prowadzący / Prowadząca** (`03:31`): 14 tysięcy wymagane do integracji, to trzeba to wciąć do mewy, żeby to w ogóle nie obracać.
- **Prowadzący / Prowadząca** (`03:39`): nieoprecyjną. Podejście graficzne jest stosowane wtedy, kiedy chcemy utrzymać pełne śladowanie do decyzji projektowych
- **Prowadzący / Prowadząca** (`03:48`): na temat jednego narzędzia. Czyli chcemy sobie zapisać, gdzie my byśmy później w przyszłości znaleźć,
- **Prowadzący / Prowadząca** (`03:54`): gdzie to wymaganie konkretnie zostało zrealizowane, to te narzędzia mają takie mechanizmy śladowania,
- **Prowadzący / Prowadząca** (`03:59`): że możemy sobie wtedy jak raz do tego co wystrzygać. Na przykład takie wymaganie nie ma, zresztą

### Segment 2 `[04:03 - 08:03]`

- **Prowadzący / Prowadząca** (`04:03`): przynajmniej też nie ma czasu na tego, te podejścia często.
- **Prowadzący / Prowadząca** (`04:06`): To ja rekomenduję podejście pierwsze, ale to już do was.
- **Prowadzący / Prowadząca** (`04:11`): Nie pamiętam, czy aby zobaczyć na komputacji, być może na tytułie podejścia jest troszkę więcej punktów.
- **Prowadzący / Prowadząca** (`04:18`): Zobaczmy, tutaj jesteśmy w tłumisku.
- **Prowadzący / Prowadząca** (`04:21`): Jest więcej tych mawek. Nie ma, nie ma. Jest więcej.
- **Prowadzący / Prowadząca** (`04:25`): Tyle samo punktów jest, jak i w rekomendowaniu, które to jest pierwsze podejście,
- **Prowadzący / Prowadząca** (`04:28`): To jest zwykły dokument tekstowy, gdzie mam historię użytkownika.
- **Prowadzący / Prowadząca** (`04:35`): Jak na historii użytkownika, jak sobie popatrzycie gdzieś w tej telewizji,
- **Prowadzący / Prowadząca** (`04:40`): to jest ten szablon.
- **Prowadzący / Prowadząca** (`04:42`): Szablon ma mniej więcej więcej niż jeden.
- **Prowadzący / Prowadząca** (`04:44`): Najczęściej używany wygląda tak jako, tutaj jest roła.
- **Prowadzący / Prowadząca** (`04:51`): Podobnie wymagania sobie z tego użytkownika.
- **Prowadzący / Prowadząca** (`04:54`): C, tam gdzie jest jakaś akcja.
- **Prowadzący / Prowadząca** (`04:58`): I później, ponieważ możecie znaleźć inne szablony, to jest zasadownie.
- **Prowadzący / Prowadząca** (`05:08`): Natomiast mniej więcej jak to wygląda, możecie sobie zobaczyć jakie inne szablony są, wybrać jeden, który Wam najbardziej pasuje i tego używać.
- **Prowadzący / Prowadząca** (`05:16`): No i teraz przykładowy wymag... jaka jest wartość takiego podejścia?
- **Prowadzący / Prowadząca** (`05:22`): Wartość tego obwodeścia jest taka, że za każdym razem musicie sami się przekonać, że wymaganie rzeczywiście jest potrzebne, wnosi wartość biznesową, bo to jest w tej części uzasadnienie.
- **Prowadzący / Prowadząca** (`05:31`): Na przykład, nie wiem, jako nauczyciel chcę odnotowywać obecność, aby sprawdzić czy studenci tam spełniają wymagania czy prekwizyty do wystawienia ocen.
- **Prowadzący / Prowadząca** (`05:46`): Widać, że ten poziom specyfikacji nie różni się bardzo od tego co mieliśmy do tej pory, bo dalej brakuje szczegółów, ale porządkuje, po pierwsze używa takiej techniki, która jest używana poprzednio przy mnie, po drugie porządkuje wymagania, to jest taki etap, gdzie możemy tą listę wymagań uzupełnić.
- **Prowadzący / Prowadząca** (`06:08`): Może być tak, że jedno wysokopoziomowe wymaganie, że nie wiem, system coś tam umożliwia, zamieni się w ciąg historii pożytkownika. Tak może być.
- **Prowadzący / Prowadząca** (`06:17`): No i teraz czym są EPIKi? EPIKi są to elementy grupujące, to wymagania związane z jednofunkcjonalnością i te mechanizmy grupowania możecie sobie budować w różny sposób.
- **Prowadzący / Prowadząca** (`06:29`): Może to być wokół roli, czyli wokół aktora, kupujemy wszystkie pliki dla aktora, to może być wokół pewnej encji biznesowej,
- **Prowadzący / Prowadząca** (`06:36`): bo na przykład musimy zarządzać kontem i wszystkie rzeczy związane z zarządzaniem kontem jako domeny sobie kupujemy,
- **Prowadzący / Prowadząca** (`06:42`): albo to może być ruchowanie wokół procesów biznesowych lub ich fragmentów, na przykład, nie wiem, mamy planowanie urlopu,
- **Prowadzący / Prowadząca** (`06:49`): wszystko co się wiąże z planowaniem urlopu, albo na przykład z fragmentem tego planowania, mamy proces zakupowy i wszystko co się wiąże z płatnościami.
- **Prowadzący / Prowadząca** (`06:57`): Strategia grupowania należy do Was, czyli wy decydujecie jak chcecie to pogrupować.
- **Prowadzący / Prowadząca** (`07:02`): Dla mnie istotne jest, żeby ona była jednolita, tzn. albo idziemy NC-ami, domenami, procesami albo rolami.
- **Prowadzący / Prowadząca** (`07:11`): Tak, że raz tak, raz śmiało i w końcu nie wiadomo co Wam je pokierowało.
- **Prowadzący / Prowadząca** (`07:15`): I teraz mówię w ramach tego bieżącego etapu bierzecie sobie wizję, co tam system miał robić
- **Prowadzący / Prowadząca** (`07:23`): I próbujecie to co system ma robić przełożyć tam listę takich historii i mówię często wam będzie, że to wymaganie było na tyle ogólne, że tam będzie nam więcej historii potrzebne.
- **Prowadzący / Prowadząca** (`07:33`): Pamiętam, że taka historyjka musi wnosić jakąś wartość biznesową, czyli wnieść to uzasadnienie.
- **Prowadzący / Prowadząca** (`07:41`): I jeszcze jeżeli chodzi o ziarno. Firmy komponują, czy te historyjki powinny być tak małe albo tak duże, żeby zmieściły się w ramach jednej iteracji, jeżeli chodzi o implementację.
- **Prowadzący / Prowadząca** (`07:58`): Czyli nie może to być jakieś wymaganie, które jest bardzo złożone, no bo wtedy nie moglibyśmy zaimplementować tego w ramach jednej iteracji.

### Segment 3 `[08:05 - 09:41]`

- **Prowadzący / Prowadząca** (`08:05`): Zwykle zespoły przyjmują tygodniowe lub dwutygodniowe iteracje, więc z taką myślą nie może być więcej niż musimy w tym czasie móc to zaimplementować.
- **Prowadzący / Prowadząca** (`08:14`): Więc to jest taka jakby gdzie ustawić ten balans, bo ja mogę to wymaganie skierować bardzo dłużej i powiedzieć, że no właściwie cały system chce pod taką historyką być.
- **Prowadzący / Prowadząca** (`08:24`): Raczej te historyki, lepiej żeby były drobne. Na zasadzie, nie wiem, chcę moc zarządzać swoim profilem, ale na zasadzie, lepiej powiedzieć, chcę moc zmienić hasło, chcę moc zadać zdjęcie, chcę moc zmienić dane osobowe.
- **Prowadzący / Prowadząca** (`08:38`): Czyli drobniejsze rzeczy niż takie bardzo duże.
- **Prowadzący / Prowadząca** (`08:43`): Możecie sobie też w międzyczasie, oczekując na to, że podejdę i będę odprowadzać na Wasze pytania,
- **Prowadzący / Prowadząca** (`08:49`): poczytać sobie o tej technice dywnikowania wymagań, żeby też się oddać trochę więcej informacji.
- **Prowadzący / Prowadząca** (`08:55`): No i w zasadzie już w nowym dokumencie możecie się, po rozpoczynamy pracę nad szablonem drugim, możecie sobie już zacząć to wydawać.
- **Prowadzący / Prowadząca** (`09:03`): Czyli ten dokument, który teraz robiliśmy, on nie zawiera tego?
- **Prowadzący / Prowadząca** (`09:06`): Nie, nie. Ponieważ dotarliśmy do etapu pierwszego i formalnie dokument powinien być zamknięty, ja tylko odpowiadam na pytania,
- **Prowadzący / Prowadząca** (`09:14`): no to zaczynamy już mówić co jest w etapie drugim, natomiast ja troszeczkę pozwolę wam jeszcze jakby dokończyć pracę nad etapem pierwszym, odpowiadać na pytania,
- **Prowadzący / Prowadząca** (`09:24`): żebyście mogli spokojnie sobie wyczyścić ten dokument i w sobotę przesłać, najpóźniej w sobotę przesłać.
- **Prowadzący / Prowadząca** (`09:29`): Jasne.
- **Prowadzący / Prowadząca** (`09:30`): Wszystko jest czytelne?
- **Student** (`09:32`): Tak.
- **Student** (`09:33`): W takim razie możemy się zacząć odprawić.
