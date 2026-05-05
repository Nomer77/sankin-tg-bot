from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from bot import texts
from bot.db.queries import get_or_create_user
from bot.keyboards.reply import main_menu

router = Router(name=__name__)


@router.message(CommandStart())
async def handle_start(message: Message, session: AsyncSession, state: FSMContext) -> None:
    await state.clear()
    user = await get_or_create_user(
        session,
        tg_id=message.from_user.id,
        username=message.from_user.username,
    )
    name = message.from_user.first_name or message.from_user.username or "игрок"
    await message.answer(
        texts.WELCOME.format(name=name, balance=user.balance),
        reply_markup=main_menu(),
    )
