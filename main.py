import os
from aiogram import Bot, Dispatcher, executor, types

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("✨ Tomosha qilish ✨", url="https://t.me/kanaling"))

    await bot.send_photo(
        message.chat.id,
        photo="https://i.imgur.com/8QwQZ6R.jpg",
        caption="""
🎬 Sehr va Mushaklar

📺 Qism: 24
✅ Holati: Tugallangan
🎭 Janr: Comedy, Fantasy
""",
        reply_markup=kb
    )

if __name__ == "__main__":
    executor.start_polling(dp)
