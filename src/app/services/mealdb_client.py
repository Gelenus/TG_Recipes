from typing import Any

import aiohttp


class MealDBClient:
    BASE_URL = "https://www.themealdb.com/api/json/v1/1"

    async def _get(self, endpoint: str, params: dict[str, Any]) -> dict[str, Any]:
        url = f"{self.BASE_URL}/{endpoint}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params, timeout=15) as response:
                response.raise_for_status()
                return await response.json()

    async def search_meals(self, query: str) -> list[dict[str, Any]]:
        data = await self._get("search.php", {"s": query})
        return data.get("meals") or []

    async def lookup_meal(self, meal_id: str) -> dict[str, Any] | None:
        data = await self._get("lookup.php", {"i": meal_id})
        meals = data.get("meals") or []
        return meals[0] if meals else None
