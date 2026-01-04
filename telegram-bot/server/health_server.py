import asyncio
from aiohttp import web
from config.env_config import Env


async def handle_health(_):
    return web.Response(text="OK")


async def serve_health(env: Env):
    app = web.Application()
    app.router.add_get("/", handle_health)
    app.router.add_get("/health", handle_health)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", env.PORT)
    await site.start()
    try:
        while True:
            await asyncio.sleep(3600)
    finally:
        await runner.cleanup()
