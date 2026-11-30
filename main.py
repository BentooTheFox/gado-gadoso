import os
import requests
from src import safety
from src import scrapper

safety._setup_logger()

gado_gadoso = scrapper.Love()
frase = gado_gadoso.choose_phrase()

CHAT_ID = os.getenv("CHAT_ID")
BOT_TOKEN = os.getenv("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

if BOT_TOKEN and CHAT_ID:
    post_data = { "text": frase, "chat_id": CHAT_ID }
    requests.post(URL, post_data)

else:
    safety.logger.warning("Mensagem não enviada; porque as variáveis de ambiente não foram satisfeitas.")