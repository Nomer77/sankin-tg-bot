from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from bot.game.rps import EMOJI, Move
from bot.texts import (
    BTN_AGAIN_BET,
    BTN_AGAIN_FREE,
    BTN_BET_MODE,
    BTN_CANCEL,
    BTN_FREE_MODE,
    BTN_HOME,
    BTN_PAPER,
    BTN_ROCK,
    BTN_SCISSORS,
)

# Callback-data prefixes — we keep them short and namespaced.
CB_MODE_BET = "mode:bet"
CB_MODE_FREE = "mode:free"
CB_MODE_CANCEL = "mode:cancel"

CB_MOVE_PREFIX = "move:"  # move:rock | move:paper | move:scissors

CB_AGAIN_BET = "again:bet"
CB_AGAIN_FREE = "again:free"
CB_AGAIN_HOME = "again:home"


def choose_mode(can_bet: bool) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if can_bet:
        rows.append([InlineKeyboardButton(text=BTN_BET_MODE, callback_data=CB_MODE_BET)])
    rows.append([InlineKeyboardButton(text=BTN_FREE_MODE, callback_data=CB_MODE_FREE)])
    rows.append([InlineKeyboardButton(text=BTN_CANCEL, callback_data=CB_MODE_CANCEL)])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def choose_move() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=BTN_ROCK, callback_data=f"{CB_MOVE_PREFIX}{Move.ROCK}"),
                InlineKeyboardButton(text=BTN_PAPER, callback_data=f"{CB_MOVE_PREFIX}{Move.PAPER}"),
                InlineKeyboardButton(text=BTN_SCISSORS, callback_data=f"{CB_MOVE_PREFIX}{Move.SCISSORS}"),
            ]
        ]
    )


def play_again(can_bet: bool) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if can_bet:
        rows.append([InlineKeyboardButton(text=BTN_AGAIN_BET, callback_data=CB_AGAIN_BET)])
    rows.append([InlineKeyboardButton(text=BTN_AGAIN_FREE, callback_data=CB_AGAIN_FREE)])
    rows.append([InlineKeyboardButton(text=BTN_HOME, callback_data=CB_AGAIN_HOME)])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def parse_move(data: str) -> Move | None:
    if not data.startswith(CB_MOVE_PREFIX):
        return None
    try:
        return Move(data[len(CB_MOVE_PREFIX):])
    except ValueError:
        return None


def move_emoji(move: Move) -> str:
    return EMOJI[move]
