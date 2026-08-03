import logging
from typing import List, Dict, Any
from src.ingestion.play_store import fetch_play_store_reviews
from src.ingestion.app_store import fetch_app_store_reviews
from src.ingestion.reddit import fetch_reddit_discussions
from src.ingestion.twitter import fetch_twitter_discussions
import config

logger = logging.getLogger(__name__)

class DataHarvester:
    """
    Orchestrates multi-channel real data collection for Blinkit and Quick Commerce ecosystem.
    Strictly ingests real public customer feedback across multiple platforms and queries.
    """
    
    def __init__(self, brands: List[str] = None):
        self.target_brand = config.TARGET_BRAND
        self.brands = brands or config.ECOSYSTEM_BRANDS

    def run_ingestion(self, count_per_channel: int = 100) -> List[Dict[str, Any]]:
        """
        Executes deep real data collection across Play Store, App Store, Reddit, and X/Twitter.
        """
        all_feedback = []
        logger.info(f"Starting deep real data harvesting for brands: {self.brands}")

        for brand in self.brands:
            logger.info(f"Harvesting feedback for brand: {brand}")
            
            # 1. Google Play Store Reviews (Multi-Strategy)
            ps_reviews = fetch_play_store_reviews(brand_name=brand, count=count_per_channel)
            all_feedback.extend(ps_reviews)

            # 2. Apple App Store Reviews
            as_reviews = fetch_app_store_reviews(brand_name=brand, count=count_per_channel)
            all_feedback.extend(as_reviews)

            # 3. Community / Reddit Public Discussions
            reddit_posts = fetch_reddit_discussions(brand_name=brand, count=min(count_per_channel, 50))
            all_feedback.extend(reddit_posts)

            # 4. X / Twitter / Social Mentions
            social_posts = fetch_twitter_discussions(brand_name=brand, count=min(count_per_channel, 50))
            all_feedback.extend(social_posts)

        # Deduplicate raw items by feedback_id
        unique_feedback = {}
        for item in all_feedback:
            fid = item.get("feedback_id")
            if fid and fid not in unique_feedback:
                unique_feedback[fid] = item

        result_list = list(unique_feedback.values())
        logger.info(f"Total unique real feedback items harvested: {len(result_list)}")
        return result_list

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    harvester = DataHarvester()
    data = harvester.run_ingestion(count_per_channel=100)
    print(f"\n=======================================================")
    print(f"SUCCESS: Harvested {len(data)} REAL public customer reviews/discussions.")
    print(f"=======================================================")
    if data:
        print("\nSample Real Customer Reviews:")
        for idx, sample in enumerate(data[:3], 1):
            print(f"\n[{idx}] Platform: {sample['source_platform']} | Brand: {sample['target_brand']}")
            print(f"    Rating: {sample.get('rating')}")
            print(f"    Content: {sample['content_raw'][:150]}...")
            print(f"    URL: {sample['url']}")
