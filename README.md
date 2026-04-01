# TG Recipes Bot (minimal)

Минимальный каркас Telegram-бота на `aiogram`:

- `/start` показывает две кнопки: `Поиск рецептов`, `Мои рецепты`
- поиск идет через TheMealDB API
- рецепт можно сохранить в избранное
- избранные рецепты хранятся в SQLite

## Запуск

1. Установить зависимости:

```bash
pip install -r requirements.txt
```

2. Проверить `.env`:

```env
BOT_TOKEN=your_token
DB_PATH=data/bot.db
```

3. Запустить бота:

```bash
python -m src.app.main
```
