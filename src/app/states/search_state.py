from aiogram.fsm.state import State, StatesGroup


class SearchRecipeState(StatesGroup):
    waiting_query = State()
