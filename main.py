from aiogram import Dispatcher, Router
import os
import aiogram
from dotenv import load_dotenv
# тут короче диспетчер создаем а он нужен для того чтобы раскидывать по хендлерам
# не обязательно в переменную
dt = load_dotenv()
dp = Dispatcher()
BOT_TOK = os.getenv("BOT_TOKEN")
#проверка  на наличие токена иф нот это на наличие самого токена которая хранит переменная а ин это на проверку
# двоеточия в бот ток
# а также стоп кран который бросает ошибку если нет токена
if not BOT_TOK or ":" in BOT_TOK:
    raise RuntimeError("error bra")
