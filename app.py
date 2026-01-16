import os
import threading
from flask import Flask
import telebot

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
if not TOKEN:
    raise RuntimeError("BOT_TOKEN env var is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=["start"])
def start(m):
    bot.reply_to(m, "شغال ✅")

@bot.message_handler(func=lambda m: True)
def echo(m):
    bot.reply_to(m, f"وصلت: {m.text}")

@app.get("/")
def home():
    return "OK", 200

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))
