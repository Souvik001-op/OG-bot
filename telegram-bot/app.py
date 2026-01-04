import asyncio
import signal
import os
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from aiogram.enums import ParseMode
from config.env_config import Env
from services.logger_service import get_logger
from server.health_server import serve_health
from modules.user.user_module import router as user_router
from modules.menu.menu_module import router as menu_router
from modules.language.language_module import router as language_router
from modules.payment.payment_module import router as payment_router
from modules.qr.qr_module import router as qr_router
from modules.subscription.subscription_module import router as subscription_router, subscription_middleware
from modules.support.support_module import router as support_router
from modules.admin.admin_module import router as admin_router
from modules.moderation.moderation_module import middleware as moderation_middleware


async def main():
    env = Env()
    logger = get_logger("app")
    bot = Bot(token=env.BOT_TOKEN, parse_mode=ParseMode.HTML)
    dp = Dispatcher()

    dp.message.middleware(moderation_middleware(env))
    dp.message.middleware(subscription_middleware())

    dp.include_router(user_router)
    dp.include_router(menu_router)
    dp.include_router(language_router)
    dp.include_router(payment_router)
    dp.include_router(qr_router)
    dp.include_router(subscription_router)
    dp.include_router(support_router)
    dp.include_router(admin_router)

    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Start"),
            BotCommand(command="help", description="Help"),
            BotCommand(command="status", description="Subscription status"),
            BotCommand(command="cancel", description="Cancel"),
            BotCommand(command="menu", description="Open menu"),
            BotCommand(command="support", description="Support"),
        ]
    )

    health_task = asyncio.create_task(serve_health(env))

    stop_event = asyncio.Event()

    def handle_stop(*_):
        stop_event.set()

    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, handle_stop)

    await asyncio.gather(
        dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types()),
        stop_event.wait(),
    )

    health_task.cancel()
    try:
        await health_task
    except asyncio.CancelledError:
        pass
    await bot.session.close()
    logger.info("Shutdown complete")


if __name__ == "__main__":
    asyncio.run(main())
