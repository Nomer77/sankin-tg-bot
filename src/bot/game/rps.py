import secrets
from enum import StrEnum


class Move(StrEnum):
    ROCK = "rock"
    PAPER = "paper"
    SCISSORS = "scissors"


class Outcome(StrEnum):
    WIN = "win"
    LOSE = "lose"
    DRAW = "draw"


# What each move beats.
_BEATS: dict[Move, Move] = {
    Move.ROCK: Move.SCISSORS,
    Move.PAPER: Move.ROCK,
    Move.SCISSORS: Move.PAPER,
}

EMOJI: dict[Move, str] = {
    Move.ROCK: "✊",
    Move.PAPER: "✋",
    Move.SCISSORS: "✌️",
}


def judge(player: Move, bot: Move) -> Outcome:
    if player == bot:
        return Outcome.DRAW
    return Outcome.WIN if _BEATS[player] == bot else Outcome.LOSE


# OS-entropy CSPRNG — uniform over Move and not predictable from prior outputs.
_MOVES: tuple[Move, ...] = tuple(Move)


def random_bot_move() -> Move:
    return _MOVES[secrets.randbelow(len(_MOVES))]
