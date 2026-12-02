---
aliases:
  - "po etap 2 poprawki diagramow"
  - "po konsultacja 25.11"
  - "po mapa nawigacji poprawki"
  - "po model informacyjny interfejs"
  - "recording_20261125_094352 transkrypcja"
title: "Transkrypcja: Etap II – poprawki diagramów aktywności, modelu informacyjnego i prototypów (PO)"
date: 2026-11-25
course: Projektowanie Oprogramowania
recording_file: "PO25.11-konsultacja-diagramy-i-prototypy.mp3"
duration: "05:16"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, etap2, diagramy-aktywnosci, model-informacyjny, mapa-nawigacji, prototypy, transkrypcja]
---

# Projektowanie Oprogramowania – Etap II: poprawki diagramów aktywności, modelu informacyjnego i prototypów

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `PO25.11-konsultacja-diagramy-i-prototypy.mp3` (w `00-Attachments/`)
> - **Długość nagrania**: 05:16 (316 s)
> - **Uczestnicy**: Prowadząca zajęcia PO oraz zespół studentów (konsultacja)
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Segmenty / słowa**: 59 / 545
> - **Aktywność mowy (VAD)**: 179.7 s (56.7% w 23 segmentach)
> - **Czas transkrypcji**: 25.3 s (12.5× realtime)
> - **Metoda**: FFmpeg denoise (`afftdn` + `dynaudnorm`) + Silero VAD + Whisper MLX
> - **Uwaga**: diarization Whispera jest zawodna (większość kwestii oznaczono jako „Rozmówca 1”); role prowadząca/studenci odtworzono z kontekstu.

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

> [!NOTE] Kontekst
> Konsultacja etapu II nad konkretnymi artefaktami zespołu: **diagramami aktywności**, **modelem informacyjnym**, **mapą nawigacji** i **prototypami interfejsu**. Prowadząca zaakceptowała kierunek, ale wskazała konkretne poprawki.

### 1. Diagramy aktywności — do poprawy albo zmiana reprezentacji

- Jeden z diagramów został uznany za **nieczytelny / niezrozumiały** — prowadząca nie potrafiła odtworzyć intencji zapisu; zespół przyznał, że diagram jest **do poprawy**.
- Jeśli rysowanie diagramów aktywności sprawia problem, prowadząca **sugeruje przejście na notację tekstową**:
  - na platformie jest **gotowy przykład**,
  - jest **niewiele mniej punktowana**,
  - a **czasochłonność tworzenia jest nieporównywalnie niższa**.
- Wniosek: **rozważyć zmianę reprezentacji**, zamiast walczyć z diagramem.

### 2. Model informacyjny — reguła spójności z interfejsem

- Do modelu informacyjnego trzeba dodać **rzeczy widoczne na interfejsie**.
- Można **dołożyć klasy, których wcześniej nie było** — np. związane z **autentykacją użytkownika** — oraz brakujące atrybuty (przykład z zajęć: **status/kryterium**, którego wcześniej nie było).
- **Reguła obowiązkowa:** wszystko, co jest na interfejsie, **musi** być w modelu — relacja idzie w tę stronę.
- **Reguła miękka:** jeśli coś jest w modelu, a nie jest użyte na interfejsie, to nie jest traktowane jako błąd, **o ile da się wskazać przypadek użycia**, do którego element należy. Elementy bez pokrycia **uzupełnić lub usunąć**.

### 3. Mapa nawigacji — brakuje powrotów i podpisów

- Mapa nawigacyjna **może być w takiej formie**, ale pokazuje **tylko wejścia** — brakuje **możliwości powrotu**.
- Prowadząca zapytała wprost: co powoduje przejście w drugą stronę, jak wrócić do okna głównego po „zaplątaniu się” w podstronach.
- **Wymagania:**
  - **wszystkie przejścia w obie strony** (zgodnie z logiką nawigacji),
  - **podpisy przy wszystkich ekranach i przejściach**, żeby było wiadomo, gdzie się jest.

### 4. Prototypy interfejsu — akceptowalne, ale trzeba je opisać

- Prototypy w formie tekstowej / layoutu **są akceptowalne** — widać rozkład elementów.
- Pokazane są **dwa główne wątki dla członka zespołu** (np. „Moje zespoły”, „Pliki”, harmonogram, termin prezentacji, zespół alfa z danymi) — to wystarcza formalnie.
- **Warunek:** każdy ekran prototypu musi być **podpisany**, aby dało się go zlokalizować na mapie nawigacji.

> [!TIP] Checklist poprawek zespołu
> - [ ] Poprawić lub zastąpić diagram aktywności formą tekstową.
> - [ ] Dodać do modelu informacyjnego klasy/atrybuty widoczne na interfejsie (np. autentykacja).
> - [ ] Usunąć z modelu elementy bez pokrycia w interfejsie i bez przypisanego use case'u.
> - [ ] Uzupełnić mapę nawigacji o powroty i podpisy wszystkich ekranów.
> - [ ] Podpisać każdy prototyp nazwą ekranu z mapy nawigacji.

---

## 🎧 Zapis rozmowy

### `[00:00 – 05:00]`

