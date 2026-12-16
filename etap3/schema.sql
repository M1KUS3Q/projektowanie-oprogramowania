-- ============================================================================
-- ZPI-Hub – schemat bazy danych (Etap III)
-- Dialekt: SQLite 3
-- Uwagi:
--   * SQLite nie ma natywnych typów DATE/TIME/BOOLEAN/DECIMAL – przyjęto
--     konwencje: daty i godziny jako TEXT (ISO-8601), boolean jako INTEGER
--     0/1 z ograniczeniem CHECK, wartości dziesiętne jako NUMERIC.
--   * Klucze obce wymagają PRAGMA foreign_keys = ON (per połączenie).
-- ============================================================================

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- ---------------------------------------------------------------------------
-- Słowniki i użytkownicy
-- ---------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS UZYTKOWNIK (
    id_uzytkownika  INTEGER PRIMARY KEY AUTOINCREMENT,
    imie            TEXT    NOT NULL,
    nazwisko        TEXT    NOT NULL,
    email           TEXT    NOT NULL UNIQUE,
    czy_aktywowany  INTEGER NOT NULL DEFAULT 0 CHECK (czy_aktywowany IN (0, 1))
);

CREATE TABLE IF NOT EXISTS ROLA (
    id_roli     INTEGER PRIMARY KEY AUTOINCREMENT,
    nazwa_roli  TEXT    NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS STATUS_EDYCJI (
    id_statusu  INTEGER PRIMARY KEY AUTOINCREMENT,
    nazwa       TEXT    NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS STATUS_KRYTERIUM (
    id_statusu  INTEGER PRIMARY KEY AUTOINCREMENT,
    nazwa       TEXT    NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS STATUS_PROBLEMU (
    id_statusu  INTEGER PRIMARY KEY AUTOINCREMENT,
    nazwa       TEXT    NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS TYP_MATERIALU (
    id_typu  INTEGER PRIMARY KEY AUTOINCREMENT,
    nazwa    TEXT    NOT NULL UNIQUE
);

-- ---------------------------------------------------------------------------
-- Wydarzenie, edycje, terminy, rada naukowa
-- ---------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS WYDARZENIE (
    id_wydarzenia  INTEGER PRIMARY KEY AUTOINCREMENT,
    nazwa          TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS EDYCJA (
    id_edycji             INTEGER PRIMARY KEY AUTOINCREMENT,
    wydarzenie_id         INTEGER NOT NULL REFERENCES WYDARZENIE (id_wydarzenia),
    status_edycji_id      INTEGER NOT NULL REFERENCES STATUS_EDYCJI (id_statusu),
    rok_akademicki        TEXT,
    data_rozpoczecia      TEXT, -- DATE (ISO-8601: YYYY-MM-DD)
    data_zakonczenia      TEXT, -- DATE (ISO-8601: YYYY-MM-DD)
    CHECK (data_rozpoczecia IS NULL OR data_zakonczenia IS NULL
           OR data_rozpoczecia <= data_zakonczenia)
);

CREATE TABLE IF NOT EXISTS TERMIN_PREZENTACJI (
    id_terminu  INTEGER PRIMARY KEY AUTOINCREMENT,
    edycja_id   INTEGER NOT NULL REFERENCES EDYCJA (id_edycji),
    data        TEXT, -- DATE
    godzina     TEXT  -- TIME (HH:MM)
);

CREATE TABLE IF NOT EXISTS RADA_NAUKOWA (
    id_rady         INTEGER PRIMARY KEY AUTOINCREMENT,
    uzytkownik_id   INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    edycja_id       INTEGER NOT NULL UNIQUE REFERENCES EDYCJA (id_edycji)
);

CREATE TABLE IF NOT EXISTS RADA_RECENZENT (
    rada_id         INTEGER NOT NULL REFERENCES RADA_NAUKOWA (id_rady),
    uzytkownik_id   INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    PRIMARY KEY (rada_id, uzytkownik_id)
);

CREATE TABLE IF NOT EXISTS ZESPOL_OCENIAJACY (
    id_zespolu_oceniajacego  INTEGER PRIMARY KEY AUTOINCREMENT,
    rada_id                  INTEGER NOT NULL REFERENCES RADA_NAUKOWA (id_rady)
);

CREATE TABLE IF NOT EXISTS ZESPOL_OCENIAJACY_RECENZENT (
    zespol_oceniajacy_id  INTEGER NOT NULL REFERENCES ZESPOL_OCENIAJACY (id_zespolu_oceniajacego),
    uzytkownik_id         INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    PRIMARY KEY (zespol_oceniajacy_id, uzytkownik_id)
);

-- ---------------------------------------------------------------------------
-- Zespoły i projekty
-- ---------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS ZESPOL_PROJEKTOWY (
    id_zespolu             INTEGER PRIMARY KEY AUTOINCREMENT,
    edycja_id              INTEGER NOT NULL REFERENCES EDYCJA (id_edycji),
    termin_prezentacji_id  INTEGER REFERENCES TERMIN_PREZENTACJI (id_terminu),
    uzytkownik_id          INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    nazwa                  TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS PROJEKT (
    id_projektu              INTEGER PRIMARY KEY AUTOINCREMENT,
    zespol_id                INTEGER NOT NULL UNIQUE REFERENCES ZESPOL_PROJEKTOWY (id_zespolu),
    zespol_oceniajacy_id     INTEGER REFERENCES ZESPOL_OCENIAJACY (id_zespolu_oceniajacego),
    tytul                    TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS ZESPOL_STUDENT (
    zespol_id       INTEGER NOT NULL REFERENCES ZESPOL_PROJEKTOWY (id_zespolu),
    uzytkownik_id   INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    PRIMARY KEY (zespol_id, uzytkownik_id)
);

CREATE TABLE IF NOT EXISTS ROLA_UZYTKOWNIKA (
    edycja_id       INTEGER NOT NULL REFERENCES EDYCJA (id_edycji),
    uzytkownik_id   INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    rola_id         INTEGER NOT NULL REFERENCES ROLA (id_roli),
    PRIMARY KEY (edycja_id, uzytkownik_id, rola_id)
);

-- ---------------------------------------------------------------------------
-- Zgody i pliki
-- ---------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS ZGODA (
    id_zgody        INTEGER PRIMARY KEY AUTOINCREMENT,
    uzytkownik_id   INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    projekt_id      INTEGER NOT NULL REFERENCES PROJEKT (id_projektu),
    wyrazona        INTEGER NOT NULL DEFAULT 0 CHECK (wyrazona IN (0, 1)),
    data_wyrazenia  TEXT, -- DATE
    UNIQUE (uzytkownik_id, projekt_id)
);

CREATE TABLE IF NOT EXISTS PRACA (
    id_pracy       INTEGER PRIMARY KEY AUTOINCREMENT,
    projekt_id     INTEGER NOT NULL UNIQUE REFERENCES PROJEKT (id_projektu),
    nazwa_pliku    TEXT    NOT NULL,
    data_uploadu   TEXT    NOT NULL -- DATE
);

CREATE TABLE IF NOT EXISTS MATERIAL_POMOCNICZY (
    id_materialu      INTEGER PRIMARY KEY AUTOINCREMENT,
    projekt_id        INTEGER NOT NULL REFERENCES PROJEKT (id_projektu),
    typ_materialu_id  INTEGER NOT NULL REFERENCES TYP_MATERIALU (id_typu),
    nazwa_pliku       TEXT    NOT NULL,
    data_uploadu      TEXT    NOT NULL, -- DATE
    -- najwyżej jeden materiał danego typu na projekt
    UNIQUE (projekt_id, typ_materialu_id)
);

-- ---------------------------------------------------------------------------
-- Kryteria i oceny
-- ---------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS KRYTERIUM_OCENIANIA (
    id_kryterium          INTEGER PRIMARY KEY AUTOINCREMENT,
    rada_id               INTEGER NOT NULL REFERENCES RADA_NAUKOWA (id_rady),
    status_kryterium_id   INTEGER NOT NULL REFERENCES STATUS_KRYTERIUM (id_statusu),
    nazwa                 TEXT    NOT NULL,
    opis                  TEXT,
    waga                  NUMERIC NOT NULL CHECK (waga >= 0)
);

CREATE TABLE IF NOT EXISTS OCENA_CZASTKOWA (
    id_oceny_czastkowej  INTEGER PRIMARY KEY AUTOINCREMENT,
    uzytkownik_id        INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    projekt_id           INTEGER NOT NULL REFERENCES PROJEKT (id_projektu),
    kryterium_id         INTEGER NOT NULL REFERENCES KRYTERIUM_OCENIANIA (id_kryterium),
    wartosc              NUMERIC NOT NULL,
    data_wystawienia     TEXT    NOT NULL, -- DATE
    komentarz            TEXT,
    -- jedna ocena cząstkowa na parę (recenzent, projekt, kryterium)
    UNIQUE (uzytkownik_id, projekt_id, kryterium_id)
);

CREATE TABLE IF NOT EXISTS OCENA_FINALNA (
    id_oceny_finalnej   INTEGER PRIMARY KEY AUTOINCREMENT,
    projekt_id          INTEGER NOT NULL UNIQUE REFERENCES PROJEKT (id_projektu),
    rada_naukowa_id     INTEGER NOT NULL REFERENCES RADA_NAUKOWA (id_rady),
    wartosc             NUMERIC NOT NULL,
    data_wyznaczenia    TEXT    NOT NULL, -- DATE
    zatwierdzona        INTEGER NOT NULL DEFAULT 0 CHECK (zatwierdzona IN (0, 1))
);

-- ---------------------------------------------------------------------------
-- Problemy organizacyjne
-- ---------------------------------------------------------------------------

CREATE TABLE IF NOT EXISTS PROBLEM_ORGANIZACYJNY (
    id_problemu         INTEGER PRIMARY KEY AUTOINCREMENT,
    edycja_id           INTEGER NOT NULL REFERENCES EDYCJA (id_edycji),
    uzytkownik_id       INTEGER NOT NULL REFERENCES UZYTKOWNIK (id_uzytkownika),
    status_problemu_id  INTEGER NOT NULL REFERENCES STATUS_PROBLEMU (id_statusu),
    opis                TEXT    NOT NULL,
    data_zgloszenia     TEXT    NOT NULL -- DATE
);

-- ---------------------------------------------------------------------------
-- Indeksy na kluczach obcych (przyspieszają złączenia i kaskadowe sprawdzenia)
-- ---------------------------------------------------------------------------

CREATE INDEX IF NOT EXISTS idx_edycja_wydarzenie          ON EDYCJA (wydarzenie_id);
CREATE INDEX IF NOT EXISTS idx_edycja_status             ON EDYCJA (status_edycji_id);
CREATE INDEX IF NOT EXISTS idx_termin_edycja             ON TERMIN_PREZENTACJI (edycja_id);
CREATE INDEX IF NOT EXISTS idx_zespol_edycja             ON ZESPOL_PROJEKTOWY (edycja_id);
CREATE INDEX IF NOT EXISTS idx_zespol_termin             ON ZESPOL_PROJEKTOWY (termin_prezentacji_id);
CREATE INDEX IF NOT EXISTS idx_zespol_promotor           ON ZESPOL_PROJEKTOWY (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_projekt_zespol_oceniajacy ON PROJEKT (zespol_oceniajacy_id);
CREATE INDEX IF NOT EXISTS idx_zespol_student_uzytkownik ON ZESPOL_STUDENT (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_rola_uzytkownika_user     ON ROLA_UZYTKOWNIKA (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_rola_uzytkownika_rola     ON ROLA_UZYTKOWNIKA (rola_id);
CREATE INDEX IF NOT EXISTS idx_rada_przewodniczacy       ON RADA_NAUKOWA (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_rada_recenzent_user       ON RADA_RECENZENT (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_zespol_oceniajacy_rada    ON ZESPOL_OCENIAJACY (rada_id);
CREATE INDEX IF NOT EXISTS idx_zo_recenzent_user         ON ZESPOL_OCENIAJACY_RECENZENT (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_zgoda_projekt             ON ZGODA (projekt_id);
CREATE INDEX IF NOT EXISTS idx_material_projekt          ON MATERIAL_POMOCNICZY (projekt_id);
CREATE INDEX IF NOT EXISTS idx_material_typ              ON MATERIAL_POMOCNICZY (typ_materialu_id);
CREATE INDEX IF NOT EXISTS idx_kryterium_rada            ON KRYTERIUM_OCENIANIA (rada_id);
CREATE INDEX IF NOT EXISTS idx_kryterium_status          ON KRYTERIUM_OCENIANIA (status_kryterium_id);
CREATE INDEX IF NOT EXISTS idx_ocena_czastkowa_projekt   ON OCENA_CZASTKOWA (projekt_id);
CREATE INDEX IF NOT EXISTS idx_ocena_czastkowa_kryterium ON OCENA_CZASTKOWA (kryterium_id);
CREATE INDEX IF NOT EXISTS idx_ocena_finalna_rada        ON OCENA_FINALNA (rada_naukowa_id);
CREATE INDEX IF NOT EXISTS idx_problem_edycja            ON PROBLEM_ORGANIZACYJNY (edycja_id);
CREATE INDEX IF NOT EXISTS idx_problem_uzytkownik        ON PROBLEM_ORGANIZACYJNY (uzytkownik_id);
CREATE INDEX IF NOT EXISTS idx_problem_status            ON PROBLEM_ORGANIZACYJNY (status_problemu_id);

COMMIT;
