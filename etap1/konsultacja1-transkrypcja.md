---
aliases: [po konsultacje role transkrypcja, po mikolaj transkrypcja, po kompletnosc cech, po konsultacje mikolaj]
title: "Transkrypcja i Wytyczne: Konsultacje – Role, Strzałki, Enumy & Kompletność Cech (PO)"
date: 2026-10-29
course: Projektowanie Oprogramowania
recording_file: "Po Mikolaj.m4a"
duration: "05:12"
quality: "Denoised + VAD + Whisper Large-v3 (MLX) [Naprawiony nagłówek MP4]"
tags: [uniwersytet, po, zpi, model-domenowy, reguly-biznesowe, konsultacje, transkrypcja]
---

# Projektowanie Oprogramowania – Konsultacje: Ścisłe Reguły, Notacja Diagramu & Kompletność Cech

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `Po Mikolaj.m4a` (w `00-Attachments/`)
> - **Długość nagrania**: 5 minut 12 sekund (312 s)
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Mikołaj / Zespół projektowy
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Aktywność mowy (VAD)**: 291.8 s (95.9% całości w 31 segmentach)
> - **Metoda**: Rekonstrukcja ramek AAC mdat + ADTS + Denoise (FFmpeg `afftdn` + `dynaudnorm`) + Silero VAD + Whisper Large-v3 (MLX)

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

### Szybka ściągawka (Quick Reference)

| Obszar                                                   | Kluczowe Wytyczne Prowadzącej                                                                                                                                                                                                                                                                                     |
| :------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Ścisła nawigacja po modelu**                           | 🔒 *„Diagram wiąże nam ręce”*. Prowadząca **bezwzględnie wymaga**, by reguły biznesowe wędrowały wyłącznie po istniejących na diagramie klasach, rolach i czasownikach. Brak ścisłego odwzorowania ścieżek traktowany jest jako reguła nieprzetłumaczona na język inżynierski.                                    |
| **Kategoryzacja reguł**                                  | ⚠️ **Minus 1 punkt za brak kategoryzacji reguł biznesowych!** Reguły muszą być przyporządkowane do kategorii z wykładu (np. ograniczenia struktury, ograniczenia zachowania/stanu, wyliczenia, wnioski).                                                                                                          |
| **Specjalizacja ról na diagramie**                       | Jeśli na diagramie wyodrębniono podklasę/rolę (np. `Promotor`), w regule piszemy wprost: **„Promotor nie może być recenzentem...”** (zamiast redundancji: *„Pracownik będący promotorem...”*).                                                                                                                    |
| **Asocjacje: Brak strzałek nawigowalności**              | ❌ **Błąd notacji**: Nie umieszczać strzałek na końcach asocjacji (asocjacji skierowanych). Na etapie modelu domenowego relacje mają oba końce otwarte! Strzałeczka przy etykiecie relacji służy wyłącznie do wskazania **kierunku czytania czasownika**.                                                          |
| **Typy wyliczeniowe (`enum`)**                           | Typy wyliczeniowe (np. `StatusEdycji`) mogą po prostu znajdować się na diagramie jako zdefiniowane bloki. **Nie łączymy ich liniami zależności (`<<use>>` / asocjacjami) z klasami**, ponieważ jest to zbędna redundancja zaciemniająca diagram.                                                                  |
| **Typy atrybutów technicznych**                          | Na poziomie modelu pojęciowego nie definiujemy typów prostych (np. `DateTime`). Typy techniczne pojawią się dopiero w modelu formalnym/implementacyjnym.                                                                                                                                                          |
| **Test Kompletności 1. stopnia (Klucz do weryfikacji!)** | Metoda sprawdzania, czy zestaw cech systemu jest kompletny: <br>➡️ **Bierzemy model i sprawdzamy, czy dla każdego elementu (klasy) oraz każdego związku (relacji) istnieje cecha w systemie, która pozwala ten element utworzyć i ten związek utworzyć/przypisać.** Jeśli tak – specyfikacja cech jest kompletna. |

---

## 🎧 Zapis Rozmowy

### Segment 1 `[00:00 - 04:00]`

