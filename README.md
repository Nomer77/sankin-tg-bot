# sankin-tg-bot

Telegram-бот: камень-ножницы-бумага со «ставочной» механикой на условные монетки.
Стек: Python 3.12, **aiogram 3**, **SQLAlchemy 2.0 (async) + aiosqlite**, **pydantic-settings**.

## Что умеет

- `/start` — регистрация, стартовый баланс **100 🪙**.
- **Играть** — со ставкой (выигрыш ×2, ничья = возврат) или просто так.
- **Баланс** — посмотреть свои монетки.
- **Пополнить** — ввести число от 1 до 10 000.
- **Статистика** — игры/победы/поражения/ничьи и чистый итог.

Ход бота генерируется криптостойким источником (`secrets`) — равномерно распределённый честный рандом.

## Требования

- **Python 3.12+**
- **Poetry** (`pipx install poetry` или [официальный установщик](https://python-poetry.org/docs/#installation))
- Telegram-токен от [@BotFather](https://t.me/BotFather)

## Запуск

### 1. Установить зависимости

```bash
poetry install
```

Команда создаст виртуальное окружение и поставит туда `aiogram`, `sqlalchemy`, `aiosqlite`, `pydantic-settings`, `greenlet`.

### 2. Получить токен бота

1. Открой [@BotFather](https://t.me/BotFather) в Telegram.
2. Отправь `/newbot`, придумай имя и юзернейм.
3. BotFather пришлёт строку вида `123456789:ABCdef...` — это твой `BOT_TOKEN`.

### 3. Настроить `.env`

```bash
cp .env.example .env
```

Открой `.env` и подставь свой токен:

```env
BOT_TOKEN=123456789:ABCdef...
DB_PATH=./data/bot.sqlite3
```

`DB_PATH` можно не трогать — по умолчанию SQLite-файл создастся в `data/bot.sqlite3` при первом запуске.

### 4. Запустить бота

```bash
poetry run python -m bot
```

В логах увидишь `Bot started`. Найди своего бота в Telegram, отправь `/start` — должно прийти приветствие и меню из четырёх кнопок.

Останавливать — `Ctrl+C`.

### Альтернативный запуск (внутри shell-окружения poetry)

```bash
poetry shell
python -m bot
```

## Структура

```
src/bot/
├── __main__.py         # точка входа: poetry run python -m bot
├── config.py           # настройки + игровые константы
├── texts.py            # все строки UI
├── states.py           # FSM (TopUp, Play)
├── db/                 # async SQLAlchemy: base, models, queries
├── game/rps.py         # чистая логика КНБ
├── keyboards/          # reply (главное меню) + inline (выбор/ходы)
├── middlewares/db.py   # AsyncSession в каждый апдейт
└── handlers/           # start, menu, topup, play
```

## Сброс данных

Если хочешь начать с нуля — просто удали SQLite-файл:

```bash
rm data/bot.sqlite3
```

При следующем запуске схема создастся заново, все балансы и история обнулятся.
