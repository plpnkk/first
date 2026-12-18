from aiogram import Dispatcher, Router,Bot
import os
import asyncio
import aiogram
from bot.dialog import router
from dotenv import load_dotenv
# тут короче диспетчер создаем а он нужен для того чтобы раскидывать по хендлерам
# не обязательно в переменную
dt = load_dotenv()
dp = Dispatcher()

BOT_TOK = os.getenv("BOT_TOKEN")
#проверка  на наличие токена иф нот это на наличие самого токена которая хранит переменная а ин это на проверку
# двоеточия в бот ток
# а также стоп кран который бросает ошибку если нет токена
# if not для того чтобы проверить пуста ли строка
if not BOT_TOK or ":" not in BOT_TOK:
    raise RuntimeError("не верно задан токен")
bot = Bot(BOT_TOK)
# подключаем роутер
dp.include_router(router)
# включает бота только тогда когда я или сервер запустим main.py
if __name__=="__main__":
    dp.run_polling(bot)
