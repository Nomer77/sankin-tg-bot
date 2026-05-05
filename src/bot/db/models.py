from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Enum, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from bot.config import STARTING_BALANCE
from bot.db.base import Base
from bot.game.rps import Move, Outcome


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    username: Mapped[str | None] = mapped_column(String(64))
    balance: Mapped[int] = mapped_column(Integer, default=STARTING_BALANCE, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    games: Mapped[list["Game"]] = relationship(back_populates="user")


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    player_move: Mapped[Move] = mapped_column(Enum(Move), nullable=False)
    bot_move: Mapped[Move] = mapped_column(Enum(Move), nullable=False)
    outcome: Mapped[Outcome] = mapped_column(Enum(Outcome), nullable=False)
    bet: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    payout: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    user: Mapped[User] = relationship(back_populates="games")
