from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.app.keyboards.recipe_actions import get_recipe_actions
from src.app.services.mealdb_client import MealDBClient
from src.app.services.recipe_mapper import recipe_caption
from src.app.states.search_state import SearchRecipeState

router = Router()
mealdb_client = MealDBClient()


@router.message(F.text == "Поиск рецептов")
async def ask_search_query(message: Message, state: FSMContext) -> None:
    await state.set_state(SearchRecipeState.waiting_query)
    await message.answer("Введи название блюда для поиска:")


@router.message(SearchRecipeState.waiting_query)
async def run_search(message: Message, state: FSMContext) -> None:
    query = (message.text or "").strip()
    if not query:
        await message.answer("Введите непустой запрос.")
        return

    meals = await mealdb_client.search_meals(query)
    if not meals:
        await message.answer("Ничего не найдено. Попробуй другой запрос.")
        return

    await message.answer(f"Найдено рецептов: {len(meals)}. Показываю первые 5.")
    for meal in meals[:5]:
        meal_id = str(meal.get("idMeal", ""))
        thumb = meal.get("strMealThumb")
        caption = recipe_caption(meal)
        kb = get_recipe_actions(meal_id)

        if thumb:
            await message.answer_photo(photo=thumb, caption=caption, reply_markup=kb)
        else:
            await message.answer(caption, reply_markup=kb)

    await state.clear()
