from pathlib import Path
import sqlite3

from src.app.db.models import FAVORITES_TABLE_SQL, USERS_TABLE_SQL


def init_db(db_path: str) -> None:
    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute(USERS_TABLE_SQL)
        conn.execute(FAVORITES_TABLE_SQL)
        _migrate_favorites_rating(conn)
        _migrate_favorites_meal_youtube(conn)
        conn.commit()


def get_connection(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def _migrate_favorites_rating(conn: sqlite3.Connection) -> None:
    columns = conn.execute("PRAGMA table_info(favorites);").fetchall()
    column_names = {col[1] for col in columns}
    if "rating" not in column_names:
        conn.execute(
            "ALTER TABLE favorites ADD COLUMN rating INTEGER NOT NULL DEFAULT 0 CHECK (rating BETWEEN 0 AND 5);"
        )


def _migrate_favorites_meal_youtube(conn: sqlite3.Connection) -> None:
    columns = conn.execute("PRAGMA table_info(favorites);").fetchall()
    column_names = {col[1] for col in columns}
    if "meal_youtube" not in column_names:
        conn.execute("ALTER TABLE favorites ADD COLUMN meal_youtube TEXT;")
