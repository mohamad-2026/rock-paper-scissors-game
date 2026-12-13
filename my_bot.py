from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! من ربات تو هستم. 🤖")

if __name__== '__main__':
    TOKEN = "9222511387:AAHOB1kqtWzsAs7vVSgmeqjdc5df8s6EML4" 
    
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("ربات روشن شد...")
    app.run_polling()