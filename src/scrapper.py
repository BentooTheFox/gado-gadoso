import bs4
import requests
import datetime
import json
from pathlib import Path
import random

try:
    import safety
except:
    from . import safety


logger = safety._setup_logger()

DAY_KEY = "day"
NIGHT_KEY = "night"
DOWNLOADED_PHRASES_FILE = Path(__file__).parents[1] / "usr" / "love_addon_phrases.json"
DOWNLOADED_PHRASES_FILE.parent.mkdir(exist_ok=True)
DOWNLOADED_PHRASES_FILE.touch()


day_urls = [
    "https://www.pensador.com/bom_dia_amor_mensagens/",
    "https://www.pensador.com/bom_dia_meu_amor/",
    "https://www.pensador.com/frases_de_bom_dia_amor/",
    "https://www.pensador.com/frases_motivacionais/",
]

night_urls = [
    "https://www.pensador.com/boa_noite_meu_amor/",
    "https://www.pensador.com/boa_noite_amor_mensagens_apaixonadas/",
    "https://www.pensador.com/mensagens_de_boa_noite_amor/",
    "https://www.pensador.com/frases_curtas_de_motivacao/",
]

class Love:
    def __init__(self):
        self.phrases: dict = {}
        try:
            self.phrases = self.use_local_data()
            return
        except:
            print("Baixando...")
            self.phrases = self.download()



    @safety.run_function
    def use_local_data(self):
        with open(DOWNLOADED_PHRASES_FILE, encoding="UTF-8", mode="r") as F:
            data = json.load(F)
            logger.info("Usando dados baixados.")
            print("Usando dados baixados.")
            return { DAY_KEY: data[DAY_KEY],
                     NIGHT_KEY: data[NIGHT_KEY]}





    @safety.run_function
    def scrap(self, url):
        logger.info(f"Iniciado raspagem em: {url}")
        result = []
        pagina = requests.get(url).content
        soup = bs4.BeautifulSoup( pagina, features="html.parser")
        
        div_list = soup.find_all(
            "div", attrs = {"class": "callout"}
        )

        [result.append(tag.find("p").string) for tag in div_list]

        logger.info(f"{len(result)} frases encontradas.")

        return result




    @safety.run_function
    def multi_scrap(self, url_list: list):
        logger.info(f"Multi-raspagem no conjunto: {url_list}")
        result = []
        [result.extend(self.scrap(url)) for url in url_list]

        return result




    @safety.run_function
    def download(self):
        logger.info("Baixando frases...")

        cool_set = [ (DAY_KEY, day_urls), (NIGHT_KEY, night_urls) ]
        download_dict = { key: self.multi_scrap(liyst) for key, liyst in cool_set}

        with open(DOWNLOADED_PHRASES_FILE, "w", encoding="UTF-8") as F:
            json.dump(download_dict, F)
            logger.info("Download completo!")
            return download_dict




    @safety.run_function
    def choose_phrase(self):
        HOUR = datetime.datetime.now().hour
        adequate_phrase_category = DAY_KEY if 0 < HOUR <= 13 else NIGHT_KEY
        return random.choice(self.phrases[adequate_phrase_category])