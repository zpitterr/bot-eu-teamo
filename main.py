import telegram
from datetime import datetime
import schedule
import time
import os

TOKEN = os.getenv("8346013661:AAFKZzy6DT6yKRPLN0pVEm2NTlHOjQ5oTdc")
GROUP_ID = int(os.getenv("-1003225714805"))

bot = telegram.Bot(token=TOKEN)

def enviar_mensagem():
    hoje = datetime.now().strftime('%d/%m/%Y')
    mensagem = f"Eu Te Amo muito. ❤️ Hoje é {hoje}"
    bot.send_message(chat_id=GROUP_ID, text=mensagem)

schedule.every().day.at("00:00").do(enviar_mensagem)

while True:
    schedule.run_pending()
    time.sleep(60)