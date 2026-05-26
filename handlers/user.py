from aiogram import Router, F
from aiogram.types import Message, FSInputFile


router = Router()

@router.message(F.text == 'ℹ️ About the Coach')
async def start(message: Message):
    photo = FSInputFile("files/coach.jpg")
    caption = (
        '👤 <b>About the Coach: Courtney Burton</b>\n'
        'Certified Executive & Life Coach with '
        '10+ years of experience helping professionals succeed.\n\n'
        '❔<b>How she can help you:</b>\n'
        '• Career advancement and income growth without burnout.\n'
        '• Achieving real work-life balance.\n'
        '• Overcoming imposter syndrome and fear of scaling.'
    )
    
    await message.answer_photo(
        photo = photo,
        caption = caption,
        parse_mode='HTML'
    )

@router.message(F.text == '❓ Button: FAQ')
async def start(message: Message):
    text = (
        "🔍 <b>FAQ — Quick Overview:</b>\n\n"
        "<b>• What format are the sessions held in?</b>\n"
        "All sessions are held online (usually via Google Meet or Zoom)."
        "These are one-on-one private calls.\n\n"
        "<b>• What if I don't know my exact goal or request?</b>\n"
        "That’s completely fine. During the initial 15-minute discovery call, "
        "Courtney will help you clarify your goals and highlight your areas of growth.\n\n"
        "<b>• Can I reschedule the meeting?</b>\n" 
        "Yes, you can change your meeting time through the Calendly system,"
        "but please try to do so at least 24 hours in advance."
    )
    
    await message.answer(
        text = text,
        parse_mode='HTML'
    )      
  

 