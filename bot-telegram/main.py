import telebot

# ===== config =====
import os
from dotenv import load_dotenv
load_dotenv()
BOT_KEY = os.getenv('key')
BOT = telebot.TeleBot(BOT_KEY)
# ==================

@BOT.message_handler(commands=["start"])
def hello_world(mensagem):
  BOT.reply_to(mensagem, "Hello World")

BOT.polling()