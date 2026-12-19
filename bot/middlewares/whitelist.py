from aiogram import BaseMiddleware
from typing import Any, Awaitable, Callable
from aiogram.types import TelegramObject, Message, CallbackQuery
from bot.config import settings

class WhitelistMiddleware(BaseMiddleware):
    async def __call__(self, handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]], event: TelegramObject, data: dict[str, Any]) -> Any:
        if not settings.ALLOWED_USERS:
            return await handler(event, data)
        else:
            user = data.get('event_from_user')
            if not user or user.id not in settings.ALLOWED_USERS:
                if isinstance(event, Message):
                    await event.answer('⛔ Нет доступа')
                elif isinstance(event, CallbackQuery):
                    await event.answer('⛔ Нет доступа', show_alert=True)
            else:
                return await handler(event, data)