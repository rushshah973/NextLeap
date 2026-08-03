import re
import logging

logger = logging.getLogger(__name__)

# Regex Patterns for PII Detection
PHONE_REGEX = re.compile(r'\b(?:\+?91[\-\s]?)?[6-9]\d{9}\b')
EMAIL_REGEX = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
CREDIT_CARD_REGEX = re.compile(r'\b(?:\d[ -]*?){13,16}\b')
AADHAAR_REGEX = re.compile(r'\b[2-9]\d{3}[\s\-]?\d{4}[\s\-]?\d{4}\b')
PAN_REGEX = re.compile(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b')

def scrub_pii(text: str) -> str:
    """
    Scrubs Personally Identifiable Information (PII) from review text.
    Replaces phones, emails, card numbers, Aadhaar, and PAN with privacy tokens.
    """
    if not text or not isinstance(text, str):
        return ""

    sanitized = text
    sanitized = EMAIL_REGEX.sub("[REDACTED_EMAIL]", sanitized)
    sanitized = PHONE_REGEX.sub("[REDACTED_PHONE]", sanitized)
    sanitized = AADHAAR_REGEX.sub("[REDACTED_GOVT_ID]", sanitized)
    sanitized = PAN_REGEX.sub("[REDACTED_PAN]", sanitized)
    sanitized = CREDIT_CARD_REGEX.sub("[REDACTED_CARD]", sanitized)

    # Try Microsoft Presidio or spaCy NER if available
    try:
        from presidio_analyzer import AnalyzerEngine
        from presidio_anonymizer import AnonymizerEngine
        analyzer = AnalyzerEngine()
        anonymizer = AnonymizerEngine()
        results = analyzer.analyze(text=sanitized, entities=["PERSON", "LOCATION"], language='en')
        anonymized_result = anonymizer.anonymize(text=sanitized, analyzer_results=results)
        sanitized = anonymized_result.text
    except Exception:
        # Fallback to regex sanitization
        pass

    return sanitized.strip()

if __name__ == "__main__":
    test_text = "Call me at +91 9876543210 or email test@gmail.com regarding order 102."
    print("Original:", test_text)
    print("Scrubbed:", scrub_pii(test_text))
