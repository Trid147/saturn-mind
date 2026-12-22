import asyncio
import logging
from aiogram import Bot, Dispatcher
from bot.config import settings
from bot.database.db import db
from bot.handlers.users import router
from bot.middlewares.whitelist import WhitelistMiddleware

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = settings.BOT_TOKEN.get_secret_value()

async def main():
    await db.init()

    bot = Bot(BOT_TOKEN)

    dp = Dispatcher()
    dp.update.middleware(WhitelistMiddleware())
    dp.include_router(router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())