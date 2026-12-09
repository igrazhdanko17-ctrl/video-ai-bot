
import telebot
from telebot import types

TOKEN = "ВСТАВЬ_СЮДА_ТОКЕН_ОТ_BOTFATHER"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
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
        bot.send_message(message.chat.id, "Напиши тему своего будущего видео.")
        bot.register_next_step_handler(message, scenario)

    elif message.text == "🔥 Идея для видео":
        bot.send_message(message.chat.id, "Идея: Ты просыпаешься в мире, где исчезли все люди. Что произошло?")

    elif message.text == "✨ Промпт для видео":
        bot.send_message(message.chat.id, "Напиши, какое видео хочешь создать.")
        bot.register_next_step_handler(message, prompt)

    else:
        bot.send_message(message.chat.id, "Выбери кнопку в меню.")

def scenario(message):
    bot.send_message(message.chat.id, "Тема: " + message.text + "\n\nНачало: покажи интригующий момент.\nРазвитие: раскрой историю.\nФинал: добавь неожиданный поворот.")

def prompt(message):
    bot.send_message(message.chat.id, "Cinematic vertical video, 9:16 format. " + message.text)

print("Video AI Bot запущен!")
bot.infinity_polling()
