from typing import Dict
from config.constants import LANGUAGES


translations: Dict[str, Dict[str, str]] = {
    "en": {
        "welcome": "Welcome",
        "choose_language": "Choose your language",
        "menu_title": "Menu",
        "back": "Back",
        "help": "Use commands or the menu to navigate.",
        "status_active": "Your premium is active until {date}",
        "status_inactive": "You do not have an active subscription.",
        "plans_prompt": "Select a plan",
        "upload_screenshot": "Upload payment screenshot within 5 minutes",
        "payment_expired": "Time expired. Start payment again.",
        "support": "Contact support",
        "rate_limited": "You're sending messages too fast.",
        "link_blocked": "Links are not allowed.",
        "language_set": "Language updated to {lang}",
    },
    "hi": {
        "welcome": "स्वागत है",
        "choose_language": "अपनी भाषा चुनें",
        "menu_title": "मेनू",
        "back": "वापस",
        "help": "कमांड या मेनू का उपयोग करें।",
        "status_active": "आपकी प्रीमियम {date} तक सक्रिय है",
        "status_inactive": "आपके पास सक्रिय सदस्यता नहीं है।",
        "plans_prompt": "एक प्लान चुनें",
        "upload_screenshot": "5 मिनट के भीतर स्क्रीनशॉट अपलोड करें",
        "payment_expired": "समय समाप्त। भुगतान फिर से शुरू करें।",
        "support": "सपोर्ट से संपर्क करें",
        "rate_limited": "आप बहुत तेज़ी से संदेश भेज रहे हैं।",
        "link_blocked": "लिंक अनुमति नहीं है।",
        "language_set": "{lang} भाषा सेट की गई",
    },
    "bn": {
        "welcome": "স্বাগতম",
        "choose_language": "আপনার ভাষা নির্বাচন করুন",
        "menu_title": "মেনু",
        "back": "পেছনে",
        "help": "কমান্ড বা মেনু ব্যবহার করুন।",
        "status_active": "আপনার প্রিমিয়াম {date} পর্যন্ত সক্রিয়",
        "status_inactive": "আপনার সক্রিয় সাবস্ক্রিপশন নেই।",
        "plans_prompt": "একটি প্ল্যান নির্বাচন করুন",
        "upload_screenshot": "৫ মিনিটের মধ্যে স্ক্রিনশট আপলোড করুন",
        "payment_expired": "সময় শেষ। পেমেন্ট আবার শুরু করুন।",
        "support": "সাপোর্টে যোগাযোগ করুন",
        "rate_limited": "আপনি খুব দ্রুত বার্তা পাঠাচ্ছেন।",
        "link_blocked": "লিংক অনুমোদিত নয়।",
        "language_set": "{lang} ভাষা সেট করা হয়েছে",
    },
}


def t(key: str, lang: str = "en", **kwargs) -> str:
    d = translations.get(lang, translations["en"])
    s = d.get(key, translations["en"].get(key, key))
    return s.format(**kwargs)


def language_label(code: str) -> str:
    return LANGUAGES.get(code, code)
