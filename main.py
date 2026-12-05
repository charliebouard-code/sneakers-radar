

import requests
import os

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

MARQUES = [
    "Nike",
    "Adidas",
    "New Balance",
    "Asics",
    "Jordan",
    "Puma",
    "Salomon",
    "Saucony",
    "On",
]

PRIX_MAX = 30

def envoyer_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": message
    }

    response = requests.post(url, json=data)
    print(response.json())

envoyer_message("🔥 Sneakers Radar est lancé ! 👟")

