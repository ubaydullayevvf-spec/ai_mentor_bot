import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

Замени на свой токен из BotFather

API_TOKEN = 9110981983:AAE42Y81tF892cS3vmg80UsbhTWs6KCPrDI

bot = Bot(token=API_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
await message.answer(
"Салом! Мен сенинг ИИ-репетиторингман. Кел, биргаликда шуғулланамиз!"
)

async def main():
await dp.start_polling(bot)

if name == 'main':
asyncio.run(main())