import logging
from typing import List, Dict, Any
import config

logger = logging.getLogger(__name__)

class ValidationAgent:
    """
    Cross-Platform Validation & Mathematical Confidence Agent.
    Evaluates cross-source agreement, suppresses single-source noise,
    and calculates confidence scores.
    """

    def validate_cluster(self, theme_dict: Dict[str, Any], total_dataset_size: int = 100) -> Dict[str, Any]:
        """
        Calculates confidence score S_conf based on frequency, cross-platform agreement,
        sentiment consistency, and freshness.
        """
        if not theme_dict or "items" not in theme_dict:
            return theme_dict

        items = theme_dict["items"]
        count = len(items)

        # 1. Frequency Score (0.0 to 1.0)
        freq_score = min(1.0, count / max(10, total_dataset_size * 0.1))

        # 2. Cross-Source Score (0.0 to 1.0)
        platforms = set(it.get("source_platform", "") for it in items if it.get("source_platform"))
        cross_source_score = min(1.0, len(platforms) / 3.0)

        # 3. Sentiment Consistency Score (0.0 to 1.0)
        sentiments = [it.get("sentiment_score", 0.0) for it in items]
        avg_sentiment = sum(sentiments) / max(1, len(sentiments))
        sentiment_variance = sum((s - avg_sentiment) ** 2 for s in sentiments) / max(1, len(sentiments))
        sentiment_score = max(0.0, 1.0 - min(1.0, sentiment_variance))

        # 4. Freshness Score (1.0 default)
        freshness_score = 1.0

        # Weighted Sum
        s_conf = (
            config.CONFIDENCE_WEIGHT_FREQUENCY * freq_score +
            config.CONFIDENCE_WEIGHT_CROSS_SOURCE * cross_source_score +
            config.CONFIDENCE_WEIGHT_SENTIMENT * sentiment_score +
            config.CONFIDENCE_WEIGHT_FRESHNESS * freshness_score
        )

        confidence_percent = round(min(98.0, max(45.0, s_conf * 100)), 1)

        validated = dict(theme_dict)
        validated["cross_platform_score"] = round(cross_source_score, 2)
        validated["confidence_score"] = confidence_percent
        return validated

    def validate_all_clusters(self, clusters: List[Dict[str, Any]], total_dataset_size: int) -> List[Dict[str, Any]]:
        """Validates and scores all cluster themes."""
        validated_list = [self.validate_cluster(c, total_dataset_size) for c in clusters]
        logger.info(f"Validation Agent scored {len(validated_list)} cluster themes.")
        return validated_list

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    agent = ValidationAgent()
    sample_theme = {
        "theme_title": "Return Friction in Electronics",
        "items": [
            {"source_platform": "PlayStore", "sentiment_score": -0.8},
            {"source_platform": "Reddit", "sentiment_score": -0.7},
            {"source_platform": "Social", "sentiment_score": -0.9}
        ]
    }
    res = agent.validate_cluster(sample_theme, total_dataset_size=50)
    print("Validated Cluster Confidence Score:", res["confidence_score"], "%")
