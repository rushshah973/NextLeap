import re
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Business Goal Keywords related to Category Exploration, Product Discovery, Trust & Friction
RELEVANCE_KEYWORDS = [
    # Product Categories
    "category", "categories", "grocery", "groceries", "snack", "snacks", "beverage", "beverages",
    "electronics", "beauty", "personal care", "household", "cleaning", "home", "kitchen",
    "stationery", "office", "toy", "toys", "appliance", "appliances", "vegetable", "fruit", "dairy",
    
    # Discovery & Navigation
    "search", "find", "finds", "browse", "browsing", "recommendation", "recommendations", "suggest",
    "catalog", "item", "items", "product", "products", "brand", "brands", "ui", "ux", "banner",
    "option", "options", "variety", "choice", "choices", "detail", "description",
    
    # Shopping Behavior & Trial Triggers
    "buy", "buying", "purchase", "order", "orders", "reorder", "repeat", "habit", "routine",
    "explore", "exploring", "try", "trying", "new", "experiment", "discover", "discovery",
    "price", "prices", "pricing", "cost", "cheap", "expensive", "discount", "discounts",
    "offer", "offers", "deal", "deals", "coupon", "bundle", "pack", "trial", "sample",
    
    # Adoption Barriers & Information Needs
    "return", "returns", "replacement", "refund", "trust", "fake", "original", "authentic",
    "quality", "review", "reviews", "rating", "ratings", "image", "images", "photo",
    "information", "policy", "guarantee", "damaged", "defective", "wrong", "missing"
]

RELEVANCE_PATTERN = re.compile(r'\b(' + '|'.join(RELEVANCE_KEYWORDS) + r')\b', re.IGNORECASE)

def is_business_relevant(text: str) -> bool:
    """
    Evaluates whether a customer review is relevant to Blinkit's strategic business goal
    (cross-category exploration, product discovery, friction, trust, pricing, UI/UX).
    Filters out 1-2 word generic reviews like 'Good app', 'Bad', 'Ok'.
    """
    if not text or not isinstance(text, str):
        return False

    cleaned_text = text.strip()
    
    # Filter out very short or low-information noise (< 4 words)
    words = cleaned_text.split()
    if len(words) < 4:
        return False
        
    # Check for presence of business-relevant keywords
    if RELEVANCE_PATTERN.search(cleaned_text):
        return True

    # If length >= 12 words, consider it informative feedback
    if len(words) >= 12:
        return True

    return False


def filter_business_relevant_feedback(feedback_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Filters a dataset of raw feedback items, keeping only business-relevant reviews.
    """
    relevant_items = []
    filtered_out_count = 0

    for item in feedback_list:
        raw_content = item.get("content_raw", "")
        if is_business_relevant(raw_content):
            relevant_items.append(item)
        else:
            filtered_out_count += 1

    logger.info(f"Relevance Filtering Complete: Retained {len(relevant_items)} relevant reviews (Filtered out {filtered_out_count} low-information items).")
    return relevant_items

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    sample_reviews = [
        {"content_raw": "Good app"},
        {"content_raw": "Worst app ever"},
        {"content_raw": "I love buying snacks on Blinkit but I wish they had clear return policies for electronic accessories."},
        {"content_raw": "Prices for fresh vegetables are high, plus recommendation widget is useless."}
    ]
    res = filter_business_relevant_feedback(sample_reviews)
    print(f"Retained {len(res)} / {len(sample_reviews)} items:")
    for r in res:
        print(" -", r["content_raw"])
