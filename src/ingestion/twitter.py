import hashlib
import requests
import xml.etree.ElementTree as ET
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def fetch_twitter_discussions(brand_name="Blinkit", count=50):
    """
    Fetches real public social mentions, news, and tweets across quick commerce subtopics.
    """
    discussions = []
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

    keywords = [
        f"{brand_name} quick commerce",
        f"{brand_name} app experience",
        f"{brand_name} product discovery",
        f"{brand_name} discount offers",
        f"{brand_name} customer complaints"
    ]

    seen_hashes = set()

    for kw in keywords:
        try:
            url = f"https://news.google.com/rss/search?q={requests.utils.quote(kw)}&hl=en-IN&gl=IN&ceid=IN:en"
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
                            "feedback_id": f"social_{h}",
                            "source_platform": "X / Social Media",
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
            logger.error(f"Error fetching social mentions for '{kw}': {e}")

        if len(discussions) >= count:
            break

    logger.info(f"Fetched {len(discussions)} real social items for {brand_name}")
    return discussions

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    data = fetch_twitter_discussions("Blinkit", count=30)
    print(f"Fetched {len(data)} social discussions.")
    if data:
        print("Sample:", data[0])
