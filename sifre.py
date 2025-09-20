from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import random
def generate_password(uzunluk=5):
    characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    return ''.join(random.choice(characters) for _ in range(uzunluk))
async def sifre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    password = generate_password()
    await update.message.reply_text(f"Oluşturulan şifre: {password}")

    # Bot tokenınızı buraya ekleyin
TOKEN = "Buraya tokeninizi yazınız"
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("sifre", sifre))
print("Bot başlatıldı...")
app.run_polling()
