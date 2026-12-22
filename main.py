
import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN topilmadi!")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    markup.row("📥 Instagram yuklash")
    markup.row("🎵 MP3 ajratish", "❓ Yordam")

    bot.send_message(
        message.chat.id,
        "👋 Salom! Save Insta Uz botiga xush kelibsiz!\n\n"
        "Instagram havolasini yuboring.",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "❓ Yordam")
def help_user(message):
    bot.send_message(
        message.chat.id,
        "📌 Ochiq Instagram post yoki Reels havolasini yuboring."
    )

@bot.message_handler(func=lambda m: m.text == "📥 Instagram yuklash")
def download_info(message):
    bot.send_message(
        message.chat.id,
        "🔗 Instagram havolasini yuboring."
    )

@bot.message_handler(func=lambda m: m.text == "🎵 MP3 ajratish")
def mp3_info(message):
    bot.send_message(
        message.chat.id,
        "🎵 O'zingizda mavjud yoki foydalanishga ruxsatli videoni yuboring."
    )

@bot.message_handler(content_types=['text'])
def links(message):
    if "instagram.com/" in message.text:
        bot.reply_to(
            message,
            "🔎 Havola qabul qilindi!\n"
            "Yuklash xizmatini keyingi bosqichda ulaymiz."
        )

bot.infinity_polling()
