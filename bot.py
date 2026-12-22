import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN belum diatur. Masukkan token sebagai environment variable di hosting.")

def kategori(n: int) -> str:
    return "KECIL" if n in (1, 2, 3) else "BESAR"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎲 Selamat datang di Bot Dadu!\n\n"
        "Aturan:\n"
        "• KECIL = 1, 2, 3\n"
        "• BESAR = 4, 5, 6\n\n"
        "Perintah:\n"
        "/roll — lempar dadu virtual\n"
        "/aturan — lihat aturan\n"
        "/help — bantuan\n\n"
        "Bot ini hanya untuk hiburan. Tidak ada taruhan, deposit, transfer uang, "
        "atau penarikan uang."
    )

async def aturan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📘 ATURAN DADU\n"
        "🎲 KECIL: angka 1–3\n"
        "🎲 BESAR: angka 4–6\n"
        "Setiap lemparan menghasilkan angka acak dari 1 sampai 6.\n"
        "Tidak menggunakan uang atau taruhan."
    )

async def roll(update: Update, context: ContextTypes.DEFAULT_TYPE):
    n = random.randint(1, 6)
    label = kategori(n)
    await update.message.reply_text(
        f"🎲 Hasil dadu: {n}\n"
        f"Kategori: {'🟦' if label == 'KECIL' else '🟥'} {label}"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("aturan", aturan))
    app.add_handler(CommandHandler("roll", roll))
    app.add_handler(CommandHandler("help", help_cmd))
    print("Bot aktif. Tekan Ctrl+C untuk berhenti.")
    app.run_polling()

if __name__ == "__main__":
    main()
