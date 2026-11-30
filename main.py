from src.core import file_system
from src.core import telegram
from src.core import scrapper
from src.core import safety
from time import sleep

INTERVAL = 60*10

safety._setup_logger()
love_messenger = scrapper.Love()
CHAT_ID = file_system.get_chat_id()
RUN = True

while RUN:
    try:
        sleep(INTERVAL)
        ph = love_messenger.choose_phrase()
        telegram.enviar_telegram(CHAT_ID, txt=ph)

    except KeyboardInterrupt:
        print("--- MENU ---")
        print("0 - Sair")
        print("1 - Ajustar tempo")

        while True:
            try:
                match int(input(">>> ")):
                    case 0:
                        RUN = False
                        break

                    case 1:
                        INTERVAL = int(input("Novo intervalo (em segundos): "))
                        print("Atualizado.")
                        break
            except:
                continue
