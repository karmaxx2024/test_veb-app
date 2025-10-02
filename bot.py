import logging
from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, WebAppInfo
import asyncio
import os

API_TOKEN = '8473552598:AAHWg8HSnnPTbgtVxkKC4WCiVMh_BRf4kK8'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()
kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Открыть WebApp", web_app=WebAppInfo(url="http://127.0.0.1:5000"))]
])

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer("Привет! Я твой бот")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())