import asyncio
from typing import Callable


async def run_after(delay_seconds: int, fn: Callable, *args, **kwargs):
    await asyncio.sleep(delay_seconds)
    return await fn(*args, **kwargs)


class CancellableTimer:
    def __init__(self, delay_seconds: int, fn: Callable, *args, **kwargs):
        self.task = asyncio.create_task(run_after(delay_seconds, fn, *args, **kwargs))

    def cancel(self):
        if not self.task.done():
            self.task.cancel()
