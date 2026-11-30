from json import load
from pathlib import Path

USER_FILE = "user_info.json"
USER_FILE_PATH = Path(__file__).parents[1] / "usr" / USER_FILE
print(f"curpath: {USER_FILE_PATH}")


def get_chat_id():
    with open(USER_FILE_PATH, "r") as f:
        file = load(f)
        chat_id = file.get("chat_id")

        # if not chat_id:
        #     print("Vá ao bot @rawdatabot no Telegram e ative-o, o chat id que ele te der cole abaixo:")
        #     chat_id = input("Seu chat id >> ")
        #     if not chat_id:
        #         print("Cancelado.")
        #         exit()
        
        return chat_id


get_chat_id()