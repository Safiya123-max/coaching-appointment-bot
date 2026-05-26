from aiogram import Router
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
  

router = Router()

def main_reply():
   keyboard = ReplyKeyboardMarkup(
     keyboard = [
    [KeyboardButton(text='📅 Book Now (Free)', 
    web_app=WebAppInfo(url="https://calendly.com/rafalskayasafiya/30min"))],
    [KeyboardButton(text='ℹ️ About the Coach'), 
     KeyboardButton(text='❓ Button: FAQ')]
], 
     resize_keyboard=True
   )
   return keyboard