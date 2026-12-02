---
aliases:
  - "PO-etap2-uc-aktorzy-i-role-transkrypcja"
  - "PO-uc-aktorzy-i-role transkrypcja"
  - "transkrypcja PO-uc-aktorzy-i-role"
  - "po aktorzy i role"
  - "aktorzy i role use case"
  - "role w diagramie przypadkow uzycia"
title: "Transkrypcja i Wytyczne: Etap II – Aktorzy i Role w Diagramie Przypadków Użycia (PO)"
date: 2026-11-04
course: Projektowanie Oprogramowania
recording_file: "PO-uc-aktorzy-i-role.m4a"
duration: "01:18"
quality: "Denoised + VAD + Whisper Large-v3 (MLX)"
tags: [uniwersytet, po, zpi, use-cases, aktorzy, role, transkrypcja, etap2]
---

# Projektowanie Oprogramowania – Aktorzy i Role w Diagramie Przypadków Użycia (Etap II)

> [!INFO] Metadane nagrania
> - **Plik źródłowy**: `PO-uc-aktorzy-i-role.m4a`
> - **Długość nagrania**: 01:18 (78 s)
> - **Uczestnicy**: Prowadząca zajęcia PO oraz Student
> - **Przedmiot**: Projektowanie Oprogramowania (Politechnika Wrocławska)
> - **Model**: `mlx-community/whisper-large-v3-mlx` (język `pl`)
> - **Segmenty / słowa**: 15 / 171
> - **Aktywność mowy (VAD)**: 66.0 s (84.3% w 19 segmentach)
> - **Czas transkrypcji**: 6.6 s (11.8× realtime)
> - **Metoda**: FFmpeg denoise (`afftdn` + `dynaudnorm`) + Silero VAD + Whisper MLX

---

## 📌 Podsumowanie Wykonawcze i Kluczowe Wytyczne (Cheat Sheet)

### Szybka ściągawka (Quick Reference)

| Zagadnienie | Wskazówki i reguły (Prowadząca) |
| :--- | :--- |
| **Aktor czy rola?** | Na diagramie UC dopuszczalne są **dwie strategie**: (1) modelować **wyłącznie role** (np. *Oceniający*, *Oceniany*, *Zespół*), (2) zachować **aktorów** i wskazać, w jakiej roli występują przy danym przypadku użycia. |
| **Role zamiast aktorów** | Gdy rezygnujesz z aktorów, **nazwy aktorów stają się nazwami ról**. Diagram opisuje wtedy funkcje przypisane do ról, a nie do konkretnych osób czy systemów. |
| **Jeden aktor w kilku rolach** | Ten sam aktor może przy różnych przypadkach użycia występować w różnych rolach — „w tym stoi w roli pierwszej, a w tamtym w roli drugiej”. |
| **Role współdzielone** | Rola może być **współdzielona przez wszystkich** — np. *Niezalogowany użytkownik* jako rola dostępna dla każdego, bez rozbijania jej na osobnych aktorów. |
| **Pułapka: „wszyscy pod logowanie”** | Jeśli modelujesz tylko role bez hierarchii, pojawia się pokusa podpięcia **wszystkich ról do przypadku *Logowanie***. To jest błędne — łamie semantykę UML (patrz niżej). |
| **Dziedziczenie ról** | Rozwiązanie: wprowadzić **rolę bazową** (np. *Zalogowany uczestnik*) i **generalizację/dziedziczenie** ról szczegółowych (*Oceniający*, *Zespół*, …). Przypadek *Logowanie* podpina się do roli bazowej, a nie do każdej roli osobno. |
| **Konsekwencja hierarchii** | Przy takiej hierarchii **wszyscy są zalogowanymi uczestnikami**, a role szczegółowe dziedziczą po roli bazowej. |

### Kluczowe Zasady z Konsultacji

