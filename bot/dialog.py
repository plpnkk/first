from aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from decimal import Decimal, InvalidOperation
# память (не дает забыть на каком шаге) для clear
from aiogram.fsm.context import FSMContext
from  core.models import Item
from core.service import pribyl, price_byn,profit_or_not

from aiogram.fsm.state import State, StatesGroup

router = Router()
# это для add чтобы бот понимал что пользователь будет вводить
class items(StatesGroup):
    name = State()
    cost_cny = State()
    want_cost = State()
    po_kursu = State()

# приветсвтие если answer тут это ответ а message это сообщение пользователя
@router.message(CommandStart())
async def privet (message:Message):
    await message.answer("привет шакал!")
@router.message(Command('cancel'))
async def otmena(message:Message,fsm:FSMContext):
    await fsm.clear()
    await message.answer('отмена')
@router.message(Command('add'))
async def ADD(message:Message,fsm:FSMContext):
    # если нажмем еще раз add то первым делом удалиться прошлый адд из памяти
     await fsm.clear()
    # для хендлера чтобы понимал что след сообщение это след хендлер
     await fsm.set_state(items.name)
     await message.answer('как называется вещь')
@router.message(items.name,F.text)
async def NAME (message:Message,fsm:FSMContext):
    #message text это потому что у меня так написано message:Message
    await fsm.update_data(name=message.text)
    await fsm.set_state(items.po_kursu)
    await message.answer('какой курс парень')
@router.message(items.po_kursu,F.text)
async def POKURSU (message:Message,fsm:FSMContext):
    try:
        po_kursu_val = Decimal(message.text.replace(',','.'))
    except(InvalidOperation):
        await message.answer('введи норм курс зайбал')
        return
        #message text это потому что у меня так написано message:Message
    await fsm.update_data(po_kursu=po_kursu_val)
    await fsm.set_state(items.cost_cny)
    await message.answer('какая цена в юанях')
@router.message(items.cost_cny, F.text)
async def CNY (message:Message,fsm:FSMContext):
    # превращает текст месседж в десимал и заменяет с запятой на точку
    try:
        cost_cny_val = Decimal(message.text.replace(',','.'))
    except(InvalidOperation ):
        await message.answer("введи число")
        return
    await fsm.update_data(cost_cny=cost_cny_val)
    await fsm.set_state(items.want_cost)
    await message.answer('за скок хочешь продать')
@router.message (items.want_cost, F.text)
async def WANT (message:Message, fsm:FSMContext):
    # нужен для того чтобы строка тоесть месседж текст  введенный пользователем был заведомо правильным и мы его превартили в decimal без помех тк он уже правильный
    try:
        want_cost_val = Decimal(message.text.replace(',','.'))
    except(InvalidOperation ):
        await message.answer("введи число")
        return
    await fsm.update_data(want_cost=want_cost_val)
    slovar  = await  fsm.get_data()
    cost_cny_Decimal =  (slovar["cost_cny"])
    want_cost_Decimal = (slovar["want_cost"])
    po_kursu_Decimal = (slovar["po_kursu"])
    name = (slovar["name"])
    # моделс и сервис
    got = Item (price_cny=cost_cny_Decimal,name=name,pokursu=po_kursu_Decimal,wantcost=want_cost_Decimal)
    profit_or_not_got,imenno_got = profit_or_not(got)
    price_byn_got = price_byn(got)
    await message.answer(f"прибыль? = {profit_or_not_got}, {imenno_got}")
    await message.answer(f"стоко в бунчиках  = {price_byn_got}")








    await fsm.clear()
