from os import getenv 
from dotenv import load_dotenv
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo


load_dotenv() 
URL = getenv("URL_CALENDLY")
  

def main_reply():
   keyboard = ReplyKeyboardMarkup(
     keyboard = [
    [KeyboardButton(text='📅 Book Now (Free)', 
    web_app=WebAppInfo(url=URL))],
    [KeyboardButton(text='ℹ️ About the Coach'), 
     KeyboardButton(text='❓ Button: FAQ')]
], 
     resize_keyboard=True
   )
   return keyboard