import bs4
import requests
import logging
import datetime
import json
from pathlib import Path
import random

DAY_KEY = "day"
NIGHT_KEY = "night"
DOWNLOADED_PHRASES_FILE = Path(__file__).parents[1] / "usr" / "love_addon_phrases.json"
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

chars = characters_that_markdownV2_had_difficulty_to_read = [
    "_",
    "*",
    "[",
    "]",
    "(",
    ")",
    "~",
    "`",
    ">",
    "#",
    "+",
    "-",
    "=",
    "|",
    "{",
    "}",
    ".",
    "!",
]


# region Love
class Love:
    def __init__(self):
        logging.info("[Addon Love: ON]")
        self.phrases: dict = {}

        try:
            with open(DOWNLOADED_PHRASES_FILE, encoding="UTF-8", mode="r") as F:
                data = json.load(F)
                for k in [NIGHT_KEY, DAY_KEY]:
                    self.phrases.update({k: data[k]})
                logging.info("Using downloaded data.")
                print("Local data.")
                return
        except:
            print("Downloading....")
            self.download()

    def scrap(self, url):
        logging.info(f"Starting scrap on {url}")
        soup = bs4.BeautifulSoup(
            markup=requests.get(url).content, features="html.parser"
        )

        result = []
        div_list = soup.find_all("div", attrs={"class": "callout"})
        logging.debug("Looking all divs with bs4's soup.")

        for tag in div_list:
            tx = tag.find("p").string
            result.append(tx)

        logging.info(len(result), "phrases found.")
        return result

    def multi_scrap(self, url_list: list):
        result = []
        logging.info(f"Multi scrapping for: {url_list}")

        for url in url_list:
            result.extend(self.scrap(url))
        return result

    def download(self):
        logging.info("Downloading phrases...")
        download_dict = {}
        for key, liyst in [
            (DAY_KEY, day_urls),
            (NIGHT_KEY, night_urls),
        ]:
            download_dict[key] = self.multi_scrap(liyst)

        with open(DOWNLOADED_PHRASES_FILE, "w", encoding="UTF-8") as F:
            json.dump(download_dict, F)
            logging.info("Download completed!")

    def choose_phrase(self):
        HOUR = datetime.datetime.now().hour
        adequate_phrase_category = NIGHT_KEY
        if 0 < HOUR <= 13:
            adequate_phrase_category = DAY_KEY

        phrase = random.choice(self.phrases[adequate_phrase_category])
        return phrase


if __name__ == "__main__":
    # from safety import _setup_logger

    # _setup_logger()

    print(Love().choose_phrase())
