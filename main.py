import qrcode
from io import BytesIO
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔹 Bot tokenini shu yerga yozing
BOT_TOKEN = "8339642076:AAFB3dEFEcO3R81Rge-Ex8jCxiLQnJCLTUU"

# /start komandasi uchun
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! 👋\nMenga biror link yuboring, men sizga QR kod tayyorlab beraman!"
    )

# QR kod yasovchi funksiya
async def create_qr(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # QR kod generatsiya qilish
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    # Rasmini xotirada saqlash
    bio = BytesIO()
    bio.name = "qrcode.png"
    img.save(bio, "PNG")
    bio.seek(0)

    # Foydalanuvchiga yuborish
    await update.message.reply_photo(photo=bio, caption="✅ Sizning QR kodingiz tayyor!")

# Asosiy funksiya
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handlerlar
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, create_qr))

    print("🤖 Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()