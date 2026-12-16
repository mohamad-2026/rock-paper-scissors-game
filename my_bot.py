from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from flask import Flask
import threading
import os

# وب‌سرور ساده برای اینکه Render فکر کنه پورت بازه
app_web = Flask(__name__)

@app_web.route('/')
def health():
    return "Bot is running!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host="0.0.0.0", port=port)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! من اولین ربات تو هستم. 🤖")

if __name__ == '__main__':
    TOKEN = "9222511387:AAHOBlkqtWzsAs7vVSgmeqjdc5df8s6EML4"
    
    # اجرای وب‌سرور در یه ترد جداگانه
    threading.Thread(target=run_web, daemon=True).start()
    
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("ربات در حال روشن شدن است...")
    app.run_polling()