from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_recipe_actions(meal_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📌 В избранное", callback_data=f"fav:add:{meal_id}")]
        ]
    )


def get_rating_actions(meal_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="1⭐", callback_data=f"fav:rate:{meal_id}:1"),
                InlineKeyboardButton(text="2⭐", callback_data=f"fav:rate:{meal_id}:2"),
                InlineKeyboardButton(text="3⭐", callback_data=f"fav:rate:{meal_id}:3"),
                InlineKeyboardButton(text="4⭐", callback_data=f"fav:rate:{meal_id}:4"),
                InlineKeyboardButton(text="5⭐", callback_data=f"fav:rate:{meal_id}:5"),
            ]
        ]
    )


def get_favorite_item_actions(meal_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🗑 Удалить из избранного", callback_data=f"fav:del:{meal_id}")]
        ]
    )
