from aiogram.fsm.state import State, StatesGroup


class TopUp(StatesGroup):
    waiting_amount = State()


class Play(StatesGroup):
    waiting_bet = State()
    waiting_move = State()
