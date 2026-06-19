import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send me a file URL")

async def download_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    try:
        r = requests.get(url, stream=True)

        filename = url.split("/")[-1]

        with open(filename, "wb") as f:
            for chunk in r.iter_content(8192):
                f.write(chunk)

        await update.message.reply_document(open(filename, "rb"))

        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(str(e))

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, download_file))

app.run_polling()
