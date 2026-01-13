from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from logic.create_excel import add_to_excel

router = Router()

@router.message(Command("start"))
async def start(msg: Message):
    await msg.answer("ghbdtn")

@router.message(F.reply_to_message)
async def handle_reply(message: Message):
    if message.reply_to_message.from_user.id == message.bot.id:
        print(add_to_excel(message.text.split(' ')))