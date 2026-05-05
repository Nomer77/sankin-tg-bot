from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove

from bot.texts import BTN_BALANCE, BTN_PLAY, BTN_STATS, BTN_TOPUP


def main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_PLAY), KeyboardButton(text=BTN_BALANCE)],
            [KeyboardButton(text=BTN_TOPUP), KeyboardButton(text=BTN_STATS)],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выбери действие…",
    )


def hide() -> ReplyKeyboardRemove:
    return ReplyKeyboardRemove()