- **Student** (`00:00`): Dzień dobry.
- **Prowadzący / Prowadząca** (`00:04`): Dzień dobry.
- **Student** (`00:06`): Podsłyszałam tutaj u kolegów, oni mieli podobne pytanie.
- **Student** (`00:09`): Czy w regułach biznesowych musimy określić te same ścieżki, które znajdują się w modelu?
- **Prowadzący / Prowadząca** (`00:15`): Tak. I tylko nie musicie, znaczy musicie, bo inaczej ja uznam, że reguła jest źle napisana.
- **Prowadzący / Prowadząca** (`00:18`): Nie została przetłumaczona z języka politycznego na ten taki informatyczny.
- **Prowadzący / Prowadząca** (`00:24`): Pracownik, zobaczmy, będący promotorem.
- **Prowadzący / Prowadząca** (`00:27`): Pracownik jest tutaj.
- **Prowadzący / Prowadząca** (`00:29`): Czyli wystarczy promotor, nie musimy pisać, bo macie osobną klasę, która opiekuje się zespołem.
- **Prowadzący / Prowadząca** (`00:36`): Dobrze.
- **Prowadzący / Prowadząca** (`00:37`): Tylko właśnie to jest połączone?
- **Prowadzący / Prowadząca** (`00:38`): Nie może być recenzentem.
- **Prowadzący / Prowadząca** (`00:39`): Pracownik nie może być recenzentem, dlatego jest recenzent.
- **Prowadzący / Prowadząca** (`00:41`): A, dobra, okej.
- **Prowadzący / Prowadząca** (`00:45`): Wydaje mi się, że aż niepotrzebnie, tak?
- **Prowadzący / Prowadząca** (`00:48`): Bo tutaj wystarczy, że...
- **Student** (`00:51`): Okej.
- **Student** (`00:52`): A, bo wchodzicie, dobra.
- **Student** (`00:53`): Bo tu jest...
- **Student** (`00:54`): On rozumiem, może być pełen zbieru.
- **Student** (`00:56`): Oboma.
- **Student** (`00:57`): Dobra.
- **Student** (`00:57`): Nie może być recenzentem, którego zawiera zespół oceniający.
- **Student** (`01:03`): Gdzie jest on tutaj, że zawiera?
- **Student** (`01:06`): On jest tutaj.
- **Student** (`01:09`): Faktycznie tutaj jest zawiera.
- **Student** (`01:11`): Zawiera, dobra.
- **Student** (`01:14`): Który ocenia projekt?
- **Student** (`01:16`): Projekt jest tutaj.
- **Student** (`01:18`): Gdzie ocenia? Dobrze.
- **Student** (`01:20`): Ok, jest dobrze.
- **Prowadzący / Prowadząca** (`01:22`): Czyli to jest tak właśnie, że nawigujemy tylko po tym, co ten diagram, on nam wiąże ręce.
- **Prowadzący / Prowadząca** (`01:26`): Super, dobra.
- **Prowadzący / Prowadząca** (`01:27`): Dobrze, jakiś przykład innej, tylko że tak, jeszcze jedna rzecz. Dajcie kategorię reguł biznesowych, jak nie wiecie jakie są, to poszukajcie, bo za to jest minus jeden punkt, za brak kategoryzacji.
- **Student** (`01:39`): Okej.
- **Student** (`01:39`): Przewodniczący, dobra, to jakieś inne.
- **Student** (`01:41`): To jest cały czas w związku z rolami, jakiś inny typ reguły?
- **Student** (`01:48`): Mamy ten na przykład, tą czwartą, albo...
- **Prowadzący / Prowadząca** (`01:51`): Edycja może mieć status zakończona tylko wtedy gdy ocena finalna dotyczy każdego projektu realizowanego w ramach projektu.
- **Prowadzący / Prowadząca** (`02:15`): Branym akcesu połuprojektowego uczestniczącego.
- **Prowadzący / Prowadząca** (`02:19`): Ok, tą edycją.
- **Prowadzący / Prowadząca** (`02:20`): Czyli rozumiem, że tu zmieniamy status, jeżeli wszyscy dostaną ocenę?
- **Prowadzący / Prowadząca** (`02:23`): Że może być zmienione tylko wtedy.
- **Prowadzący / Prowadząca** (`02:25`): Tak, dobra, ok, jest dobrze.
- **Prowadzący / Prowadząca** (`02:27`): Super, dziękuję.
- **Prowadzący / Prowadząca** (`02:28`): Czy jakieś inne pytania?
- **Prowadzący / Prowadząca** (`02:28`): Tak, jeszcze mamy dwa. To twoje?
- **Prowadzący / Prowadząca** (`02:31`): To pierwsze tutaj było, czy takie coś może być w ogóle?
- **Prowadzący / Prowadząca** (`02:34`): Tak, jak najbardziej.
- **Prowadzący / Prowadząca** (`02:35`): I to wtedy już jest regułą biznesową sama w sobie,
- **Prowadzący / Prowadząca** (`02:38`): które tutaj już zanotujemy.
- **Prowadzący / Prowadząca** (`02:39`): Super.
- **Prowadzący / Prowadząca** (`02:40`): Tylko jeszcze mam jedną uwagę, bo przejmacie asociacje skierowane.
- **Prowadzący / Prowadząca** (`02:43`): Na tym etapie się też strzałki. Normalnie się na tym etapie tego nie umieszcza.
- **Prowadzący / Prowadząca** (`02:48`): Zwykłe końce są z obu stron otwarte.
- **Prowadzący / Prowadząca** (`02:51`): Czyli możemy po prostu usunąć te strzałki?
- **Prowadzący / Prowadząca** (`02:53`): A wtedy te czasowniki nie są odmierowe?
- **Prowadzący / Prowadząca** (`02:57`): Nie, bo mam strzałkę czytania.
- **Prowadzący / Prowadząca** (`03:01`): Tylko, że powiem tak, jak narysowaliśmy, bo to formalnie
- **Prowadzący / Prowadząca** (`03:05`): w Wiro Paradigmie on to kładzie.
- **Prowadzący / Prowadząca** (`03:07`): Ale to powiem tak, domyślę się może tak.
- **Prowadzący / Prowadząca** (`03:11`): Tak, bo on to u was poziomo, on to kładzie i wtedy ja widzę, ta strzałeczka wskazuje kierunek czytania, ale powiem w domyśle się.
- **Prowadzący / Prowadząca** (`03:20`): Okej, dobrze, dziękujemy.
- **Prowadzący / Prowadząca** (`03:21`): Jak jest jeszcze?
- **Prowadzący / Prowadząca** (`03:23`): Coś jeszcze chyba miałeś, nie?
- **Prowadzący / Prowadząca** (`03:24`): To, co z Trzosią rozmawialiście.
- **Prowadzący / Prowadząca** (`03:26`): Ale to nie, to nas nie interesuje, bo to oni.
- **Prowadzący / Prowadząca** (`03:28`): Okej, dobrze, tak, czy na razie...
- **Prowadzący / Prowadząca** (`03:29`): I tutaj te rzeczy w stylu właśnie, że status edycji na przykład jest...
- **Prowadzący / Prowadząca** (`03:32`): Enumem.
- **Prowadzący / Prowadząca** (`03:33`): Tak, ten enumem i ten enum jest tutaj zdefiniowany, to jest okej.
- **Prowadzący / Prowadząca** (`03:37`): I tak samo tutaj na przykład...
- **Prowadzący / Prowadząca** (`03:38`): Jak mogę coś podkazać, nie musicie tego wiązać aż tak, bo to jest dla mnie redundancja.
- **Prowadzący / Prowadząca** (`03:45`): Tak, bo jest tutaj wskazane, więc mogą sobie te numy wisieć.
- **Prowadzący / Prowadząca** (`03:49`): Dobra, czyli bez niczego, bez żadnego połączenia.
- **Prowadzący / Prowadząca** (`03:50`): No i tak, potrzebna by to była wtedy taka zależność, kiedy nie miałabym tego typu.
- **Prowadzący / Prowadząca** (`03:57`): Jasne, jasne.
- **Prowadzący / Prowadząca** (`03:58`): Tak, a co to?
- **Prowadzący / Prowadząca** (`03:58`): I jeszcze, jak mamy tą datę rozpoczęcia do tego zakończenia,

