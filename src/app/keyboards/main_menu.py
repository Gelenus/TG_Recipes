from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def get_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Поиск рецептов")],
            [KeyboardButton(text="Мои рецепты")],
        ],
        resize_keyboard=True,
    )