1. **Dwie równoważne strategie modelowania ról**
   - **Wariant A — tylko role**: zastępujesz aktorów rolami (*Oceniający*, *Oceniany* itd.).
   - **Wariant B — aktorzy + role**: zostawiasz aktorów i przy przypisaniu do przypadku użycia wskazujesz, w jakiej roli dany aktor występuje.
   - Wybrany wariant stosuj konsekwentnie w całym diagramie.

2. **Rola niezalogowanego użytkownika jako współdzielona rola bazowa**
   - Zamiast tworzyć osobne byty dla każdej niezalogowanej osoby, definiujesz **jedną rolę współdzieloną przez wszystkich** (np. *Niezalogowany użytkownik*).

3. **Hierarchia ról zamiast wielu asocjacji do jednego przypadku**
   - Rola bazowa (*Zalogowany uczestnik*) + dziedziczenie ról pochodnych (*Oceniający*, *Zespół*, …).
   - Przypadek *Logowanie* łączy się z rolą bazową / niezalogowanym użytkownikiem, a **nie** osobnymi asocjacjami z każdą rolą.
   - Zapobiega to błędowi semantycznemu UML, w którym wielu aktorów podpiętych do jednego przypadku oznacza ich **jednoczesny, fizyczny udział** w operacji.

4. **Spójność z wytycznymi dla diagramu UC**
   - Zasady te uzupełniają ogólne reguły modelowania przypadków użycia — zobacz [[PO-etap2-usecase-diagram-transkrypcja]].

> [!NOTE] Jakość transkrypcji
> Nagranie jest krótkie (78 s) i miejscami zaszumione, dlatego w zapisie występują przekłamania ASR (np. „ujazdów”, „diagram blasku”). Powyższa ściągawka odtwarza intencję wypowiedzi, a nie dosłowny tekst.

---

## 🎧 Zapis rozmowy

- **Prowadzący / Prowadząca** (`00:00`): ...tylko role, albo przy aktorach też się mogą pojawić role, bo to jest tak jakby diagram blasku.
- **Prowadzący / Prowadząca** (`00:06`): Czyli...
- **Prowadzący / Prowadząca** (`00:08`): Jeśli żadne z tych ujazdów jest prawidłowy, czyli jeżeli mam tutaj jednego aktora, który jest przy tej torbie,
- **Prowadzący / Prowadząca** (`00:14`): to ja mogę powiedzieć, że w tym stoi w roli jeden, a w tym stoi w roli dwa.
- **Prowadzący / Prowadząca** (`00:19`): Czyli mam dwie opcje.
- **Prowadzący / Prowadząca** (`00:23`): Mogą w ogóle przejść tylko na rolę, oceniający, oceniany, cokolwiek.
- **Prowadzący / Prowadząca** (`00:30`): Albo jeżeli potrzebuje podkreślić, że ten jeden aktor.
- **Prowadzący / Prowadząca** (`00:34`): Ale jak chcemy tylko na rolach, to wtedy po prostu ci aktorzy, zamiast aktorów są role?
- **Prowadzący / Prowadząca** (`00:38`): Znacie, aktorzy, ich nazwy są rolami.
- **Prowadzący / Prowadząca** (`00:42`): No to wtedy mamy ten problem, że podpinamy wszystkich do logowania.
- **Prowadzący / Prowadząca** (`00:47`): No to jest taki niezalogowany będzie, jako rola współdzielona przez wszystkich.
- **Student** (`00:53`): Tak. I wtedy wylogowanie to jest zalogowane, tak? I po prostu wtedy możemy, to już nie trzeba się trzymać tej...
- **Prowadzący / Prowadząca** (`00:59`): Tak, tylko że później trzeba mieć dziedziczenie między aktorami, także ten zalogowany to i teraz oceniający, nie wiem, zespół, cokolwiek, cokolwiek.
- **Prowadzący / Prowadząca** (`01:09`): I wszyscy są wtedy zalogowanymi uczestnikami, okej. Dobra. Dzięki.
- **Student** (`01:17`): Dziękuję.
