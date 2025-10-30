import os
import telebot
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID_SEGURO = os.getenv("CHAT_ID") 
bot = telebot.TeleBot(BOT_TOKEN)

# ✅ Recebe mensagens no chat e verifica se é um token
@bot.message_handler(func=lambda m: True)
def receber_token(message):
    if str(message.chat.id) != CHAT_ID_SEGURO:
        bot.reply_to(message, "❌ Acesso negado.")
        return

    texto = message.text.strip()
    if texto.startswith("ey") and "." in texto:
        with open("token.txt", "w") as f:
            f.write(texto)
        bot.reply_to(message, "✅ Novo token salvo com sucesso!")
    else:
        bot.reply_to(message, "⚠️ Isso não parece um token válido.")

def start_telegram_bot():
    print("🤖 Bot Telegram iniciado...")
    bot.polling(non_stop=True)
