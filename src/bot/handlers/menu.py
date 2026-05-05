from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from bot import texts
from bot.db.queries import get_balance, get_stats

router = Router(name=__name__)


@router.message(F.text == texts.BTN_BALANCE)
async def handle_balance(message: Message, session: AsyncSession, state: FSMContext) -> None:
    await state.clear()
    balance = await get_balance(session, message.from_user.id)
    await message.answer(texts.BALANCE_LINE.format(balance=balance))


@router.message(F.text == texts.BTN_STATS)
async def handle_stats(message: Message, session: AsyncSession, state: FSMContext) -> None:
    await state.clear()
    stats = await get_stats(session, message.from_user.id)
    if stats.played == 0:
        await message.answer(texts.STATS_EMPTY)
        return

    net_signed = f"{stats.net:+d}"
    await message.answer(
        texts.STATS_TEMPLATE.format(
            played=stats.played,
            wins=stats.wins,
            losses=stats.losses,
            draws=stats.draws,
            net_signed=net_signed,
        )
    )
