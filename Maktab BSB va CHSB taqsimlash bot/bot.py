import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardRemove
from services.distribute import taqsimla_maksimal, taqsimla_olingan
from database.db import saqlash


TOKEN = "8642597102:AAFQmwsDfWQ15YBPMeRAbH4-0prMrep0-NU"

bot = Bot(TOKEN)
dp = Dispatcher()

user_data = {}

menu = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="📘 BSB"), KeyboardButton(text="📕 CHSB")]],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: Message):
    user_data[message.from_user.id] = {}
    await message.answer("Baholash turini tanlang:", reply_markup=menu)

@dp.message(lambda m: m.text in ["📘 BSB", "📕 CHSB"])
async def tanlash(message: Message):
    user_data[message.from_user.id]["type"] = message.text

    await message.answer(
        "Maksimal ballni kiriting (masalan 30):",
        reply_markup=ReplyKeyboardRemove() 
    )

@dp.message(Command("help"))
async def help_command(message: Message):
    text = (
        "🤖 **Baholash Botiga Xush kelibsiz!**\n\n"
        "Bu bot yordamida siz o'quvchilarga ballarni taqsimlashingiz mumkin.\n\n"
        "📌 **Asosiy funksiyalar:**\n"
        "- BSB yoki CHSB baholash turini tanlash\n"
        "- Maksimal ballni kiritish\n"
        "- Qator sonini belgilash\n"
        "- O'quvchilar olgan ballarni proporsional tarzda taqsimlash\n"
        "- Natijani tekis formatda va maksimal qatorlar bilan ko'rsatish\n"
        "⚡ **Ishlatish:**\n"
        "/start → BSB/CHSB → Maksimal ball → Qator soni → Ballar\n"
    )
    await message.answer(text)

@dp.message(lambda m: m.text.isdigit() and "max" not in user_data.get(m.from_user.id, {}))
async def maksimal_ball(message: Message):
    user_data[message.from_user.id]["max"] = int(message.text)
    await message.answer("Qator sonini kiriting (masalan 4):")
    reply_markup=ReplyKeyboardRemove()

@dp.message(lambda m: m.text.isdigit() and "qator" not in user_data.get(m.from_user.id, {}))
async def qator_soni(message: Message):
    user_data[message.from_user.id]["qator"] = int(message.text)
    await message.answer("Ballarni vergul bilan kiriting:\nMasalan: 12,15,18")



@dp.message()
async def ballar(message: Message):
    uid = message.from_user.id
    data = user_data.get(uid)

    if not data or "qator" not in data or "max" not in data:
        await message.answer("Iltimos /start dan boshlang")
        return

    qator = data["qator"]
    max_ball = data["max"]

    try:
        ballar = list(map(int, message.text.split(",")))
    except:
        await message.answer("Ballarni to'g'ri kiriting. Masalan: 10,11,12,13")
        return
    maks_qatorlar = taqsimla_maksimal(max_ball, qator)

    chiqish = []
    max_line = " | ".join(f"{x:>2}" for x in maks_qatorlar)
    chiqish.append(max_line)
    for b in ballar:
        natija = taqsimla_olingan(b, maks_qatorlar)
        line = "    ".join(f"{x:>2}" for x in natija)
        chiqish.append(line)

        saqlash(
            user_id=uid,
            baho_turi=data["type"],
            kirilgan_ball=b,
            taqsimlangan=natija)

    await message.answer("\n".join(chiqish))
    user_data.pop(uid, None)



# @dp.message()
# async def ballar(message: Message):
#     uid = message.from_user.id
#     data = user_data.get(uid)

#     if not data or "qator" not in data or "max" not in data:
#         await message.answer("Iltimos /start dan boshlang")
#         return

#     qator = data["qator"]
#     max_ball = data["max"]

#     try:
#         ballar = list(map(int, message.text.split(",")))
#     except:
#         await message.answer("Ballarni to'g'ri kiriting. Masalan: 22,23,27,24")
#         return

#     #  maksimal qatorlarni hisoblaymiz (5 | 5 | 10 | 10)
#     maks_qatorlar = taqsimla_maksimal(max_ball, qator)

#     chiqish = []

#     #  1-qator: maksimal balllar (| bilan)
#     max_line = " | ".join(f"{x:>2}" for x in maks_qatorlar)
#     chiqish.append(max_line)

#     #  o'quvchi ballari (tekis, probel bilan)
#     for b in ballar:
#         natija = taqsimla_olingan(b, maks_qatorlar)
#         line = "    ".join(f"{x:>2}" for x in natija)
#         chiqish.append(line)

#     await message.answer("\n".join(chiqish))
#     user_data.pop(uid, None)



async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
