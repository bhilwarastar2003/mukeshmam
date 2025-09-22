from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Command: /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "#news\n"
        "#ton\n"
        "#btc\n"
        "#educational\n\n"
        "For daily trading calls join now my trading  📞\n"
        "FOREX call 🌐   BITCOIN 🌐\n\n"
        "GOLD TRADE 🌎   FOREXMARKET 🌎\n\n"
        "💌 https://t.me/+87xXPW2Pdu00ZDE1\n"
        "💌 https://t.me/+87xXPW2Pdu00ZDE1\n"
        "💌 https://t.me/+87xXPW2Pdu00ZDE1\n"
        "💌 https://t.me/+87xXPW2Pdu00ZDE1\n"
        "💌 https://t.me/+87xXPW2Pdu00ZDE1\n\n"
       
    )

    await update.message.reply_text(text, disable_web_page_preview=True)

# Main
if __name__ == "__main__":
    TOKEN = "8238023229:AAGhYDjgh2mXqVBi2-m_VUbs2KYuQVvE70o"  # apna token dalna

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("✅ Bot is running...")
    app.run_polling()
