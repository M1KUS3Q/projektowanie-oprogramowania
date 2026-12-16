# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Seed the ZPI-Hub SQLite database with sample data.

Usage:
    uv run etap3/seeder.py
    uv run etap3/seeder.py path/to/database.db

The script is idempotent: it clears all tables, then inserts fresh data that
respects the constraints from schema.sql, erd.md and diagram-klas.md. Only the
Python standard library is required, so no external dependencies are declared.
"""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = SCRIPT_DIR / "database.db"
SCHEMA_PATH = SCRIPT_DIR / "schema.sql"

# Reverse dependency order, used to clear the database safely.
TABLES = [
    "PROBLEM_ORGANIZACYJNY",
    "OCENA_FINALNA",
    "OCENA_CZASTKOWA",
    "KRYTERIUM_OCENIANIA",
    "MATERIAL_POMOCNICZY",
    "PRACA",
    "ZGODA",
    "ROLA_UZYTKOWNIKA",
    "ZESPOL_STUDENT",
    "PROJEKT",
    "ZESPOL_OCENIAJACY_RECENZENT",
    "ZESPOL_OCENIAJACY",
    "RADA_RECENZENT",
    "RADA_NAUKOWA",
    "ZESPOL_PROJEKTOWY",
    "TERMIN_PREZENTACJI",
    "EDYCJA",
    "WYDARZENIE",
    "TYP_MATERIALU",
    "STATUS_PROBLEMU",
    "STATUS_KRYTERIUM",
    "STATUS_EDYCJI",
    "ROLA",
    "UZYTKOWNIK",
]


def insert_many(
    conn: sqlite3.Connection, table: str, columns: list[str], rows: list[tuple]
) -> None:
    placeholders = ", ".join("?" for _ in columns)
    col_list = ", ".join(columns)
    conn.executemany(
        f"INSERT INTO {table} ({col_list}) VALUES ({placeholders})", rows
    )


def seed(conn: sqlite3.Connection) -> None:
    with conn:
        # ── Słowniki ──────────────────────────────────────────────────────
        insert_many(conn, "ROLA", ["id_roli", "nazwa_roli"], [
            (1, "student"),
            (2, "promotor"),
            (3, "przewodniczący"),
            (4, "recenzent"),
        ])
        insert_many(conn, "STATUS_EDYCJI", ["id_statusu", "nazwa"], [
            (1, "planowana"),
            (2, "w toku"),
            (3, "zakończona"),
        ])
        insert_many(conn, "STATUS_KRYTERIUM", ["id_statusu", "nazwa"], [
            (1, "szkic"),
            (2, "aktywne"),
            (3, "archiwalne"),
        ])
        insert_many(conn, "STATUS_PROBLEMU", ["id_statusu", "nazwa"], [
            (1, "nowy"),
            (2, "w trakcie"),
            (3, "rozwiązany"),
        ])
        insert_many(conn, "TYP_MATERIALU", ["id_typu", "nazwa"], [
            (1, "fiszka"),
            (2, "prezentacja"),
            (3, "plakat"),
        ])

        # ── Użytkownicy ───────────────────────────────────────────────────
        insert_many(
            conn,
            "UZYTKOWNIK",
            ["id_uzytkownika", "imie", "nazwisko", "email", "czy_aktywowany"],
            [
                (1, "Anna", "Kowalska", "482913@student.pwr.edu.pl", 1),
                (2, "Piotr", "Nowak", "735102@student.pwr.edu.pl", 1),
                (3, "Maria", "Wiśniewska", "619284@student.pwr.edu.pl", 1),
                (4, "Jan", "Zieliński", "905371@student.pwr.edu.pl", 1),
                (5, "Katarzyna", "Lewandowska", "264859@student.pwr.edu.pl", 0),
                (6, "Tomasz", "Wójcik", "541728@student.pwr.edu.pl", 1),
                (7, "Michał", "Kamiński", "837460@student.pwr.edu.pl", 1),
                (8, "Agnieszka", "Szymańska", "192645@student.pwr.edu.pl", 1),
                (9, "Ewa", "Dąbrowska", "ewa.dabrowska@pwr.edu.pl", 1),
                (10, "Marek", "Jankowski", "marek.jankowski@pwr.edu.pl", 1),
                (11, "Zofia", "Mazur", "zofia.mazur@pwr.edu.pl", 1),
                (12, "Paweł", "Krawczyk", "pawel.krawczyk@pwr.edu.pl", 1),
                (13, "Barbara", "Piotrowska", "barbara.piotrowska@pwr.edu.pl", 1),
                (14, "Andrzej", "Grabowski", "andrzej.grabowski@pwr.edu.pl", 1),
                (15, "Julia", "Kaczmarek", "674038@student.pwr.edu.pl", 0),
            ],
        )

        # ── Wydarzenie i edycje ───────────────────────────────────────────
        insert_many(conn, "WYDARZENIE", ["id_wydarzenia", "nazwa"], [
            (1, "Przegląd Projektów ZPI-Hub"),
        ])
        insert_many(
            conn,
            "EDYCJA",
            [
                "id_edycji",
                "wydarzenie_id",
                "status_edycji_id",
                "rok_akademicki",
                "data_rozpoczecia",
                "data_zakonczenia",
            ],
            [
                (1, 1, 3, "2025/2026", "2025-10-01", "2026-06-30"),
                (2, 1, 2, "2026/2027", "2026-10-01", "2027-06-30"),
            ],
        )
        insert_many(
            conn,
            "TERMIN_PREZENTACJI",
            ["id_terminu", "edycja_id", "data", "godzina"],
            [
                (1, 1, "2026-01-15", "10:00"),
                (2, 1, "2026-01-16", "10:00"),
                (3, 2, "2026-12-03", "09:30"),
            ],
        )

        # ── Rady naukowe ──────────────────────────────────────────────────
        insert_many(
            conn,
            "RADA_NAUKOWA",
            ["id_rady", "uzytkownik_id", "edycja_id"],
            [(1, 9, 1), (2, 11, 2)],
        )
        insert_many(
            conn,
            "RADA_RECENZENT",
            ["rada_id", "uzytkownik_id"],
            [(1, 10), (1, 11), (1, 12), (2, 12), (2, 13), (2, 14)],
        )
        insert_many(
            conn,
            "ZESPOL_OCENIAJACY",
            ["id_zespolu_oceniajacego", "rada_id"],
            [(1, 1), (2, 2), (3, 2)],  # zespół 3 celowo bez recenzentów i projektów
        )
        insert_many(
            conn,
            "ZESPOL_OCENIAJACY_RECENZENT",
            ["zespol_oceniajacy_id", "uzytkownik_id"],
            [(1, 10), (1, 11), (2, 13), (2, 14)],
        )

        # ── Zespoły i projekty ────────────────────────────────────────────
        insert_many(
            conn,
            "ZESPOL_PROJEKTOWY",
            [
                "id_zespolu",
                "edycja_id",
                "termin_prezentacji_id",
                "uzytkownik_id",
                "nazwa",
            ],
            [
                (1, 1, 1, 10, "Zespół Alfa"),
                (2, 1, 2, 11, "Zespół Beta"),
                (3, 1, None, 10, "Zespół Gamma"),  # bez terminu i projektu
                (4, 2, 3, 9, "Zespół Delta"),
                (5, 2, None, 11, "Zespół Epsilon"),  # bez terminu i projektu
            ],
        )
        insert_many(
            conn,
            "ZESPOL_STUDENT",
            ["zespol_id", "uzytkownik_id"],
            [
                (1, 1), (1, 2),
                (2, 3), (2, 4),
                (3, 5),
                (4, 7), (4, 8),
                (5, 6),
            ],
        )
        insert_many(
            conn,
            "PROJEKT",
            ["id_projektu", "zespol_id", "zespol_oceniajacy_id", "tytul"],
            [
                (1, 1, 1, "System rezerwacji sal"),
                (2, 2, 1, "Aplikacja do zarządzania zadaniami"),
                (3, 4, 2, "Platforma do nauki zdalnej"),
            ],
        )

        # ── Role użytkowników w edycjach ──────────────────────────────────
        # każdy promotor/student/przewodniczący/recenzent ma odpowiednią rolę
        role_rows: list[tuple[int, int, int]] = []
        # Edycja 1
        for user_id in (1, 2, 3, 4, 5):
            role_rows.append((1, user_id, 1))  # student
        for user_id in (10, 11):
            role_rows.append((1, user_id, 2))  # promotor
        role_rows.append((1, 9, 3))  # przewodniczący
        for user_id in (10, 11, 12):
            role_rows.append((1, user_id, 4))  # recenzent
        # Edycja 2
        for user_id in (6, 7, 8, 15):
            role_rows.append((2, user_id, 1))  # student
        for user_id in (9, 11):
            role_rows.append((2, user_id, 2))  # promotor
        role_rows.append((2, 11, 3))  # przewodniczący
        for user_id in (12, 13, 14):
            role_rows.append((2, user_id, 4))  # recenzent
        insert_many(
            conn,
            "ROLA_UZYTKOWNIKA",
            ["edycja_id", "uzytkownik_id", "rola_id"],
            role_rows,
        )

        # ── Zgody, pliki ──────────────────────────────────────────────────
        insert_many(
            conn,
            "ZGODA",
            [
                "id_zgody",
                "uzytkownik_id",
                "projekt_id",
                "wyrazona",
                "data_wyrazenia",
            ],
            [
                (1, 1, 1, 1, "2025-11-05"),
                (2, 2, 1, 0, None),
                (3, 3, 2, 1, "2025-11-06"),
                (4, 4, 2, 1, "2025-11-07"),
                (5, 7, 3, 1, "2026-10-20"),
                (6, 8, 3, 0, None),
            ],
        )
        insert_many(
            conn,
            "PRACA",
            ["id_pracy", "projekt_id", "nazwa_pliku", "data_uploadu"],
            [(1, 1, "praca_zespol_alfa.pdf", "2026-01-10")],
        )
        insert_many(
            conn,
            "MATERIAL_POMOCNICZY",
            [
                "id_materialu",
                "projekt_id",
                "typ_materialu_id",
                "nazwa_pliku",
                "data_uploadu",
            ],
            [
                (1, 1, 1, "fiszka_alfa.pdf", "2025-12-01"),
                (2, 1, 2, "prezentacja_alfa.pdf", "2026-01-10"),
                (3, 2, 2, "prezentacja_beta.pdf", "2026-01-12"),
                (4, 3, 3, "plakat_delta.png", "2026-11-28"),
            ],
        )

        # ── Kryteria i oceny ──────────────────────────────────────────────
        insert_many(
            conn,
            "KRYTERIUM_OCENIANIA",
            [
                "id_kryterium",
                "rada_id",
                "status_kryterium_id",
                "nazwa",
                "opis",
                "waga",
            ],
            [
                (1, 1, 2, "Jakość kodu", "Czytelność, struktura i testy jednostkowe.", 0.4),
                (2, 1, 2, "Dokumentacja", "Kompletność dokumentacji technicznej i użytkownika.", 0.3),
                (3, 1, 2, "Prezentacja", "Przejrzystość i poprawność prezentacji projektu.", 0.3),
                (4, 2, 2, "Kompletność rozwiązania", "Stopień realizacji wymagań.", 0.5),
                (5, 2, 2, "Testy", "Pokrycie testami i jakość testów.", 0.5),
                (6, 2, 1, "Pomysłowość", "Oryginalność rozwiązania (jeszcze szkic).", 0.1),
            ],
        )
        insert_many(
            conn,
            "OCENA_CZASTKOWA",
            [
                "id_oceny_czastkowej",
                "uzytkownik_id",
                "projekt_id",
                "kryterium_id",
                "wartosc",
                "data_wystawienia",
                "komentarz",
            ],
            [
                # Zespół Alfa (projekt 1), recenzenci 10 i 11, kryteria 1-3
                (1, 10, 1, 1, 4.5, "2026-01-20", "Dobra organizacja kodu."),
                (2, 10, 1, 2, 4.0, "2026-01-20", "Dokumentacja kompletna."),
                (3, 10, 1, 3, 5.0, "2026-01-20", "Świetna prezentacja."),
                (4, 11, 1, 1, 4.0, "2026-01-21", "Kilka drobnych uwag."),
                (5, 11, 1, 2, 4.5, "2026-01-21", "Bardzo czytelna dokumentacja."),
                (6, 11, 1, 3, 4.5, "2026-01-21", "Płynne omówienie."),
                # Zespół Beta (projekt 2), recenzenci 10 i 11, kryteria 1-2
                (7, 10, 2, 1, 3.5, "2026-01-20", "Można uprościć część logiki."),
                (8, 10, 2, 2, 4.0, "2026-01-20", "Opis API wyczerpujący."),
                (9, 11, 2, 1, 4.0, "2026-01-21", "Dobre pokrycie testami."),
                (10, 11, 2, 2, 4.0, "2026-01-21", "Drobne braki w instrukcji."),
                # Zespół Delta (projekt 3), recenzenci 13 i 14, kryteria 4-5
                (11, 13, 3, 4, 4.0, "2026-12-05", "Większość wymagań zrealizowana."),
                (12, 13, 3, 5, 4.5, "2026-12-05", "Dobre testy jednostkowe."),
                (13, 14, 3, 4, 4.5, "2026-12-06", "Bardzo pełne rozwiązanie."),
                (14, 14, 3, 5, 4.0, "2026-12-06", "Brakuje kilku testów brzegowych."),
            ],
        )
        insert_many(
            conn,
            "OCENA_FINALNA",
            [
                "id_oceny_finalnej",
                "projekt_id",
                "rada_naukowa_id",
                "wartosc",
                "data_wyznaczenia",
                "zatwierdzona",
            ],
            [
                (1, 1, 1, 4.25, "2026-02-01", 1),
                (2, 2, 1, 3.75, "2026-02-05", 0),
                # projekt 3 celowo bez oceny finalnej (jeszcze w trakcie)
            ],
        )

        # ── Problemy organizacyjne ────────────────────────────────────────
        insert_many(
            conn,
            "PROBLEM_ORGANIZACYJNY",
            [
                "id_problemu",
                "edycja_id",
                "uzytkownik_id",
                "status_problemu_id",
                "opis",
                "data_zgloszenia",
            ],
            [
                (
                    1, 1, 1, 3,
                    "Brak dostępu do sali laboratoryjnej podczas prezentacji.",
                    "2025-11-20",
                ),
                (
                    2, 2, 7, 1,
                    "Termin prezentacji koliduje z egzaminem z innego przedmiotu.",
                    "2026-12-01",
                ),
            ],
        )


def verify(conn: sqlite3.Connection) -> None:
    """Check constraints from diagram-klas.md that the schema cannot express."""
    assert not conn.execute("PRAGMA foreign_key_check").fetchall(), "FK violation"

    checks: list[tuple[str, str]] = [
        (
            "termin prezentacji z tej samej edycji co zespół",
            """
            SELECT z.id_zespolu
            FROM ZESPOL_PROJEKTOWY z
            JOIN TERMIN_PREZENTACJI t ON t.id_terminu = z.termin_prezentacji_id
            WHERE z.edycja_id <> t.edycja_id
            """,
        ),
        (
            "student należy do najwyżej jednego zespołu w edycji",
            """
            SELECT z.edycja_id, s.uzytkownik_id
            FROM ZESPOL_STUDENT s
            JOIN ZESPOL_PROJEKTOWY z ON z.id_zespolu = s.zespol_id
            GROUP BY z.edycja_id, s.uzytkownik_id
            HAVING COUNT(*) > 1
            """,
        ),
        (
            "zespół ma co najmniej jednego studenta",
            """
            SELECT z.id_zespolu
            FROM ZESPOL_PROJEKTOWY z
            LEFT JOIN ZESPOL_STUDENT s ON s.zespol_id = z.id_zespolu
            WHERE s.uzytkownik_id IS NULL
            """,
        ),
        (
            "zgoda dotyczy studenta z zespołu realizującego projekt",
            """
            SELECT g.id_zgody
            FROM ZGODA g
            JOIN PROJEKT p ON p.id_projektu = g.projekt_id
            LEFT JOIN ZESPOL_STUDENT s
                ON s.zespol_id = p.zespol_id
               AND s.uzytkownik_id = g.uzytkownik_id
            WHERE s.uzytkownik_id IS NULL
            """,
        ),
        (
            "recenzenci zespołu oceniającego należą do recenzentów rady",
            """
            SELECT zor.zespol_oceniajacy_id, zor.uzytkownik_id
            FROM ZESPOL_OCENIAJACY_RECENZENT zor
            JOIN ZESPOL_OCENIAJACY zo
                ON zo.id_zespolu_oceniajacego = zor.zespol_oceniajacy_id
            LEFT JOIN RADA_RECENZENT rr
                ON rr.rada_id = zo.rada_id
               AND rr.uzytkownik_id = zor.uzytkownik_id
            WHERE rr.uzytkownik_id IS NULL
            """,
        ),
        (
            "zespół oceniający pochodzi z edycji projektu",
            """
            SELECT p.id_projektu
            FROM PROJEKT p
            JOIN ZESPOL_PROJEKTOWY z ON z.id_zespolu = p.zespol_id
            JOIN ZESPOL_OCENIAJACY zo
                ON zo.id_zespolu_oceniajacego = p.zespol_oceniajacy_id
            JOIN RADA_NAUKOWA r ON r.id_rady = zo.rada_id
            WHERE r.edycja_id <> z.edycja_id
            """,
        ),
        (
            "ocena cząstkowa: recenzent z zespołu oceniającego i kryterium z jego rady",
            """
            SELECT o.id_oceny_czastkowej
            FROM OCENA_CZASTKOWA o
            JOIN PROJEKT p ON p.id_projektu = o.projekt_id
            JOIN KRYTERIUM_OCENIANIA k ON k.id_kryterium = o.kryterium_id
            JOIN ZESPOL_OCENIAJACY zo
                ON zo.id_zespolu_oceniajacego = p.zespol_oceniajacy_id
            LEFT JOIN ZESPOL_OCENIAJACY_RECENZENT zr
                ON zr.zespol_oceniajacy_id = p.zespol_oceniajacy_id
               AND zr.uzytkownik_id = o.uzytkownik_id
            WHERE zr.uzytkownik_id IS NULL OR zo.rada_id <> k.rada_id
            """,
        ),
        (
            "ocena finalna z rady tej samej edycji co projekt",
            """
            SELECT of.id_oceny_finalnej
            FROM OCENA_FINALNA of
            JOIN PROJEKT p ON p.id_projektu = of.projekt_id
            JOIN ZESPOL_PROJEKTOWY z ON z.id_zespolu = p.zespol_id
            JOIN RADA_NAUKOWA r ON r.id_rady = of.rada_naukowa_id
            WHERE r.edycja_id <> z.edycja_id
            """,
        ),
        (
            "promotor ma rolę promotor w edycji",
            """
            SELECT z.id_zespolu
            FROM ZESPOL_PROJEKTOWY z
            JOIN ROLA r ON r.nazwa_roli = 'promotor'
            LEFT JOIN ROLA_UZYTKOWNIKA ru
                ON ru.edycja_id = z.edycja_id
               AND ru.uzytkownik_id = z.uzytkownik_id
               AND ru.rola_id = r.id_roli
            WHERE ru.uzytkownik_id IS NULL
            """,
        ),
        (
            "student ma rolę student w edycji",
            """
            SELECT s.zespol_id, s.uzytkownik_id
            FROM ZESPOL_STUDENT s
            JOIN ZESPOL_PROJEKTOWY z ON z.id_zespolu = s.zespol_id
            JOIN ROLA r ON r.nazwa_roli = 'student'
            LEFT JOIN ROLA_UZYTKOWNIKA ru
                ON ru.edycja_id = z.edycja_id
               AND ru.uzytkownik_id = s.uzytkownik_id
               AND ru.rola_id = r.id_roli
            WHERE ru.uzytkownik_id IS NULL
            """,
        ),
        (
            "przewodniczący rady ma rolę przewodniczący w edycji",
            """
            SELECT rn.id_rady
            FROM RADA_NAUKOWA rn
            JOIN ROLA r ON r.nazwa_roli = 'przewodniczący'
            LEFT JOIN ROLA_UZYTKOWNIKA ru
                ON ru.edycja_id = rn.edycja_id
               AND ru.uzytkownik_id = rn.uzytkownik_id
               AND ru.rola_id = r.id_roli
            WHERE ru.uzytkownik_id IS NULL
            """,
        ),
        (
            "recenzent rady ma rolę recenzent w edycji",
            """
            SELECT rr.rada_id, rr.uzytkownik_id
            FROM RADA_RECENZENT rr
            JOIN RADA_NAUKOWA rn ON rn.id_rady = rr.rada_id
            JOIN ROLA r ON r.nazwa_roli = 'recenzent'
            LEFT JOIN ROLA_UZYTKOWNIKA ru
                ON ru.edycja_id = rn.edycja_id
               AND ru.uzytkownik_id = rr.uzytkownik_id
               AND ru.rola_id = r.id_roli
            WHERE ru.uzytkownik_id IS NULL
            """,
        ),
        (
            "recenzent zespołu oceniającego ma rolę recenzent w edycji",
            """
            SELECT zor.zespol_oceniajacy_id, zor.uzytkownik_id
            FROM ZESPOL_OCENIAJACY_RECENZENT zor
            JOIN ZESPOL_OCENIAJACY zo
                ON zo.id_zespolu_oceniajacego = zor.zespol_oceniajacy_id
            JOIN RADA_NAUKOWA rn ON rn.id_rady = zo.rada_id
            JOIN ROLA r ON r.nazwa_roli = 'recenzent'
            LEFT JOIN ROLA_UZYTKOWNIKA ru
                ON ru.edycja_id = rn.edycja_id
               AND ru.uzytkownik_id = zor.uzytkownik_id
               AND ru.rola_id = r.id_roli
            WHERE ru.uzytkownik_id IS NULL
            """,
        ),
    ]

    for label, sql in checks:
        violations = conn.execute(sql).fetchall()
        assert not violations, f"Constraint violated ({label}): {violations}"


def main() -> None:
    db_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_DB_PATH

    conn = sqlite3.connect(db_path)
    try:
        # Recreate the schema every run so the database always matches schema.sql.
        conn.execute("PRAGMA foreign_keys = OFF")
        with conn:
            for table in TABLES:
                conn.execute(f"DROP TABLE IF EXISTS {table}")
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.execute("PRAGMA foreign_keys = ON")

        seed(conn)
        verify(conn)

        counts = {
            table: conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            for table in reversed(TABLES)
        }
    finally:
        conn.close()

    print(f"Seeded {db_path}")
    for table, count in counts.items():
        print(f"  {table:<30} {count}")


if __name__ == "__main__":
    main()
