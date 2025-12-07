import asyncio
from os import getenv
import sys
import json

from aiogram import Bot, Dispatcher, F, types,Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.enums import ParseMode

bot = Bot("Your_Telegram_Bot_Token_Here") #! Telegram bot tokenini shu yerga yozing 

main_router = Router()


@main_router.message(F.text == "/start")

async def start(message: Message):
    builder = ReplyKeyboardBuilder()

    builder.button(text="Get my ID")
    builder.button(text="Get my Picture")
    builder.button(text="Get my Status")
    builder.button(text="Mevalar")
    builder.adjust(1,2,1)

    await message.answer(f"Hi user: {message.from_user.username}. Choose an option:", reply_markup=builder.as_markup(resize_keyboard=True))



class ApiService:
    @staticmethod
    async def get_personal_info(user_id):
        return {"user_id": user_id}

    @staticmethod
    async def get_products():
        try:
            with open("data.json", "r") as file:
                products = json.load(file)
            return products
        except Exception:
            return []


@main_router.message(F.text == "Mevalar")
async def get_products_info(message: Message):
    await message.answer("Maxsulot Yuklanyapdi...")

    products = await ApiService.get_products()

    if not products:
        return await message.answer("Maxsulot topilmadi")

    text = "<b>📦 Mevalar ro'yxati:</b>\n\n"

    for product in products:
        text += (
            f"<b>Maxsulot Nomi:</b> {product['meva']}\n"
            f"<b>Narxi:</b> {product['price']} UZS\n\n"
        )

    await message.answer(text, parse_mode=ParseMode.HTML)





@main_router.message(F.text == "Get my Picture")
async def get_profile_photo(message: Message):
    user_id = message.from_user.id

    try:
        photos = await message.bot.get_user_profile_photos(user_id)
    except Exception:
        await message.answer("Xatolik: profil rasmini olishda muammo yuz berdi.")
        return

    if photos.total_count == 0:
        await message.answer("Profil rasmi topilmadi 😊")
        return

    await message.answer(f"Sizning {photos.total_count} ta profil rasmingiz topildi 📸")

    
    for photo in photos.photos:
        biggest_size = photo[-1]  
        file_id = biggest_size.file_id

        await message.bot.send_photo(
            chat_id=message.chat.id,
            photo=file_id
        )



@main_router.message(F.text == "Get my ID")
async def echo_handler(message: Message) -> None:
    try:
        user_id = message.from_user.id
        data = await ApiService.get_personal_info(user_id)
        await message.reply(f"ID: {data['user_id']}")
    except Exception:
        await message.answer("No found your ID")




@main_router.message(F.text == "Get my Status")
async def get_status(message: Message):
    await message.answer("Your status is: Active")



@main_router.message()
async def get_eco(message: Message) -> None:
    await message.answer("No information found using those words.")


async def main():
    dp = Dispatcher()
    dp.include_router(main_router)
    print("Running.")    
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"Xatolik: {e}")
          

