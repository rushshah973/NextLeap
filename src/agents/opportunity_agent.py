import hashlib
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

# Strategic Product Solution Mapping
SOLUTION_TEMPLATES = {
    "Return Complaint": {
        "title": "Clear Return/Replacement Guarantee Badge on Non-Grocery PDPs",
        "solution": "Add a prominent 7-Day Replacement & Easy Return badge on Product Detail Pages (PDPs) for Electronics, Home, and Beauty items to eliminate post-purchase risk hesitancy.",
        "impact": "High",
        "effort": "Low"
    },
    "Trust Deficit": {
        "title": "Verified User Reviews & Authenticity Badging on High-Margin Categories",
        "solution": "Display verified user ratings, real customer product photographs, and Brand Authenticity certificates directly on non-grocery product listings.",
        "impact": "High",
        "effort": "Medium"
    },
    "Price / Deal Seeking": {
        "title": "Low-Cost Category Trial Packs & First-Time Exploration Bundles",
        "solution": "Introduce ₹49–₹99 sample trial packs and automatic 20% first-time category exploration discounts at checkout to encourage initial trial.",
        "impact": "High",
        "effort": "Medium"
    },
    "Category Exploration": {
        "title": "Contextual Cross-Category Checkout Nudges & AI Discovery Widgets",
        "solution": "Implement smart cart add-on recommendations (e.g. suggesting battery accessories when buying groceries for home) on checkout screens.",
        "impact": "Medium",
        "effort": "Medium"
    },
    "UI / Discovery Friction": {
        "title": "Visual Category Onboarding & Enhanced App Navigation Tiles",
        "solution": "Redesign app home screen navigation tabs with high-contrast category discovery tiles and instant category search filters.",
        "impact": "Medium",
        "effort": "High"
    }
}

class OpportunityAgent:
    """
    Translates validated friction clusters into structured Product Opportunity Backlog items for Blinkit PMs.
    """

    def generate_opportunities(self, validated_clusters: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Maps validated clusters to actionable product recommendations."""
        opportunities = []

        for idx, cluster in enumerate(validated_clusters, 1):
            friction_type = cluster.get("primary_friction_type", "Category Exploration")
            category = cluster.get("category_context", "General Quick Commerce")
            confidence = cluster.get("confidence_score", 75.0)
            quotes = cluster.get("verbatim_quotes", [])
            cid = cluster.get("cluster_id", idx)

            template = SOLUTION_TEMPLATES.get(friction_type, SOLUTION_TEMPLATES["Category Exploration"])
            
            # Generate guaranteed unique opportunity ID
            seed = f"{template['title']}_{category}_{cid}_{idx}"
            opp_id = f"opp_{cid}_{hashlib.sha256(seed.encode()).hexdigest()[:10]}"

            opportunities.append({
                "opportunity_id": opp_id,
                "title": template["title"],
                "target_category": category,
                "friction_summary": cluster.get("theme_description", f"Customer friction regarding {friction_type} in {category}."),
                "proposed_solution": template["solution"],
                "confidence_score": confidence,
                "impact_rating": template["impact"],
                "effort_rating": template["effort"],
                "supporting_quotes": quotes,
                "cluster_id": cid
            })

        logger.info(f"Opportunity Agent generated {len(opportunities)} unique product backlog items.")
        return opportunities

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    agent = OpportunityAgent()
    sample_validated = [{
        "cluster_id": 1,
        "primary_friction_type": "Return Complaint",
        "category_context": "Electronics & Appliances",
        "confidence_score": 92.5,
        "theme_description": "Customers hesitate to buy electronics without clear replacement terms.",
        "verbatim_quotes": ["Returned charger was not accepted."]
    }]
    opps = agent.generate_opportunities(sample_validated)
    print("Generated Opportunity ID:", opps[0]["opportunity_id"])
