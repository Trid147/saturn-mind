#!/usr/bin/env python3
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
from aiogram.types import BotCommand
from aiogram.enums import ParseMode
from bot.config import settings
from bot.database.db import db
from bot.handlers.users import router
from bot.middlewares.whitelist import WhitelistMiddleware

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = settings.BOT_TOKEN.get_secret_value()

async def main():
    await db.init()

    session = None
    if settings.TELEGRAM_BASE_URL:
        api = TelegramAPIServer.from_base(settings.TELEGRAM_BASE_URL)
        session = AiohttpSession(api=api)

    bot = Bot(BOT_TOKEN, session=session, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    print('Bot started...')

    dp = Dispatcher()
    dp.update.middleware(WhitelistMiddleware())
    dp.include_router(router)

    await bot.delete_webhook(drop_pending_updates=True)

    await bot.set_my_commands([
        BotCommand(command='start', description='Запустить бота'),
        BotCommand(command='mode', description='Сменить режим ответа'),
        BotCommand(command='help', description='Помощь по использованию')
    ])

    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())