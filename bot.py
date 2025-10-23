import os
from flask import Flask, request
from telegram import Update, Bot
from telegram.ext import Dispatcher, CommandHandler, MessageHandler, filters
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
PUBLIC_URL = os.getenv("PUBLIC_URL")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot, None, workers=0, use_context=True)

app = Flask(__name__)

# Command handler
def start(update: Update, context):
    update.message.reply_text("Hello! Your bot is live.")

dp.add_handler(CommandHandler("start", start))

# Webhook route
@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), bot)
    dp.process_update(update)
    return "ok"

@app.route("/")
def index():
    return "Bot is running!"

if __name__ == "__main__":
    # Set webhook when running on Render
    bot.set_webhook(url=f"{PUBLIC_URL}/{BOT_TOKEN}")
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
