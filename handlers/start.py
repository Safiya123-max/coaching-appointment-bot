from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from keyboards.reply_kb import main_reply
from database.db import add_users 

router = Router()

@router.message(Command('start'))
async def start(message: Message):
    await add_users(message.from_user.id)
    await message.answer(
        '<b>Welcome to Courtney Burton Coaching!</b> 🎯\n'
        'I will help you book a free 15-minute Discovery Call '
        'with a professional expert - Courtney\n'
        'Click the button below to pick a convenient time 👇',
        parse_mode='HTML',
        reply_markup= main_reply()
    )