import hashlib
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

# Package IDs for Quick Commerce apps on Google Play Store
PLAY_STORE_APP_MAP = {
    "Blinkit": "com.grofers.customerapp",
    "Zepto": "com.zepto.shopping",
    "Instamart": "in.swiggy.android",
    "BigBasket": "com.bigbasket.mobileapp",
    "Amazon Fresh": "com.amazon.mShop.android.shopping"
}

def fetch_play_store_reviews(brand_name="Blinkit", count=150, lang="en", country="in"):
    """
    Fetches real customer reviews from Google Play Store for the specified brand across
    multiple sorting strategies (MOST_RELEVANT & NEWEST) for high topic coverage.
    """
    app_id = PLAY_STORE_APP_MAP.get(brand_name, "com.grofers.customerapp")
    reviews_data = []

    try:
        from google_play_scraper import Sort, reviews
        
        # Strategy 1: Fetch MOST_RELEVANT reviews
        rel_results, _ = reviews(
            app_id,
            lang=lang,
            country=country,
            sort=Sort.MOST_RELEVANT,
            count=count // 2
        )
        
        # Strategy 2: Fetch NEWEST reviews
        new_results, _ = reviews(
            app_id,
            lang=lang,
            country=country,
            sort=Sort.NEWEST,
            count=count // 2
        )

        all_results = rel_results + new_results
        seen_ids = set()

        for item in all_results:
            review_text = item.get("content", "").strip()
            if not review_text or len(review_text) < 10:
                continue
                
            review_id = item.get("reviewId") or hashlib.sha256(f"{app_id}_{review_text}".encode()).hexdigest()[:16]
            if review_id in seen_ids:
                continue
            seen_ids.add(review_id)

            author_name = item.get("userName", "Anonymous")
            author_hash = hashlib.sha256(author_name.encode()).hexdigest()[:16]
            at_time = item.get("at") or datetime.utcnow()
            rating = item.get("score", 0)

            reviews_data.append({
                "feedback_id": f"playstore_{review_id}",
                "source_platform": "Google Play Store",
                "target_brand": brand_name,
                "author_hash": author_hash,
                "content_raw": review_text,
                "timestamp": at_time.isoformat() if isinstance(at_time, datetime) else str(at_time),
                "url": f"https://play.google.com/store/apps/details?id={app_id}&reviewId={review_id}",
                "rating": rating
            })
            
        logger.info(f"Successfully fetched {len(reviews_data)} real reviews from Google Play Store for {brand_name}")
        
    except Exception as e:
        logger.error(f"Error scraping Play Store for {brand_name}: {e}")

    return reviews_data

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    data = fetch_play_store_reviews("Blinkit", count=100)
    print(f"Fetched {len(data)} Play Store reviews.")
    if data:
        print("Sample:", data[0])
