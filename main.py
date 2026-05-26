from os import getenv 
import asyncio  
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from handlers import start, user, admin
from database.db import init_db

load_dotenv() 
TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()
dp.include_router(start.router)
dp.include_router(user.router)
dp.include_router(admin.router)


async def main():
    await init_db()
    bot = Bot(token=TOKEN)

    print("Start bot")
    await dp.start_polling(bot) 

if __name__ == "__main__":
    asyncio.run(main()) 


  
