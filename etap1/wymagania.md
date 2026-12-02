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