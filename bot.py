import json
from telegram.ext import Application, CommandHandler

# Cargar clave desde config.json
with open("config.json") as f:
    config = json.load(f)

TOKEN = config["TELEGRAM_BOT_TOKEN"]

async def start(update, context):
    await update.message.reply_text("Hola 👋, soy un bot automático.")

async def stock(update, context):
    await update.message.reply_text("Tenemos unidades disponibles ✅")

async def precio(update, context):
    await update.message.reply_text("El precio del producto es $59.000 💰")

async def horario(update, context):
    await update.message.reply_text("Atendemos de Lunes a Viernes de 9am a 6pm 🕒")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stock", stock))
    app.add_handler(CommandHandler("precio", precio))
    app.add_handler(CommandHandler("horario", horario))

    print("Bot iniciado ✅")
    app.run_polling()

if __name__ == "__main__":
    main()