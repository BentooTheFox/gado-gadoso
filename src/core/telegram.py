import time
import requests
from os import environ
from logging import info
from logging import error
from logging import warning

BOT_TOKEN = environ["BOT_TOKEN"]
SEND_MSG_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def enviar_telegram(chat_id: int, txt="hi", **kwargs):
    if not chat_id:
        warning("Telegram not sent, 'cause no chat_id providen")
        return

    while True:
        try:
            data = {"text": txt, "chat_id": chat_id}

            if kwargs:
                data.update(kwargs)
                info(f"Applyed custom params: '{kwargs=}'")

            post_result = requests.post(SEND_MSG_URL, data=data)
            print("Sent") if post_result.ok else print("Ops")
            info("Message send successfully!")

            break

        except ConnectionResetError:
            warning("Conexão cancelada à força, tentando novamente em 10 segundos.")
            time.sleep(10)
            continue

        except Exception as e:
            error(f"Um erro desconhecido ocorreu!\nErr: {e}")
            break


if __name__ == "__main__":
    # from safety import _setup_logger, run_function
    # from logging import DEBUG
    # from pathlib import Path
    # from json import load
    
    # USER_FILE = Path().parent / "user_info.json"
    # USER_FILE.touch()

    # with open(USER_FILE, "r") as f:
    #     file: dict = load(f)

    # CHAT_ID = file.get("chat_id")
    # print("ur chatid:", CHAT_ID)

    # _setup_logger(level=DEBUG)

    # @run_function
    # def safe_run_telegram_send(c_id):
    #     print("Chat id in testinger:", c_id)
    #     enviar_telegram(c_id)

    # safe_run_telegram_send(CHAT_ID)

    from file_system import get_chat_id
    enviar_telegram(get_chat_id())