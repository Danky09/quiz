import asyncio
import os
import random
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router
from aiogram.types import Message
from aiogram.filters import CommandStart


load_dotenv()
TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')

bot = Bot(TOKEN)
router = Router()


QUIZ = [
    {"emojis":"🧟‍♂️4️⃣", "answer": ["left4dead"]},
    {"emojis":"🌃🏙🦾", "answer": ["киберпанк", "cyberpunk2077"]},
    {"emojis":"🏎💸", "answer": ["гта", "gta"]},
    {"emojis":"🟥☠️", "answer": ["red dead redemption", "rdr"]},
    {"emojis":"🎸🦸🏻‍♂️", "answer": ["guitar hero"]},
    {"emojis":"⚛️♥️", "answer": ["atomic heart"]},
    {"emojis":"🏰🧙‍♀️", "answer": ["hogwarts legacy"]},
]


SESSION = {}

async def send_round(message: Message):
    uid = message.from_user.id
    data = SESSION.get(uid)
    if not data:
        await message.answer("Напишите /start, чтобы начать игру")
        return
    if data["idx"]>=5:
        await message.answer("Поздравляю")
        return
    q = data["set"][data["idx"]]
    await message.answer(
        f"Раунд {data['idx'] + 1}/5. \nЗагадка: {q['emojis']}\nНапишите ответ."
    )
    # item = random.choice(QUIZ)
    # await message.answer(f"Загадка: {item["emojis"]}")


@router.message(CommandStart())
async def start(message: Message):
    uid = message.from_user.id
    SESSION[uid] = {
        'score':0,
        'idx':0,
        'set':random.sample(QUIZ, 5)
    }
    print(SESSION[uid])
    await message.answer('Привет я викторина бот')
    await send_round(message)

@router.message()
async def on_text(message: Message):
    uid = message.from_user.id
    data = SESSION.get(uid)
    if not data:
        await message.answer("Напишите /start, чтобы начать игру")
        return
    q = data["set"][data["idx"]]

    user_text = message.text.lower().strip().replace("ё","е")
    ok = any(ans == user_text for ans in q["answer"])

    if ok:
        data["idx"] +=1
        data["score"] +=1
        await message.answer("Верно")
        await send_round(message)
    else:
        await message.answer("Неверно")
        

async def main():
    dp = Dispatcher()
    dp.include_router(router)
    print('бот запустился')
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())