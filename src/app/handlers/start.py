from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from src.app.keyboards.main_menu import get_main_menu

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Привет! Выбери действие:",
        reply_markup=get_main_menu(),
    )
