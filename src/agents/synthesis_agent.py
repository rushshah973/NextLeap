import json
import logging
from typing import List, Dict, Any, Tuple
import config

logger = logging.getLogger(__name__)

# Core Customer Personas for Quick Commerce
DEFAULT_PERSONAS = [
    {
        "persona_id": "habit_shopper",
        "persona_name": "Habit & Routine Shopper",
        "description": "Re-orders a fixed daily or weekly list of grocery essentials (milk, eggs, bread, snacks) with minimal app browsing or exploration.",
        "key_traits": ["High repeat frequency", "Zero app exploration", "Low cart variation", "Time-sensitive"],
        "primary_barriers": ["Lack of awareness of non-grocery categories", "UI navigation defaults to habit items", "No incentive to explore"],
        "target_categories": ["Groceries & Fresh", "Snacks & Beverages"]
    },
    {
        "persona_id": "deal_seeker",
        "persona_name": "Price-Sensitive & Deal Seeker",
        "description": "Motivated by discounts, promotional bundles, cashback offers, and low-cost trial packs before testing unfamiliar categories.",
        "key_traits": ["Deal-driven", "Compares prices across apps", "High discount sensitivity", "Trial-oriented"],
        "primary_barriers": ["Perceived high prices in secondary categories", "Lack of trial discounts", "Delivery fee friction"],
        "target_categories": ["Household & Cleaning", "Beauty & Personal Care", "Snacks & Beverages"]
    },
    {
        "persona_id": "convenience_shopper",
        "persona_name": "Convenience-First Shopper",
        "description": "Values 10-minute ultra-fast delivery and frictionless checkout above brand preference or minor price differences.",
        "key_traits": ["Speed-focused", "Impulse purchaser", "High urban mobility", "Low price sensitivity"],
        "primary_barriers": ["Uncertain delivery times for non-grocery items", "Lack of instant stock visibility"],
        "target_categories": ["Electronics & Appliances", "Stationery & Office", "Home & Kitchen"]
    },
    {
        "persona_id": "family_buyer",
        "persona_name": "Family & Bulk Buyer",
        "description": "Planned household decision-maker purchasing monthly staples and household supplies with strict quality and freshness standards.",
        "key_traits": ["Planned purchasing", "High average order value (AOV)", "Quality-focused", "Brand loyal"],
        "primary_barriers": ["Lack of detailed product specs / PDPs", "Concerns over fresh produce quality & returns"],
        "target_categories": ["Groceries & Fresh", "Household & Cleaning", "Home & Kitchen"]
    },
    {
        "persona_id": "premium_buyer",
        "persona_name": "Premium & Artisanal Buyer",
        "description": "Quality-conscious user seeking gourmet, organic, imported, or specialty items who values social proof and verified reviews.",
        "key_traits": ["High willingness to pay", "Brand conscious", "Seeks verified reviews", "Social proof driven"],
        "primary_barriers": ["Lack of user reviews and real product images on PDPs", "Brand authenticity doubt"],
        "target_categories": ["Beauty & Personal Care", "Home & Kitchen", "Groceries & Fresh"]
    },
    {
        "persona_id": "experimenter",
        "persona_name": "Category Experimenter",
        "description": "Early adopter enthusiastic about trying newly launched app categories (electronics, toys, apparel) if return policy trust exists.",
        "key_traits": ["High app exploration", "Early adopter", "High curiosity", "Feature curious"],
        "primary_barriers": ["Strict or unclear return / replacement policies on non-grocery items", "Lack of trust"],
        "target_categories": ["Electronics & Appliances", "Toys & Games", "Stationery & Office"]
    }
]

class SynthesisAgent:
    """
    Synthesizes cluster themes, selects verbatim customer quotes,
    and generates customer personas.
    """

    def summarize_cluster(self, cluster_id: int, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Summarizes a cluster into a TopicCluster entity with verbatim customer quotes."""
        if not items:
            return {}

        # 1. Determine dominant category context and friction
        categories = [it.get("product_category", "") for it in items if it.get("product_category")]
        intents = [it.get("intent_tag", "") for it in items if it.get("intent_tag")]
        
        from collections import Counter
        cat_counts = Counter(categories)
        intent_counts = Counter(intents)

        primary_category = cat_counts.most_common(1)[0][0] if cat_counts else "General Quick Commerce"
        primary_friction = intent_counts.most_common(1)[0][0] if intent_counts else "General Friction"

        # 2. Derive theme title & description
        theme_title = f"{primary_friction} in {primary_category}"
        theme_description = f"Cluster of {len(items)} customer feedback entries focusing on {primary_friction.lower()} when buying {primary_category.lower()} items."

        # 3. Select top 3 verbatim customer quotes
        # Sort items by content length to pick rich, informative quotes
        sorted_items = sorted(items, key=lambda x: len(x.get("content_clean", "")), reverse=True)
        quotes = [it.get("content_clean") for it in sorted_items[:3] if it.get("content_clean")]

        # 4. Count platforms involved
        platforms = set(it.get("source_platform", "") for it in items)
        cross_platform_score = min(1.0, len(platforms) / 3.0)

        return {
            "cluster_id": cluster_id,
            "theme_title": theme_title,
            "theme_description": theme_description,
            "category_context": primary_category,
            "feedback_count": len(items),
            "primary_friction_type": primary_friction,
            "cross_platform_score": round(cross_platform_score, 2),
            "verbatim_quotes": quotes,
            "items": items
        }

    def generate_personas(self) -> List[Dict[str, Any]]:
        """Returns the synthesized customer personas."""
        return DEFAULT_PERSONAS

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    agent = SynthesisAgent()
    sample_items = [
        {"content_clean": "Electronics replacement process is unclear.", "product_category": "Electronics & Appliances", "intent_tag": "Return Complaint", "source_platform": "PlayStore"},
        {"content_clean": "I received broken charger and no refund option.", "product_category": "Electronics & Appliances", "intent_tag": "Return Complaint", "source_platform": "Reddit"}
    ]
    theme = agent.summarize_cluster(1, sample_items)
    print("Summarized Theme:", theme["theme_title"])
    print("Quotes:", theme["verbatim_quotes"])
