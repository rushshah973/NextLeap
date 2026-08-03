import logging
from typing import List, Dict, Any

from src.preprocessing.relevance_filter import filter_business_relevant_feedback
from src.preprocessing.deduplicator import deduplicate_feedback
from src.preprocessing.pii_scrubber import scrub_pii
from src.preprocessing.translator import translate_and_normalize, detect_language

logger = logging.getLogger(__name__)

def preprocess_dataset(raw_feedback_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Full Preprocessing & Privacy Pipeline:
    1. Filter out non-relevant low-information reviews ("Good app", "Bad").
    2. Deduplicate exact and fuzzy duplicates.
    3. Scrub PII (phones, emails, IDs, names).
    4. Normalize Hinglish and clean text schemas.
    """
    logger.info(f"Starting Preprocessing Pipeline on {len(raw_feedback_list)} raw items...")

    # Step 1: Business Relevance Filter
    relevant_items = filter_business_relevant_feedback(raw_feedback_list)

    # Step 2: Deduplication
    unique_items = deduplicate_feedback(relevant_items)

    # Step 3: PII Scrubbing & Text Cleaning
    processed_dataset = []
    for item in unique_items:
        raw_text = item.get("content_raw", "")
        
        # Scrub PII
        sanitized_text = scrub_pii(raw_text)
        
        # Translate / Normalize
        clean_text = translate_and_normalize(sanitized_text)
        lang = detect_language(clean_text)

        # Build clean item
        cleaned_item = dict(item)
        cleaned_item["content_clean"] = clean_text
        cleaned_item["language"] = lang
        processed_dataset.append(cleaned_item)

    logger.info(f"Preprocessing Pipeline Finished: {len(processed_dataset)} clean, business-relevant, anonymized reviews ready for AI Analysis.")
    return processed_dataset

__all__ = [
    "preprocess_dataset",
    "filter_business_relevant_feedback",
    "deduplicate_feedback",
    "scrub_pii",
    "translate_and_normalize"
]
