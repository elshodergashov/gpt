import asyncio
import logging


from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command

from data import chatgpt_answer


from config import TOKEN



dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Salom! Men ChatGPT botman 🤖\nSavolingizni yozing.")



@dp.message(F.text)
async def chat(message: types.Message):
    try:
        javob = chatgpt_answer(message.text)
        await message.answer(javob)
    except Exception as e:
        await message.answer("Xatolik yuz berdi ❌")


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
