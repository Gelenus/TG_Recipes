from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

from src.app.db.repo import FavoriteRepo
from src.app.keyboards.recipe_actions import get_favorite_item_actions, get_rating_actions
from src.app.services.mealdb_client import MealDBClient

router = Router()


async def _send_favorites_list(
    target_message: Message,
    favorite_repo: FavoriteRepo,
    telegram_id: int,
    header: str = "Твои избранные рецепты",
) -> None:
    favorites = favorite_repo.get_favorites(telegram_id)
    if not favorites:
        await target_message.answer("У тебя пока нет избранных рецептов.")
        return

    await target_message.answer(f"{header}: {len(favorites)}")
    for item in favorites[:20]:
        rating = int(item.get("rating", 0))
        stars = "⭐" * rating if rating > 0 else "Без оценки"
        youtube = (item.get("meal_youtube") or "").strip()
        video_line = f"\nВидео: {youtube}" if youtube else ""
        text = (
            f"📌 {item['meal_name']}\n"
            f"Рейтинг: {stars}\n"
            f"ID: {item['meal_id']}"
            f"{video_line}"
        )
        if item.get("meal_thumb"):
            await target_message.answer_photo(
                photo=item["meal_thumb"],
                caption=text,
                reply_markup=get_favorite_item_actions(item["meal_id"]),
            )
        else:
            await target_message.answer(text, reply_markup=get_favorite_item_actions(item["meal_id"]))


@router.callback_query(F.data.startswith("fav:add:"))
async def add_to_favorites(
    callback: CallbackQuery,
    favorite_repo: FavoriteRepo,
    mealdb_client: MealDBClient,
) -> None:
    if not callback.from_user or not callback.data:
        return

    meal_id = callback.data.split(":")[-1]
    meal = await mealdb_client.lookup_meal(meal_id)
    if not meal:
        await callback.answer("Не удалось получить рецепт.", show_alert=True)
        return

    inserted = favorite_repo.add_favorite(
        telegram_id=callback.from_user.id,
        meal_id=meal_id,
        meal_name=meal.get("strMeal", "Без названия"),
        meal_thumb=meal.get("strMealThumb"),
        meal_youtube=meal.get("strYoutube"),
    )
    await callback.answer("Сохранено в избранное." if inserted else "Уже в избранном.")
    await callback.message.answer(
        "Выбери рейтинг для этого рецепта (1-5):",
        reply_markup=get_rating_actions(meal_id),
    )


@router.callback_query(F.data.startswith("fav:rate:"))
async def rate_favorite(callback: CallbackQuery, favorite_repo: FavoriteRepo) -> None:
    if not callback.from_user or not callback.data:
        return

    parts = callback.data.split(":")
    if len(parts) != 4:
        await callback.answer("Некорректные данные.", show_alert=True)
        return

    _, _, meal_id, rating_raw = parts
    try:
        rating = int(rating_raw)
    except ValueError:
        await callback.answer("Некорректный рейтинг.", show_alert=True)
        return

    if rating < 1 or rating > 5:
        await callback.answer("Рейтинг должен быть от 1 до 5.", show_alert=True)
        return

    updated = favorite_repo.set_rating(callback.from_user.id, meal_id, rating)
    if not updated:
        await callback.answer("Сначала добавь рецепт в избранное.", show_alert=True)
        return

    await callback.answer(f"Оценка сохранена: {rating}⭐")


@router.callback_query(F.data.startswith("fav:del:"))
async def delete_favorite(callback: CallbackQuery, favorite_repo: FavoriteRepo) -> None:
    if not callback.from_user or not callback.data:
        return

    meal_id = callback.data.split(":")[-1]
    deleted = favorite_repo.delete_favorite(callback.from_user.id, meal_id)
    if not deleted:
        await callback.answer("Рецепт уже удален или не найден.", show_alert=True)
        return

    await callback.answer("Удалено из избранного.")
    if callback.message:
        await callback.message.edit_reply_markup(reply_markup=None)
        await _send_favorites_list(
            target_message=callback.message,
            favorite_repo=favorite_repo,
            telegram_id=callback.from_user.id,
            header="Актуальный список избранного",
        )


@router.message(F.text == "Мои рецепты")
async def show_favorites(message: Message, favorite_repo: FavoriteRepo) -> None:
    if not message.from_user:
        return

    await _send_favorites_list(
        target_message=message,
        favorite_repo=favorite_repo,
        telegram_id=message.from_user.id,
    )
