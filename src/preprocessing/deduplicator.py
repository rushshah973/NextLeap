import hashlib
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def compute_content_hash(text: str) -> str:
    """Computes SHA-256 hash of normalized text."""
    normalized = " ".join(text.lower().strip().split())
    return hashlib.sha256(normalized.encode('utf-8')).hexdigest()

def jaccard_similarity(str1: str, str2: str) -> float:
    """Calculates word-level Jaccard similarity between two strings."""
    set1 = set(str1.lower().split())
    set2 = set(str2.lower().split())
    if not set1 or not set2:
        return 0.0
    intersection = set1.intersection(set2)
    union = set1.union(set2)
    return len(intersection) / len(union)

def deduplicate_feedback(feedback_list: List[Dict[str, Any]], similarity_threshold: float = 0.85) -> List[Dict[str, Any]]:
    """
    Deduplicates feedback items using exact SHA-256 hash matching
    and fuzzy Jaccard similarity.
    """
    unique_items = []
    seen_hashes = set()
    duplicate_count = 0

    for item in feedback_list:
        content = item.get("content_raw", "")
        if not content:
            continue

        chash = compute_content_hash(content)
        if chash in seen_hashes:
            duplicate_count += 1
            continue

        # Check fuzzy similarity against already accepted items
        is_fuzzy_dup = False
        for accepted_item in unique_items[-100:]:  # Check sliding window of 100
            sim = jaccard_similarity(content, accepted_item.get("content_raw", ""))
            if sim >= similarity_threshold:
                is_fuzzy_dup = True
                duplicate_count += 1
                break

        if not is_fuzzy_dup:
            seen_hashes.add(chash)
            unique_items.append(item)

    logger.info(f"Deduplication Complete: Retained {len(unique_items)} unique items (Removed {duplicate_count} duplicates).")
    return unique_items

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    items = [
        {"content_raw": "Great service and fast delivery on groceries."},
        {"content_raw": "Great service and fast delivery on groceries."},
        {"content_raw": "Great service and fast delivery on groceries!"}
    ]
    res = deduplicate_feedback(items)
    print(f"Retained {len(res)} items from {len(items)}")
