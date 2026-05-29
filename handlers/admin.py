import asyncio
from os import getenv 
from dotenv import load_dotenv
from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message
from states.state import BroadcastStates
from aiogram.fsm.context import FSMContext
from database.db import get_users 

load_dotenv() 
ADMIN_ID = int(getenv("ADMIN_ID"))

router = Router()


@router.message(Command('broadcast'), F.from_user.id == ADMIN_ID)
async def broadcast(message: Message, state: FSMContext):
    await message.answer('Enter the text for the mass mailing to all users:')
    await state.set_state(BroadcastStates.text)

@router.message(BroadcastStates.text, F.text)
async def proccess_name(message: Message, state: FSMContext, bot: Bot):
    text_to_send = message.text 
    users = await get_users()
    await state.clear()

    await message.answer(f"Starting broadcast to {len(users)} users...") 

    success_count = 0  

    for user_id in users:

        try:
          await bot.send_message(chat_id=user_id, text=text_to_send, parse_mode="HTML")
          success_count += 1
          await asyncio.sleep(0.1)

        except Exception:
          continue

    await message.answer(f"✅ Broadcast complete!\nSuccessfully sent: {success_count} out of {len(users)}")        
