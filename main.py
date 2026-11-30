import os
import time
import requests
from src import safety
from src import scrapper

safety._setup_logger()

gado_gadoso = scrapper.Love()

CHAT_ID = os.getenv("CHAT_ID")
BOT_TOKEN = os.getenv("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

if BOT_TOKEN and CHAT_ID:
    while True:
        post_data = {
            "text": gado_gadoso.choose_phrase(),
            "chat_id": CHAT_ID }
        # Ao executar o arquivo, envia-se uma mensagem.
        # main.py foi feito para ser acionado por Cron Job externo.
        requests.post(URL, post_data)
        time.sleep(3600*1.5)