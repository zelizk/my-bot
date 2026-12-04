import os
import asyncio
import string
import secrets
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command

# Токен берется из переменных окружения Railway
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

ALPHABET = string.ascii_letters + string.digits + "!@#$%^&*"

def generate_password(length: int) -> str:
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))

@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}!\n"
        "Я — генератор надежных паролей.\n\n"
        "Отправь мне число (например, 16), и я сгенерирую пароль такой длины.\n"
        "Или используй команду /password 20"
    )

@dp.message(Command("password"))
async def password_command_handler(message: types.Message):
    args = message.text.split()
    if len(args) < 2 or not args[1].isdigit():
        await message.answer("Пожалуйста, укажи длину. Например: /password 16")
        return
    
    length = int(args[1])
    if length < 4 or length > 64:
        await message.answer("Длина должна быть от 4 до 64 символов.")
        return
        
    password = generate_password(length)
    await message.answer(f"Твой пароль ({length} символов):\n`{password}`")

@dp.message()
async def length_handler(message: types.Message):
    text = message.text.strip()
    if not text.isdigit():
        await message.answer("Пожалуйста, отправь число (длину пароля) или используй команду /password.")
        return

    length = int(text)
    if length < 4 or length > 64:
        await message.answer("Выбери длину от 4 до 64 символов.")
        return

    password = generate_password(length)
    await message.answer(f"Твой пароль ({length} символов):\n`{password}`")

async def main():
    print("Бот-генератор паролей запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
