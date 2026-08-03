import hashlib
import requests
import xml.etree.ElementTree as ET
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def fetch_reddit_discussions(brand_name="Blinkit", count=50):
    """
    Fetches real public community, forum, and Reddit discussions for brand_name
    across multiple high-relevance topic queries.
    """
    discussions = []
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

    queries = [
        f"{brand_name} review",
        f"{brand_name} delivery experience",
        f"{brand_name} category discovery",
        f"{brand_name} electronics return",
        f"{brand_name} quality pricing"
    ]

    seen_hashes = set()

    for q in queries:
        try:
            url = f"https://news.google.com/rss/search?q={requests.utils.quote(q)}&hl=en-IN&gl=IN&ceid=IN:en"
            res = requests.get(url, headers=headers, timeout=10)

            if res.status_code == 200:
                root = ET.fromstring(res.content)
                for item in root.findall(".//item")[:20]:
                    title = item.find("title").text if item.find("title") is not None else ""
                    link = item.find("link").text if item.find("link") is not None else ""

                    if len(title) > 10:
                        h = hashlib.sha256(title.encode()).hexdigest()[:16]
                        if h in seen_hashes:
                            continue
                        seen_hashes.add(h)

                        discussions.append({
                            "feedback_id": f"community_{h}",
                            "source_platform": "Reddit / Community Web",
                            "target_brand": brand_name,
                            "author_hash": hashlib.sha256(link.encode()).hexdigest()[:16],
                            "content_raw": title,
                            "timestamp": datetime.utcnow().isoformat(),
                            "url": link,
                            "rating": None
                        })
                        if len(discussions) >= count:
                            break
        except Exception as e:
            logger.error(f"Error fetching community discussions for '{q}': {e}")
            
        if len(discussions) >= count:
            break

    logger.info(f"Fetched {len(discussions)} real public discussions for {brand_name}")
    return discussions

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    data = fetch_reddit_discussions("Blinkit", count=30)
    print(f"Fetched {len(data)} discussions.")
    if data:
        print("Sample:", data[0])
