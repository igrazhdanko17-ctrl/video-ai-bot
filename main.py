
import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🎬 Создать сценарий")
    markup.add("🔥 Идея для видео")
    markup.add("✨ Промпт для видео")

    bot.send_message(
        message.chat.id,
        "Привет! Я Video AI Bot 🎬\nВыбери функцию:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: True)
def menu(message):
    if message.text == "🎬 Создать сценарий":
        bot.send_message(message.chat.id, "Напиши тему видео.")
    elif message.text == "🔥 Идея для видео":
        bot.send_message(
            message.chat.id,
            "Идея: Ты находишь загадочную дверь, которой вчера не было."
        )
    elif message.text == "✨ Промпт для видео":
        bot.send_message(
            message.chat.id,
            "Напиши, какое видео хочешь создать."
        )
    else:
        bot.send_message(message.chat.id, "Выбери кнопку в меню.")

print("Video AI Bot запущен!")
bot.infinity_polling()

