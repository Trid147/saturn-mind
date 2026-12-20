from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.prompts import MODES

def create_buttons(current_mode: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for key, value in MODES.items():
        text = f'✅ {value['label']}' if key == current_mode else value['label']
        builder.button(text=text, callback_data=f'mode:{key}')

    builder.adjust(1)

    return builder.as_markup()