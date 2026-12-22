from aiogram import Router, F, Bot
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.enums import ChatAction
from io import BytesIO
from bot.database.db import db
from bot.keyboards import create_buttons
from bot.services.image import compress_image
from bot.prompts import get_prompt
from bot.services.gemini import gemini_service

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    if not message.from_user: return
    current_mode = await db.get_user_mode(message.from_user.id)
    await message.answer('Привет! Добро пожаловать в Saturn Mind! Выбери режим:', reply_markup=create_buttons(current_mode))

@router.message(Command('mode'))
async def view_modes(message: Message) -> None:
    if not message.from_user: return
    current_mode = await db.get_user_mode(message.from_user.id)
    await message.answer('Выбери режим:', reply_markup=create_buttons(current_mode))

@router.message(Command('help'))
async def view_help_message(message: Message) -> None:
    await message.answer('Saturn Mind - это Telegram бот предназначенный для чёткого решения учебных заданий. Выбери режим и скинь фото/текст задания.')

@router.callback_query(F.data.startswith('mode:'))
async def change_mode(callback: CallbackQuery) -> None:
    if not callback.data: return
    
    user_id = callback.from_user.id
    new_mode = callback.data.split(':', 1)[1]
    old_mode = await db.get_user_mode(user_id)
    if new_mode == old_mode: await callback.answer('Этот режим уже выбран.'); return
    await db.set_user_mode(user_id, new_mode)

    if isinstance(callback.message, Message):
        await callback.message.edit_reply_markup(reply_markup=create_buttons(new_mode))
    await callback.answer('Режим обновлён!')

@router.message((F.text & ~F.text.startswith('/')) | F.photo)
async def handle_task(message: Message, bot: Bot) -> None:
    if not message.from_user: return

    user_id = message.from_user.id
    await bot.send_chat_action(message.chat.id, ChatAction.TYPING)

    image_bytes: bytes | None = None
    prompt: str = ''

    if message.photo:
        buf = BytesIO()
        await bot.download(message.photo[-1], destination=buf)
        image_bytes = compress_image(buf.getvalue())
        prompt = message.caption or 'Реши задание на фото'
    else:
        prompt = message.text or ''
        if not prompt: return

    mode = await db.get_user_mode(user_id)
    system_prompt = get_prompt(mode)

    try:
        answer = await gemini_service.generate_answer(prompt, system_prompt, image_bytes)
        await db.increment(user_id)

        for i in range(0, len(answer), 4000):
            await message.answer(answer[i : i + 4000])
    except Exception as e:
        await message.answer(f'Ошибка при обращении к ИИ: {e}')