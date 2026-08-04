import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import requests

TOKEN = "8636992422:AAEdQ3rU2FfoYWrdswlzS8fATuRzpEkY20M"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    text = (
        "Assalomu alaykum! Qur'oni Karim botiga xush kelibsiz. 🌙\n\n"
        "Oyat, tarjima va audioni olish uchun quyidagi formatda yuboring:\n"
        "**/oyat [sura_raqami] [oyat_raqami]**\n\n"
        "Masalan: `/oyat 1 1` (Fotiha surasi 1-oyat)"
    )
    await message.answer(text, parse_mode="Markdown")

@dp.message(Command("oyat"))
async def get_ayah(message: types.Message):
    args = message.text.split()
    if len(args) < 3:
        await message.answer("Iltimos, sura va oyat raqamini to'g'ri kiriting. Masalan: `/oyat 1 1`")
        return
    
    try:
        surah = int(args[1])
        ayah = int(args[2])
    except ValueError:
        await message.answer("Sura va oyat raqami faqat raqamlardan iborat bo'lishi kerak!")
        return

    try:
        url = f"http://api.alquran.cloud/v1/ayah/{surah}:{ayah}/editions/quran-uthmani,uz.sodik,ar.alafasy"
        response = requests.get(url)
        data = response.json()

        if data.get("status") == "OK":
            editions = data["data"]
            arabic_text = editions[0]["text"]
            translation_text = editions[1]["text"]
            audio_url = editions[2]["audio"]
            surah_name = editions[0]["surah"]["englishName"]
            surah_arabic = editions[0]["surah"]["name"]
            
            caption_text = (
                f"📖 **Sura:** {surah_arabic} ({surah_name})\n"
                f"📌 **Oyat:** {ayah}\n\n"
                f"**Arabcha matn:**\n{arabic_text}\n\n"
                f"**O'zbekcha tarjimasi:**\n{translation_text}\n\n"
                f"🎧 **Qori:** Mishariy Rashid al-Afasy"
            )
            
            await message.answer_audio(audio=audio_url, caption=caption_text, parse_mode="Markdown")
        else:
            await message.answer("Bunday oyat topilmadi. Raqamlarni tekshirib qaytadan kiriting.")
    except Exception as e:
        await message.answer("Ma'lumotlarni olishda xatolik yuz berdi.")

async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
