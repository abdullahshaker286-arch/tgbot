import os, telebot
from openai import OpenAI
from flask import Flask
from threading import Thread

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OR_KEY = os.getenv("OPENROUTER_KEY")

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=OR_KEY)
bot = telebot.TeleBot(TOKEN)
app = Flask("")

@app.route("/")
def home(): return "Bot is running"

@bot.message_handler(commands=["start"])
def start(m):
    bot.reply_to(m, "أهلاً! أرسل لي أي سؤال أو رابط يوتيوب وهساعدك بالعربية.")

@bot.message_handler(func=lambda m: True)
def handle(m):
    try:
        resp = client.chat.completions.create(
            model="google/gemini-2.0-flash-lite-preview-02-05:free",
            messages=[{"role": "user", "content": f"أجب بالعربية: {m.text}"}]
        )
        bot.reply_to(m, resp.choices[0].message.content[:4000])
    except:
        bot.reply_to(m, "حصل خطأ، حاول مرة تانية.")

Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8080)))).start()
bot.infinity_polling()
