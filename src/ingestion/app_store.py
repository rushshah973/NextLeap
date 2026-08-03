import hashlib
import requests
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

APP_STORE_ID_MAP = {
    "Blinkit": {"app_name": "blinkit-grocery-in-10-minutes", "app_id": 383582455},
    "Zepto": {"app_name": "zepto-10-min-grocery-delivery", "app_id": 1575397985},
    "Instamart": {"app_name": "swiggy-food-grocery-delivery", "app_id": 989580829},
    "BigBasket": {"app_name": "bigbasket-online-grocery", "app_id": 660421715}
}

def fetch_app_store_reviews(brand_name="Blinkit", count=50, country="in"):
    """
    Fetches real customer reviews from Apple App Store via iTunes RSS feed.
    """
    info = APP_STORE_ID_MAP.get(brand_name, APP_STORE_ID_MAP["Blinkit"])
    app_id = info["app_id"]
    reviews_data = []

    try:
        url = f"https://itunes.apple.com/{country}/rss/customerreviews/id={app_id}/sortBy=mostRecent/json"
        headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            feed = response.json().get("feed", {})
            entries = feed.get("entry", [])
            
            if isinstance(entries, dict):
                entries = [entries]

            for entry in entries:
                if not isinstance(entry, dict):
                    continue
                
                # Extract text from content or title/summary
                content_obj = entry.get("content", {})
                title_obj = entry.get("title", {})
                summary_obj = entry.get("summary", {})

                text_content = ""
                if isinstance(content_obj, dict) and "label" in content_obj:
                    text_content = content_obj["label"]
                elif isinstance(summary_obj, dict) and "label" in summary_obj:
                    text_content = summary_obj["label"]
                elif isinstance(title_obj, dict) and "label" in title_obj:
                    text_content = title_obj["label"]

                text_content = text_content.strip()
                if not text_content or len(text_content) < 5:
                    continue

                review_id = hashlib.sha256(text_content.encode()).hexdigest()[:16]
                author_name = "Anonymous"
                if "author" in entry and isinstance(entry["author"], dict):
                    author_name = entry["author"].get("name", {}).get("label", "Anonymous")

                author_hash = hashlib.sha256(author_name.encode()).hexdigest()[:16]
                rating_val = 0
                if "im:rating" in entry and isinstance(entry["im:rating"], dict):
                    r_str = entry["im:rating"].get("label", "0")
                    rating_val = int(r_str) if r_str.isdigit() else 0

                reviews_data.append({
                    "feedback_id": f"appstore_{review_id}",
                    "source_platform": "Apple App Store",
                    "target_brand": brand_name,
                    "author_hash": author_hash,
                    "content_raw": text_content,
                    "timestamp": datetime.utcnow().isoformat(),
                    "url": f"https://apps.apple.com/{country}/app/id{app_id}",
                    "rating": rating_val
                })
                
                if len(reviews_data) >= count:
                    break

        logger.info(f"Fetched {len(reviews_data)} real reviews from Apple App Store for {brand_name}")
        
    except Exception as e:
        logger.error(f"Error fetching App Store reviews for {brand_name}: {e}")

    return reviews_data

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    data = fetch_app_store_reviews("Blinkit", count=10)
    print(f"Fetched {len(data)} App Store reviews.")
    if data:
        print("Sample:", data[0])
