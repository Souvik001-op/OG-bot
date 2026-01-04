import asyncio
import json
from pathlib import Path
from typing import Any, Dict, Optional


class JsonStore:
    def __init__(self, root: Path):
        self.root = root
        self.lock = asyncio.Lock()
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, namespace: str) -> Path:
        return self.root / f"{namespace}.json"

    async def read(self, namespace: str) -> Dict[str, Any]:
        async with self.lock:
            p = self._path(namespace)
            if not p.exists():
                return {}
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                return {}

    async def write(self, namespace: str, data: Dict[str, Any]) -> None:
        async with self.lock:
            p = self._path(namespace)
            p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    async def get(self, namespace: str, key: str, default: Optional[Any] = None) -> Any:
        data = await self.read(namespace)
        return data.get(key, default)

    async def set(self, namespace: str, key: str, value: Any) -> None:
        data = await self.read(namespace)
        data[key] = value
        await self.write(namespace, data)


store = JsonStore(Path(__file__).resolve().parent.parent / "data")
