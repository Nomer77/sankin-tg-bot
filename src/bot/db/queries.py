from dataclasses import dataclass

from sqlalchemy import case, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.config import STARTING_BALANCE
from bot.db.models import Game, User
from bot.game.rps import Move, Outcome


@dataclass(slots=True)
class Stats:
    played: int
    wins: int
    losses: int
    draws: int
    net: int


async def get_or_create_user(
    session: AsyncSession, tg_id: int, username: str | None
) -> User:
    user = await session.get(User, tg_id)
    if user is None:
        user = User(id=tg_id, username=username, balance=STARTING_BALANCE)
        session.add(user)
        await session.flush()
        return user

    if user.username != username:
        user.username = username
    return user


async def get_balance(session: AsyncSession, user_id: int) -> int:
    balance = await session.scalar(select(User.balance).where(User.id == user_id))
    return int(balance or 0)


async def add_balance(session: AsyncSession, user_id: int, delta: int) -> int:
    user = await session.get(User, user_id)
    if user is None:
        raise ValueError(f"User {user_id} not found")
    user.balance += delta
    await session.flush()
    return user.balance


async def save_game(
    session: AsyncSession,
    user_id: int,
    player_move: Move,
    bot_move: Move,
    outcome: Outcome,
    bet: int,
    payout: int,
) -> None:
    session.add(
        Game(
            user_id=user_id,
            player_move=player_move,
            bot_move=bot_move,
            outcome=outcome,
            bet=bet,
            payout=payout,
        )
    )
    await session.flush()


async def get_stats(session: AsyncSession, user_id: int) -> Stats:
    is_win = case((Game.outcome == Outcome.WIN, 1), else_=0)
    is_lose = case((Game.outcome == Outcome.LOSE, 1), else_=0)
    is_draw = case((Game.outcome == Outcome.DRAW, 1), else_=0)

    row = (
        await session.execute(
            select(
                func.count(Game.id),
                func.coalesce(func.sum(is_win), 0),
                func.coalesce(func.sum(is_lose), 0),
                func.coalesce(func.sum(is_draw), 0),
                func.coalesce(func.sum(Game.payout), 0),
            ).where(Game.user_id == user_id)
        )
    ).one()

    played, wins, losses, draws, net = row
    return Stats(
        played=int(played),
        wins=int(wins),
        losses=int(losses),
        draws=int(draws),
        net=int(net),
    )
