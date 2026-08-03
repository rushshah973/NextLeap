import re
import logging
from typing import List, Dict, Any
import config

logger = logging.getLogger(__name__)

# Category Keyword Mapping
CATEGORY_PATTERNS = {
    "Groceries & Fresh": [r"\bgrocery\b", r"\bgroceries\b", r"\bvegetable", r"\bfruit", r"\bdairy\b", r"\bmilk\b", r"\batta\b", r"\brice\b", r"\boil\b", r"\bveggies\b"],
    "Snacks & Beverages": [r"\bsnack", r"\bchip", r"\bchips\b", r"\bdrink", r"\bdrinks\b", r"\bcoke\b", r"\bpepsi\b", r"\bjuice\b", r"\bchocolate", r"\biscuits\b", r"\btea\b", r"\bcoffee\b"],
    "Household & Cleaning": [r"\bhousehold\b", r"\bdetergent\b", r"\bcleaner\b", r"\bsoap\b", r"\btissue\b", r"\bwiper\b", r"\bmop\b", r"\bkitchen towel\b"],
    "Beauty & Personal Care": [r"\bbeauty\b", r"\bshampoo\b", r"\bconditioner\b", r"\bface wash\b", r"\blotion\b", r"\bmakeup\b", r"\bskincare\b", r"\bperfume\b"],
    "Electronics & Appliances": [r"\belectronic", r"\belectronics\b", r"\bcharger\b", r"\bcable\b", r"\bheadphone", r"\bearbuds\b", r"\badapter\b", r"\bpower bank\b", r"\btrimmer\b", r"\bappliance\b"],
    "Stationery & Office": [r"\bstationery\b", r"\bpen\b", r"\bpencil\b", r"\bnotebook\b", r"\bpaper\b", r"\bstapler\b", r"\btape\b", r"\bfile\b"],
    "Home & Kitchen": [r"\bhome\b", r"\bkitchen\b", r"\butensil", r"\bpan\b", r"\bcontainer\b", r"\bbottle\b", r"\bglass\b", r"\bplate\b"],
    "Toys & Games": [r"\btoy\b", r"\btoys\b", r"\bgame\b", r"\bgames\b", r"\bpuzzle\b", r"\bdoll\b", r"\bboard game\b"],
    "Pet Care": [r"\bpet\b", r"\bdog\b", r"\bcat\b", r"\bpedigree\b", r"\bwhiskas\b", r"\bkibble\b"]
}

# Intent Keyword Mapping
INTENT_PATTERNS = {
    "Return Complaint": [r"\breturn\b", r"\breplacement\b", r"\brefund\b", r"\bdefective\b", r"\bdamaged\b", r"\bwrong item\b"],
    "Trust Deficit": [r"\btrust\b", r"\bfake\b", r"\boriginal\b", r"\bguarantee\b", r"\bquality issue\b", r"\bexpired\b"],
    "Price / Deal Seeking": [r"\bprice\b", r"\bcost\b", r"\bexpensive\b", r"\bdiscount\b", r"\boffer\b", r"\bcoupon\b", r"\bdeal\b", r"\bcheap\b"],
    "Category Exploration": [r"\bnew category\b", r"\bfirst time\b", r"\btry\b", r"\bexplore\b", r"\bdiscovered\b", r"\bother items\b"],
    "Habit Re-order": [r"\bdaily\b", r"\beveryday\b", r"\brepeat\b", r"\breorder\b", r"\b routine\b", r"\b regular\b"],
    "UI / Discovery Friction": [r"\bsearch\b", r"\bui\b", r"\bux\b", r"\bcatalog\b", r"\bnavigation\b", r"\bfilter\b", r"\bcannot find\b"]
}

class ExtractionAgent:
    """
    Extracts product categories, sentiment polarity, and customer intent signals
    from cleaned review text.
    """

    def extract_category(self, text: str) -> str:
        """Determines the primary product category mentioned in the review."""
        for category, patterns in CATEGORY_PATTERNS.items():
            for pat in patterns:
                if re.search(pat, text, re.IGNORECASE):
                    return category
        return "General Quick Commerce"

    def extract_intent(self, text: str) -> str:
        """Determines the customer intent tag."""
        for intent, patterns in INTENT_PATTERNS.items():
            for pat in patterns:
                if re.search(pat, text, re.IGNORECASE):
                    return intent
        return "General Feedback"

    def analyze_sentiment(self, text: str) -> tuple:
        """
        Computes sentiment polarity score (-1.0 to +1.0) and label.
        Uses NLTK VADER / TextBlob or rule-based fallback.
        """
        pos_words = ["fast", "good", "great", "excellent", "love", "amazing", "best", "convenient", "fresh", "quick", "helpful", "superb"]
        neg_words = ["bad", "worst", "slow", "damaged", "fake", "terrible", "fraud", "scam", "useless", "missing", "delay", "defective", "expensive", "unhelpful", "poor"]

        lower_text = text.lower()
        pos_count = sum(1 for w in pos_words if w in lower_text)
        neg_count = sum(1 for w in neg_words if w in lower_text)

        if pos_count + neg_count == 0:
            return 0.0, "Neutral"

        score = (pos_count - neg_count) / max(pos_count + neg_count, 1)
        score = round(max(-1.0, min(1.0, score)), 2)

        if score > 0.15:
            label = "Positive"
        elif score < -0.15:
            label = "Negative"
        else:
            label = "Neutral"

        return score, label

    def enrich_feedback_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """Enriches a single cleaned feedback item with category, sentiment, and intent."""
        text = item.get("content_clean") or item.get("content_raw", "")
        
        category = self.extract_category(text)
        intent = self.extract_intent(text)
        score, label = self.analyze_sentiment(text)

        enriched = dict(item)
        enriched["product_category"] = category
        enriched["intent_tag"] = intent
        enriched["sentiment_score"] = score
        enriched["sentiment_label"] = label
        return enriched

    def enrich_dataset(self, feedback_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Enriches an entire dataset of feedback items."""
        enriched_items = [self.enrich_feedback_item(item) for item in feedback_list]
        logger.info(f"Extraction Agent Enriched {len(enriched_items)} feedback items.")
        return enriched_items

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    agent = ExtractionAgent()
    sample = {"content_clean": "I ordered headphones on Blinkit but received a defective box and no return option."}
    res = agent.enrich_feedback_item(sample)
    print("Enriched Sample:", res)