### Segment 2 `[04:01 - 05:12]`

- **Prowadzący / Prowadząca** (`04:01`): jeżeli możemy zrobić taką operację, że data jest tutaj,
- **Prowadzący / Prowadząca** (`04:04`): ona jest pomiędzy datą rozpoczęcia i datą zakończenia,
- **Prowadzący / Prowadząca** (`04:06`): nie musimy tutaj dodawać żadnych typów w stylu, że to jest...
- **Prowadzący / Prowadząca** (`04:08`): Na tym etapie, jak będziemy przechodzić do modelu formalnego później, to już tak.
- **Prowadzący / Prowadząca** (`04:13`): Wtedy jak będziemy to robić, to już was zdali, to typy zwiecie.
- **Prowadzący / Prowadząca** (`04:15`): I jeszcze przypomniało mi się, że zaznawialiśmy się, czy te nasze cechy są wystarczające.
- **Prowadzący / Prowadząca** (`04:22`): Na ciebie i tak.
- **Prowadzący / Prowadząca** (`04:24`): Sprawdzenie kompletności.
- **Prowadzący / Prowadząca** (`04:26`): Macie ten model i teraz sprawdzacie, czy jest cecha, która pozwoli każdy z tych elementów utworzyć i każdy związek utworzyć.
- **Prowadzący / Prowadząca** (`04:34`): I to jest sprawdzenie pierwszej kompletności.
- **Prowadzący / Prowadząca** (`04:37`): Czyli na przykład wezmę sobie, czy mam coś, co mi da pracowników i ich rolę.
- **Prowadzący / Prowadząca** (`04:43`): Czy mam coś, co mi zdefiniuje tą część, czyli ustali mi radę naukową recenzentów.
- **Prowadzący / Prowadząca** (`04:51`): Czy mam coś, co mi przypisze do projektu. I jak odpowiedź brzmi tak, to znaczy, że kompletnie.
- **Prowadzący / Prowadząca** (`04:57`): Ok, dobra, dziękujemy.
- **Student** (`04:59`): Dziękuję.
