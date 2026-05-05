from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from bot import texts
from bot.config import MAX_TOPUP, MIN_TOPUP
from bot.db.queries import add_balance
from bot.states import TopUp

router = Router(name=__name__)

_MENU_BUTTONS = {texts.BTN_PLAY, texts.BTN_BALANCE, texts.BTN_TOPUP, texts.BTN_STATS}


@router.message(F.text == texts.BTN_TOPUP)
async def start_topup(message: Message, state: FSMContext) -> None:
    await state.set_state(TopUp.waiting_amount)
    await message.answer(texts.TOPUP_PROMPT)


@router.message(TopUp.waiting_amount, Command("cancel"))
async def cancel_topup(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(texts.TOPUP_CANCELLED)


@router.message(TopUp.waiting_amount, F.text & ~F.text.in_(_MENU_BUTTONS))
async def receive_amount(
    message: Message, state: FSMContext, session: AsyncSession
) -> None:
    raw = (message.text or "").strip()
    try:
        amount = int(raw)
    except ValueError:
        await message.answer(texts.TOPUP_BAD_NUMBER)
        return

    if amount < MIN_TOPUP or amount > MAX_TOPUP:
        await message.answer(texts.TOPUP_OUT_OF_RANGE)
        return

    new_balance = await add_balance(session, message.from_user.id, amount)
    await state.clear()
    await message.answer(texts.TOPUP_OK.format(amount=amount, balance=new_balance))