- **Prowadząca** (`01:43`): Dzień dobry.
- **Student** (`02:11`): Mamy kilka pytań, bo to są nasze diagramy aktywności. I czy to jest ok?
- **Prowadząca** (`02:19`): To? Nie, na 100%.
- **Student** (`02:21`): Dlatego się pytam, co to jest.
- **Prowadząca** (`02:21`): Ok, nie rozpoznaję.
- **Prowadząca** (`02:24`): Ok, koledzy mają dobre diagramy aktywności.
- **Prowadząca** (`02:28`): Ok, super. To sobie zobaczymy.
- **Prowadząca** (`02:30`): Ale to wygląda chyba trochę jak...
- **Prowadząca** (`02:33`): Nie, nie wiem, co to jest. Naprawdę.
- **Prowadząca** (`02:36`): Nie wiem, jaka była intencja za tym.
- **Student** (`02:38`): My się wtedy spóźniliśmy na to zajęcie i po pytaniu kolegów, co dokładnie tam trzeba było zrobić, to nie uzyskaliśmy [odpowiedzi].
- **Prowadząca** (`02:45`): Tak, no dobrze. Ale to rozumiem w takim razie, że to jest do poprawy.
- **Student** (`02:48`): Tak, to jest do poprawy.
- **Prowadząca** (`02:48`): Jeżeli dokładnie nie wiecie, jak to rysować, bo to jest naprawdę rozwiązanie, które wymaga pewnej wiedzy...
- **Prowadząca** (`02:58`): Jeżeli byście z tym mieli problem, to sugeruję przejście na notację tekstową, gdzie macie przykład, która jest niewiele tańsza, a czasochłonność jej tworzenia jest niewspółmiernie niższa.
- **Student** (`03:08`): Ok, dobra.
- **Prowadząca** (`03:09`): Więc ok, rozważcie ewentualnie zmianę reprezentacji.
- **Prowadząca** (`03:11`): Dobrze, to nieważne. I w takim razie mam jeszcze pytanie do tego modelu informacyjnego.
- **Prowadząca** (`03:15`): Tutaj tak naprawdę, z tego, co zrozumieliśmy, trzeba dodać tylko te rzeczy, które są na interfejsie.
- **Student** (`03:20`): Na interfejsie, ok.
- **Prowadząca** (`03:20`): I tam Pani już coś mówiła o klasach rozważanych wtedy — o tym, że możecie dołożyć klasy, których nie było wcześniej, na przykład związane z autentykacją użytkownika.
- **Prowadząca** (`03:30`): Mieliśmy na przykład tutaj status kryterium — na przykład nie było tego wcześniej.
- **Prowadząca** (`03:32`): Ale tutaj zwróćcie uwagę, że wszystko, co teraz tutaj jest, gdzieś powinno być wykorzystane na interfejsie. Czyli jeżeli coś nie jest wykorzystane, to uzupełnijcie.
- **Prowadząca** (`03:45`): Jak wiadomo — jak się domyśla, który to będzie use case do niego — to możecie zostawić. Ja nie potraktuję tego jako błąd.
- **Prowadząca** (`03:56`): Natomiast wszystko, co jest na interfejsie, musi być tu. W tę stronę musi to zachodzić.
- **Student** (`04:02`): Dobra, okej.
- **Prowadząca** (`04:02`): I dobra, to w takim razie jeszcze tego drugiego.
- **Prowadząca** (`04:06`): To jest mapa nawigacyjna, tak?
- **Student** (`04:08`): Tak. I to jest okej? Coś takiego?
- **Prowadząca** (`04:10`): Tak może być, tylko że widzę tylko wejścia, nie widzę możliwości powrotów.
- **Prowadząca** (`04:14`): Widzę tutaj przejście dwukierunkowe, a co spowoduje zapis w drugą stronę?
- **Prowadząca** (`04:20`): Jak ja przejdę stąd tutaj?
- **Student** (`04:22`): Okej.
- **Prowadząca** (`04:23`): A jak już się tutaj zaplączę, to jak mam wrócić do okna głównego?
- **Prowadząca** (`04:27`): Czyli wszystkie [ekrany] mają mieć swoje podpisy i wszystkie mają mieć obie strony [przejścia].
- **Prowadząca** (`04:33`): Zgodnie z waszą logiką nawigacji, natomiast OK.
- **Prowadząca** (`04:37`): I czy te interfejsy — one prototypowo mogą...
- **Prowadząca** (`04:40`): Czy to jest wyrażająca ilość informacji na interfejsach?
- **Prowadząca** (`04:42`): Mamy dwa wątki główne dla członka zespołu.
- **Prowadząca** (`04:44`): Zobaczy się, OK.
- **Prowadząca** (`04:45`): Znaczy tekstowy, jeden może być — no layout jest, tak?
- **Prowadząca** (`04:48`): „Moje zespoły”, „Pliki”, harmonogram, termin prezentacji, zespół alfa — mam dane.
- **Prowadząca** (`04:53`): Formalnie może być.
- **Prowadząca** (`04:55`): I tutaj jeszcze mamy te alternatywy, na przykład, że właśnie mamy informacje.
- **Prowadząca** (`04:58`): Tak, tylko proszę, żebyście podpisali te prototypy, tak żebym ja widziała, gdzie jestem w tej mapie.

### `[05:00 – 05:16]`

- **Student** (`05:03`): Okej, dobra.
- **Prowadząca** (`05:04`): Także to jest akceptowalne, no bo to okej. Widzę rozkład elementów.
- **Prowadząca** (`05:08`): Dobra, super. To wszystko w takim razie. Dziękujemy bardzo.
- **Prowadząca** (`05:11`): [Kwestia niezrozumiała w nagraniu — dotyczyła diagramów i kolorów do wyboru.]
- **Prowadząca** (`05:13`): Dzięki.
