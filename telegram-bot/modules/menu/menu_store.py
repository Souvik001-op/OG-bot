from typing import List, Dict
from services.db_service import store
from config.constants import MENU_NAMESPACE


async def list_menu() -> List[Dict]:
    data = await store.read(MENU_NAMESPACE)
    return list(data.values())


async def add_menu(text: str, action_key: str):
    await store.set(MENU_NAMESPACE, action_key, {"text": text, "action_key": action_key})


async def remove_menu(action_key: str):
    data = await store.read(MENU_NAMESPACE)
    if action_key in data:
        del data[action_key]
        await store.write(MENU_NAMESPACE, data)
