from src.app.db.database import get_connection


class FavoriteRepo:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    def ensure_user(self, telegram_id: int) -> int:
        with get_connection(self.db_path) as conn:
            conn.execute(
                "INSERT OR IGNORE INTO users (telegram_id) VALUES (?);",
                (telegram_id,),
            )
            row = conn.execute(
                "SELECT id FROM users WHERE telegram_id = ?;",
                (telegram_id,),
            ).fetchone()
            return int(row["id"])

    def add_favorite(
        self,
        telegram_id: int,
        meal_id: str,
        meal_name: str,
        meal_thumb: str | None,
        meal_youtube: str | None,
    ) -> bool:
        user_id = self.ensure_user(telegram_id)
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(
                """
                INSERT OR IGNORE INTO favorites (user_id, meal_id, meal_name, meal_thumb, meal_youtube)
                VALUES (?, ?, ?, ?, ?);
                """,
                (user_id, meal_id, meal_name, meal_thumb, meal_youtube),
            )
            return cursor.rowcount > 0

    def get_favorites(self, telegram_id: int) -> list[dict]:
        user_id = self.ensure_user(telegram_id)
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                """
                SELECT meal_id, meal_name, meal_thumb, meal_youtube, rating, created_at
                FROM favorites
                WHERE user_id = ?
                ORDER BY rating DESC, created_at DESC;
                """,
                (user_id,),
            ).fetchall()
            return [dict(row) for row in rows]

    def set_rating(self, telegram_id: int, meal_id: str, rating: int) -> bool:
        user_id = self.ensure_user(telegram_id)
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(
                """
                UPDATE favorites
                SET rating = ?
                WHERE user_id = ? AND meal_id = ?;
                """,
                (rating, user_id, meal_id),
            )
            return cursor.rowcount > 0

    def delete_favorite(self, telegram_id: int, meal_id: str) -> bool:
        user_id = self.ensure_user(telegram_id)
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(
                """
                DELETE FROM favorites
                WHERE user_id = ? AND meal_id = ?;
                """,
                (user_id, meal_id),
            )
            return cursor.rowcount > 0
