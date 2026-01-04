import os
from dotenv import load_dotenv


class Env:
    def __init__(self):
        load_dotenv()
        self.BOT_TOKEN = os.getenv("BOT_TOKEN", "")
        self.ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip().isdigit()]
        self.PORT = int(os.getenv("PORT", "8000"))
        self.SUPPORT_BOT_USERNAME = os.getenv("SUPPORT_BOT_USERNAME", "")
        self.PAYMENT_QR_VALUE = os.getenv("PAYMENT_QR_VALUE", "upi://pay?pa=example@upi&pn=Premium")
        self.LINK_FILTER_ENABLED = os.getenv("LINK_FILTER_ENABLED", "false").lower() == "true"
        self.DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "en")
