---
aliases:
  - "po etap 2 oddanie"
  - "po etap 3 i 4 polaczone"
  - "po organizacja etapow"
  - "po architektura wysokiego poziomu"
  - "recording_20261125_092251 transkrypcja"
title: "Transkrypcja: Etap II – organizacja oddania i połączenie etapów III i IV (PO)"
date: 2026-11-25
course: Projektowanie Oprogramowania
recording_file: "PO25.11-etapy-3-4-organizacja.mp3"
duration: "02:59"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, etap2, etap3, etap4, organizacja, transkrypcja]
---

# Projektowanie Oprogramowania – Etap II: organizacja oddania i połączenie etapów III i IV

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `PO25.11-etapy-3-4-organizacja.mp3` (w `00-Attachments/`)
> - **Długość nagrania**: 02:59 (179 s)
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Studenci
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Segmenty / słowa**: 30 / 382
> - **Aktywność mowy (VAD)**: 145.0 s (80.7% w 51 segmentach)
> - **Czas transkrypcji**: 13.0 s (13.8× realtime)
> - **Metoda**: FFmpeg denoise (`afftdn` + `dynaudnorm`) + Silero VAD + Whisper MLX
> - **Uwaga**: transkrypcja mocno zniekształcona przez Whisper; treść uporządkowano na podstawie kontekstu, ale datę deadline'u trzeba potwierdzić na platformie.

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

> [!NOTE] Kontekst
> Krótkie ogłoszenie organizacyjne na początku zajęć projektowych: etap III i IV zostają **połączone w jeden etap**, a oddanie etapu II wyznaczono na **noc z soboty na niedzielę**.

### 1. Etap III + IV = jeden etap

- Etap III i etap IV są **łączone w jeden etap** i oddawane **razem na końcu semestru**.
- Dzisiejsze zajęcia nie przechodzą od razu do kolejnych etapów — etap III/IV startuje później.

### 2. Dlaczego dokumentacja projektowa jest przesunięta

- Etap III dotyczy **projektowania oprogramowania**: podejmowane są tam decyzje obowiązujące na etapie implementacji.
- Część zespołów dopiero uczy się technologii, w których powstanie produkt — dlatego **modele rysowane bez znajomości technologii często rozjeżdżają się z późniejszym kodem** i wymagają powrotu oraz poprawek.
- Aby uniknąć **redokumentacji** tego, co już zaimplementowano, prowadząca chce zobaczyć dokumentację **po powstaniu kodu** — wtedy łatwiej ocenić, czy diagramy i modele są spójne z implementacją.

### 3. Co przygotować na etap III/IV

- Na najbliższy etap wystarczy **architektura wysokiego poziomu**.
- Trzeba podjąć decyzję, **ile różnych modułów / projektów / aplikacji** wchodzi w skład rozwiązania.
- Szczegółowa dokumentacja tych rozwiązań może powstać dopiero razem z kodem.

### 4. Oddanie etapu II

- Etap II ma pojawić się na platformie **w nocy z soboty na niedzielę**.
- **Jedna osoba z zespołu** zbiera wszystkie dokumenty i wysyła je **jako jeden PDF** w imieniu zespołu.
- Zadanie z formalnym deadline'em ma zostać przygotowane i opublikowane przez prowadzącą.

> [!WARNING] Data deadline'u
> W nagraniu pada „deadline północ, niedzielę, czyli 24 sobota”, co jest przekłamaniem Whispera (24.11.2026 to wtorek). Najbliższa sobota/niedziela to **28/29.11.2026** — ostateczną datę potwierdź na platformie.

### 5. Do zapamiętania

> Etapy III i IV oddajemy razem na koniec semestru; teraz tylko architektura wysokiego poziomu (liczba modułów). Etap II: jeden PDF od zespołu, noc sob./niedz.

---

## 🎧 Zapis rozmowy

- **Prowadząca** (`00:00`): Ja powiem trochę inaczej, dlatego że nie będę odprowadzać Was od razu w kolejne etapy.
- **Prowadząca** (`00:05`): Możemy sobie to spokojnie odłożyć na kolejne zajęcia, dlatego że połączymy etap trzeci i czwarty w jeden etap.
- **Prowadząca** (`00:14`): To troszkę wytłumaczę dlaczego — kiedy będziecie oddawać, to dwa w jednym na końcu semestru.
- **Prowadząca** (`00:18`): Dlatego że etap trzeci jest poświęcony projektowaniu oprogramowania.
- **Prowadząca** (`00:23`): Trzeba tam podejmować decyzje, które będą obowiązywać na etapie implementacji.
- **Prowadząca** (`00:29`): I teraz niektórzy z Was się uczą technologii, które będą wytwarzać ten produkt.
- **Prowadząca** (`00:35`): Stąd często to, co rysujecie, nie znając tej technologii, mija się bardzo z tym, co później zaimplementujecie — co wymaga później powrotu i poprawy modelu.
- **Prowadząca** (`00:47`): Żeby tylko uniknąć czegoś w rodzaju redokumentacji tego, co zostało zaimplementowane.
- **Prowadząca** (`00:55`): Zakładamy, że dokumentacja będzie miała dobre cechy jakościowe, czyli że dobrze zakonfirmujecie problem na jakiejś części.
- **Prowadząca** (`01:05`): W tej części będzie widać spójność.
- **Prowadząca** (`01:07`): Czyli odkładamy moment pokazania dokumentacji projektowej w zasadzie do czasu, kiedy sobie zaimplementujecie już rzeczy i udokumentujecie.
- **Prowadząca** (`01:18`): A ja będę wtedy mogła łatwiej ocenić, czy to, co zrobiliście, jest spójne, czy wasze obrazki i modele są spójne z waszym kodem.
- **Prowadząca** (`01:27`): Bo jak mi pokazujecie same obrazki, a ja nie znam technologii, to mogę tylko powiedzieć, że nie wiem, czy to tak będzie zaimplementowane.
- **Prowadząca** (`01:36`): Także taka jest moja pierwsza decyzja. Jedyną rzeczą, o której chciałabym, żebyście pomyśleli w następnym etapie, jest architektura wysokiego poziomu.
- **Prowadząca** (`01:52`): Czyli trzeba podjąć decyzję, ile różnych projektów musicie mieć w swoim rozwiązaniu — i tylko tyle.
- **Prowadząca** (`01:59`): Natomiast sama dokumentacja tych rozwiązań może być odsunięta do czasu, kiedy powstanie kod.
- **Prowadząca** (`02:06`): Stąd dzisiaj będę tylko odpowiadać na pytania związane z etapem drugim.
- **Prowadząca** (`02:12`): I ustawimy, że ten etap drugi w nocy z soboty na niedzielę ma się pojawić na portalach.
- **Prowadząca** (`02:20`): Gdyby udało się pozbierać wszystkie dokumenty przez jedną osobę i wysłać jako jeden dokument, byłoby super, bo będzie to o wiele łatwiejsze.
- **Prowadząca** (`02:28`): Czyli z zespołu jedna osoba jest delegowana, żeby wysłać w imieniu zespołu PDF-a. Czy macie jakieś pytania organizacyjne?
- **Studenci** (`02:36`): Na razie nie.
- **Prowadząca** (`02:36`): Dobrze, to ja przygotuję zadanie, żeby można już było z tym deadline'em — północ, niedziela (w nagraniu zniekształcone „24 sobota”).
- **Prowadząca** (`02:48`): I będę tutaj odpowiadać na pytania — jeżeli jakiekolwiek macie, to dajcie znać.
