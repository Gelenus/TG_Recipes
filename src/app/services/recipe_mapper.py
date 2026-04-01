from typing import Any


def recipe_caption(meal: dict[str, Any]) -> str:
    name = meal.get("strMeal", "Без названия")
    category = meal.get("strCategory") or "Не указана"
    area = meal.get("strArea") or "Не указано"
    instructions = (meal.get("strInstructions") or "").strip().replace("\r", "")
    short_instructions = instructions[:500] + ("..." if len(instructions) > 500 else "")
    youtube = (meal.get("strYoutube") or "").strip()
    video_line = f"\n\nВидео: {youtube}" if youtube else ""

    return (
        f"<b>{name}</b>\n"
        f"Категория: {category}\n"
        f"Кухня: {area}\n\n"
        f"{short_instructions or 'Инструкция не указана.'}"
        f"{video_line}"
    )
