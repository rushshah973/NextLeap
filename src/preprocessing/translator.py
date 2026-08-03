import logging

logger = logging.getLogger(__name__)

# Common Hinglish words mapping for standardization
HINGLISH_DICTIONARY = {
    "accha": "good",
    "achha": "good",
    "bahut": "very",
    "bohot": "very",
    "kharab": "bad",
    "bekar": "useless",
    "jaldi": "fast",
    "late": "delayed",
    "paisa": "money",
    "paise": "money",
    "samaajh": "understand",
    "mats": "don't",
    "chahiye": "need"
}

def detect_language(text: str) -> str:
    """Detects text language using langdetect."""
    try:
        from langdetect import detect
        return detect(text)
    except Exception:
        return "en"

def normalize_hinglish(text: str) -> str:
    """Replaces common Hinglish keywords with English equivalents."""
    words = text.split()
    normalized_words = [HINGLISH_DICTIONARY.get(w.lower(), w) for w in words]
    return " ".join(normalized_words)

def translate_and_normalize(text: str) -> str:
    """
    Standardizes review text into clean English.
    """
    if not text:
        return ""

    lang = detect_language(text)
    normalized_text = normalize_hinglish(text)
    return normalized_text.strip()

if __name__ == "__main__":
    test_text = "Bahut achha product delivery service, bohot fast hai."
    print("Original:", test_text)
    print("Translated/Normalized:", translate_and_normalize(test_text))
