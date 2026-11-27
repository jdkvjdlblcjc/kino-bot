
import os
import json
from telegram import Update
from telegram.ext import (
    ApplicationBuilder, CommandHandler,
    MessageHandler, ContextTypes, filters
)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])
FILE = "movies.json"

def load_movies():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_movies(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 KINO BOTGA XUSH KELIBSIZ!\n\n"
        "Kinoni ko'rish uchun uning kodini yuboring."
    )

async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    if not update.message.video or not context.args:
        await update.message.reply_text(
            "Videoga caption yozing: /add 101"
        )
        return

    movies = load_movies()
    code = context.args[0]
    movies[code] = update.message.video.file_id
    save_movies(movies)

    await update.message.reply_text(
        f"✅ {code} kodi bilan kino saqlandi!"
    )

async def find_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    code = update.message.text.strip()
    movies = load_movies()

    if code in movies:
        await update.message.reply_video(
            movies[code],
            caption=f"🎬 Kino kodi: {code}"
        )
    else:
        await update.message.reply_text(
            "❌ Bunday kino kodi topilmadi."
        )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, find_movie))
    app.add_handler(MessageHandler(filters.VIDEO, add))
    app.run_polling()

if __name__ == "__main__":
    main()
  
