from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from bot import texts
from bot.config import MIN_BET, WIN_MULTIPLIER
from bot.db.queries import add_balance, get_balance, save_game
from bot.game.rps import EMOJI, Outcome, judge, random_bot_move
from bot.keyboards import inline as kb
from bot.states import Play

router = Router(name=__name__)

_MENU_BUTTONS = {texts.BTN_PLAY, texts.BTN_BALANCE, texts.BTN_TOPUP, texts.BTN_STATS}


# ───────────────────────── entry: «Играть» button ─────────────────────────


@router.message(F.text == texts.BTN_PLAY)
async def open_play(message: Message, state: FSMContext, session: AsyncSession) -> None:
    await state.clear()
    balance = await get_balance(session, message.from_user.id)
    await message.answer(
        texts.PLAY_CHOOSE_MODE,
        reply_markup=kb.choose_mode(can_bet=balance > 0),
    )


# ───────────────────────── pick mode (inline callback) ─────────────────────────


@router.callback_query(F.data == kb.CB_MODE_FREE)
async def picked_free(
    cb: CallbackQuery, state: FSMContext, session: AsyncSession
) -> None:
    await state.set_state(Play.waiting_move)
    await state.update_data(bet=0)
    await cb.message.edit_text(texts.PLAY_CHOOSE_MOVE, reply_markup=kb.choose_move())
    await cb.answer()


@router.callback_query(F.data == kb.CB_MODE_BET)
async def picked_bet(
    cb: CallbackQuery, state: FSMContext, session: AsyncSession
) -> None:
    balance = await get_balance(session, cb.from_user.id)
    if balance <= 0:
        await cb.answer(texts.PLAY_NO_BALANCE, show_alert=True)
        return
    await state.set_state(Play.waiting_bet)
    await cb.message.edit_text(
        texts.PLAY_BET_PROMPT.format(min_bet=MIN_BET, balance=balance)
    )
    await cb.answer()


@router.callback_query(F.data == kb.CB_MODE_CANCEL)
async def picked_cancel(cb: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await cb.message.edit_text(texts.PLAY_CANCELLED)
    await cb.answer()


# ───────────────────────── enter bet amount (FSM text) ─────────────────────────


@router.message(Play.waiting_bet, F.text & ~F.text.in_(_MENU_BUTTONS))
async def receive_bet(
    message: Message, state: FSMContext, session: AsyncSession
) -> None:
    raw = (message.text or "").strip()
    try:
        bet = int(raw)
    except ValueError:
        await message.answer(texts.PLAY_BET_BAD_NUMBER)
        return

    balance = await get_balance(session, message.from_user.id)
    if bet < MIN_BET:
        await message.answer(texts.PLAY_BET_TOO_SMALL)
        return
    if bet > balance:
        await message.answer(texts.PLAY_BET_TOO_BIG.format(balance=balance))
        return

    await state.set_state(Play.waiting_move)
    await state.update_data(bet=bet)
    await message.answer(texts.PLAY_CHOOSE_MOVE, reply_markup=kb.choose_move())


# ───────────────────────── play the round (move callback) ─────────────────────────


@router.callback_query(Play.waiting_move, F.data.startswith(kb.CB_MOVE_PREFIX))
async def play_move(
    cb: CallbackQuery, state: FSMContext, session: AsyncSession
) -> None:
    player_move = kb.parse_move(cb.data or "")
    if player_move is None:
        await cb.answer()
        return

    data = await state.get_data()
    bet: int = int(data.get("bet", 0))

    bot_move = random_bot_move()
    outcome = judge(player_move, bot_move)

    payout = _payout(outcome, bet)
    if payout != 0:
        new_balance = await add_balance(session, cb.from_user.id, payout)
    else:
        new_balance = await get_balance(session, cb.from_user.id)

    await save_game(
        session,
        user_id=cb.from_user.id,
        player_move=player_move,
        bot_move=bot_move,
        outcome=outcome,
        bet=bet,
        payout=payout,
    )

    await state.clear()
    await cb.message.edit_text(
        texts.ROUND_RESULT.format(
            player_emoji=EMOJI[player_move],
            bot_emoji=EMOJI[bot_move],
            verdict=_verdict_text(outcome, bet),
            balance=new_balance,
        ),
        reply_markup=kb.play_again(can_bet=new_balance > 0),
    )
    await cb.answer()


# ───────────────────────── «Сыграть ещё» / «В меню» ─────────────────────────


@router.callback_query(F.data == kb.CB_AGAIN_FREE)
async def again_free(
    cb: CallbackQuery, state: FSMContext, session: AsyncSession
) -> None:
    await state.set_state(Play.waiting_move)
    await state.update_data(bet=0)
    await cb.message.edit_text(texts.PLAY_CHOOSE_MOVE, reply_markup=kb.choose_move())
    await cb.answer()


@router.callback_query(F.data == kb.CB_AGAIN_BET)
async def again_bet(
    cb: CallbackQuery, state: FSMContext, session: AsyncSession
) -> None:
    balance = await get_balance(session, cb.from_user.id)
    if balance <= 0:
        await cb.answer(texts.PLAY_NO_BALANCE, show_alert=True)
        return
    await state.set_state(Play.waiting_bet)
    await cb.message.edit_text(
        texts.PLAY_BET_PROMPT.format(min_bet=MIN_BET, balance=balance)
    )
    await cb.answer()


@router.callback_query(F.data == kb.CB_AGAIN_HOME)
async def again_home(cb: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await cb.message.edit_text(texts.MAIN_MENU_HINT)
    await cb.answer()


# ───────────────────────── helpers ─────────────────────────


def _payout(outcome: Outcome, bet: int) -> int:
    if bet == 0:
        return 0
    if outcome is Outcome.WIN:
        return bet * (WIN_MULTIPLIER - 1)  # x2 means net profit = +bet
    if outcome is Outcome.LOSE:
        return -bet
    return 0  # draw: refund (no balance change)


def _verdict_text(outcome: Outcome, bet: int) -> str:
    if bet == 0:
        return {
            Outcome.WIN: texts.VERDICT_WIN_NOBET,
            Outcome.LOSE: texts.VERDICT_LOSE_NOBET,
            Outcome.DRAW: texts.VERDICT_DRAW_NOBET,
        }[outcome]
    delta = bet * (WIN_MULTIPLIER - 1)
    if outcome is Outcome.WIN:
        return texts.VERDICT_WIN.format(delta=delta)
    if outcome is Outcome.LOSE:
        return texts.VERDICT_LOSE.format(delta=bet)
    return texts.VERDICT_DRAW_BET
