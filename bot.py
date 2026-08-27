import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎉 Welcome to Adnigeria Bot!\n\n"
        "📢 View Ads\n"
        "💼 Advertise With Us\n"
        "👥 Refer Friends\n"
        "💰 My Earnings\n\n"
        "Choose what you want to do."
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
