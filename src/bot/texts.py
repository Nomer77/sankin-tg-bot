from bot.config import MAX_TOPUP, MIN_BET, MIN_TOPUP

COIN = "🪙"

WELCOME = (
    "👋 Привет, {name}!\n\n"
    "Я играю с тобой в <b>камень, ножницы, бумага</b>.\n"
    "Можно просто так, а можно — на монетки.\n\n"
    "Твой стартовый баланс: <b>{balance}</b> " + COIN
)

MAIN_MENU_HINT = "Выбирай действие в меню снизу 👇"

BTN_PLAY = "🎮 Играть"
BTN_BALANCE = "💰 Баланс"
BTN_TOPUP = "➕ Пополнить"
BTN_STATS = "📊 Статистика"

BALANCE_LINE = "Твой баланс: <b>{balance}</b> " + COIN

STATS_TEMPLATE = (
    "📊 <b>Твоя статистика</b>\n\n"
    "Игр сыграно: <b>{played}</b>\n"
    "🏆 Побед:    <b>{wins}</b>\n"
    "😞 Поражений: <b>{losses}</b>\n"
    "🤝 Ничьих:   <b>{draws}</b>\n\n"
    "Чистый итог: <b>{net_signed}</b> " + COIN
)
STATS_EMPTY = "📊 Ты ещё не сыграл ни одной партии. Жми «Играть»!"

TOPUP_PROMPT = (
    "💸 Введи сумму пополнения целым числом.\n"
    f"Допустимо от <b>{MIN_TOPUP}</b> до <b>{MAX_TOPUP}</b> " + COIN
)
TOPUP_BAD_NUMBER = "Это не похоже на целое число 🤔 Попробуй ещё раз."
TOPUP_OUT_OF_RANGE = (
    f"Сумма должна быть от <b>{MIN_TOPUP}</b> до <b>{MAX_TOPUP}</b> " + COIN
)
TOPUP_OK = "✅ Баланс пополнен на <b>{amount}</b> " + COIN + "\n" + BALANCE_LINE
TOPUP_CANCELLED = "Окей, отменил пополнение."

PLAY_CHOOSE_MODE = (
    "Как играем?\n"
    "🎲 «Со ставкой» — поставь монетки и удвой их при победе (x2).\n"
    "🎮 «Без ставки» — просто так, для души."
)
PLAY_CHOOSE_MOVE = "Выбирай свой ход:"
PLAY_NO_BALANCE = (
    "У тебя <b>0</b> " + COIN + " на балансе — поставить нечего.\n"
    "Пополни баланс или сыграй без ставки."
)
PLAY_BET_PROMPT = (
    "💸 Сколько ставишь? Введи целое число от <b>{min_bet}</b> до <b>{balance}</b> " + COIN
)
PLAY_BET_BAD_NUMBER = "Нужно целое число 🤔 Попробуй ещё."
PLAY_BET_TOO_SMALL = f"Минимальная ставка — <b>{MIN_BET}</b> " + COIN
PLAY_BET_TOO_BIG = "Не хватает баланса. У тебя <b>{balance}</b> " + COIN
PLAY_CANCELLED = "Хорошо, отменяю игру."

ROUND_RESULT = (
    "Ты:  {player_emoji}\n"
    "Бот: {bot_emoji}\n\n"
    "{verdict}\n"
    + BALANCE_LINE
)

VERDICT_WIN = "🏆 <b>Победа!</b> +{delta} " + COIN
VERDICT_LOSE = "😞 <b>Поражение.</b> −{delta} " + COIN
VERDICT_DRAW_BET = "🤝 <b>Ничья.</b> Ставка возвращена."
VERDICT_WIN_NOBET = "🏆 <b>Победа!</b>"
VERDICT_LOSE_NOBET = "😞 <b>Поражение.</b>"
VERDICT_DRAW_NOBET = "🤝 <b>Ничья.</b>"

BTN_BET_MODE = "🎲 Со ставкой"
BTN_FREE_MODE = "🎮 Без ставки"
BTN_CANCEL = "↩️ Отмена"
BTN_AGAIN_BET = "🔁 Ещё со ставкой"
BTN_AGAIN_FREE = "🔁 Ещё без ставки"
BTN_HOME = "🏠 В меню"

BTN_ROCK = "✊ Камень"
BTN_PAPER = "✋ Бумага"
BTN_SCISSORS = "✌️ Ножницы"
