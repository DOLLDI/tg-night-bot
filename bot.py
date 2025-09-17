from aiogram import Bot, Dispatcher, types, executor
import random
from questions import questions

API_TOKEN = 'YOUR_API_TOKEN'  # Замени на свой токен
PRIVATE_USER_ID = 99999999  # Замени на свой ID

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

def main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("🎲 Случайный вопрос", "➕ Добавить вопрос", "🔁 Перезапустить бота")
    return keyboard

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.answer("Привет) Готов(а) к вопросам?)", reply_markup=main_keyboard())

@dp.message_handler(lambda message: message.text == "🔁 Перезапустить бота")
async def restart_bot(message: types.Message):
    await send_welcome(message)
    return

@dp.message_handler(lambda message: message.text == "🎲 Случайный вопрос")
async def send_random_question(message: types.Message):
    await message.answer(random.choice(questions))


@dp.message_handler(lambda message: message.text == "➕ Добавить вопрос")
async def ask_to_add(message: types.Message):
    await message.answer("Отправь мне вопрос, который хочешь добавить.")

@dp.message_handler()
async def add_question(message: types.Message):
    text = message.text.strip()
    if len(text) > 10 and not text.startswith("/"):
        questions.append(text)
        random.shuffle(questions)
        await message.answer("Добавил! Готов задавать новые вопросы!", reply_markup=main_keyboard())
    else:
        await message.answer("Попробуй отправить что-то подлиннее и интереснее!")

if __name__ == '__main__':
    from aiogram import executor
    executor.start_polling(dp, skip_updates=True)