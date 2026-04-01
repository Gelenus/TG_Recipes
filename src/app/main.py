import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from src.app.config import load_settings
from src.app.db.database import init_db
from src.app.db.repo import FavoriteRepo
from src.app.handlers.favorites import router as favorites_router
from src.app.handlers.search import mealdb_client, router as search_router
from src.app.handlers.start import router as start_router


async def main() -> None:
    settings = load_settings()
    init_db(settings.db_path)

    logging.basicConfig(level=logging.INFO)

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    dp["favorite_repo"] = FavoriteRepo(settings.db_path)
    dp["mealdb_client"] = mealdb_client

    dp.include_router(start_router)
    dp.include_router(search_router)
    dp.include_router(favorites_router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
