import numpy as np
import logging
from typing import List, Dict, Any, Tuple
import config

logger = logging.getLogger(__name__)

class ClusteringEngine:
    """
    Vector Embedding & Semantic Clustering Engine.
    Computes vector embeddings, projects 2D UMAP coordinates, and clusters reviews.
    """

    def __init__(self, model_name: str = None):
        self.model_name = model_name or config.EMBEDDING_MODEL_NAME
        self._model = None

    def _get_model(self):
        if self._model is None:
            try:
                from sentence_transformers import SentenceTransformer
                self._model = SentenceTransformer(self.model_name)
            except Exception as e:
                logger.warning(f"Could not load SentenceTransformer ({e}). Using TF-IDF vectorizer fallback.")
                self._model = "fallback"
        return self._model

    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generates dense vector embeddings for input texts."""
        model = self._get_model()
        if model != "fallback":
            return model.encode(texts, show_progress_bar=False)
        else:
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.decomposition import TruncatedSVD
            vec = TfidfVectorizer(stop_words='english', max_features=100)
            X = vec.fit_transform(texts)
            n_comp = min(15, X.shape[1] - 1) if X.shape[1] > 1 else 1
            svd = TruncatedSVD(n_components=n_comp, random_state=42)
            return svd.fit_transform(X.toarray())

    def cluster_feedback(self, feedback_list: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[int, List[Dict[str, Any]]]]:
        """
        Embeds, projects to 2D UMAP, and clusters feedback items using HDBSCAN / Sklearn.
        Returns (enriched_feedback_with_umap_and_cluster, cluster_id_map).
        """
        if not feedback_list:
            return [], {}

        texts = [item.get("content_clean") or item.get("content_raw", "") for item in feedback_list]
        embeddings = self.generate_embeddings(texts)

        n_samples = len(texts)

        # 1. 2D UMAP / SVD Projection for UI Scatter Plot
        try:
            import umap
            reducer = umap.UMAP(n_neighbors=min(config.UMAP_N_NEIGHBORS, n_samples - 1) if n_samples > 2 else 2,
                                n_components=2,
                                min_dist=config.UMAP_MIN_DIST,
                                random_state=42)
            umap_coords = reducer.fit_transform(embeddings)
        except Exception:
            from sklearn.decomposition import TruncatedSVD
            svd = TruncatedSVD(n_components=2, random_state=42)
            umap_coords = svd.fit_transform(embeddings)

        # 2. HDBSCAN Density Clustering / Agglomerative Fallback
        cluster_labels = np.zeros(n_samples, dtype=int)
        try:
            import hdbscan
            min_csize = min(config.HDBSCAN_MIN_CLUSTER_SIZE, max(2, n_samples // 3))
            clusterer = hdbscan.HDBSCAN(min_cluster_size=min_csize, min_samples=1)
            cluster_labels = clusterer.fit_predict(embeddings)
        except Exception:
            from sklearn.cluster import AgglomerativeClustering
            n_clusters = max(1, min(5, n_samples // 4))
            clusterer = AgglomerativeClustering(n_clusters=n_clusters)
            cluster_labels = clusterer.fit_predict(embeddings)

        # 3. Attach UMAP coords and Cluster IDs to Feedback Items
        clustered_items = []
        cluster_map = {}

        for idx, item in enumerate(feedback_list):
            updated_item = dict(item)
            c_id = int(cluster_labels[idx])
            x_val = round(float(umap_coords[idx][0]), 4)
            y_val = round(float(umap_coords[idx][1]), 4)

            updated_item["cluster_id"] = c_id
            updated_item["umap_x"] = x_val
            updated_item["umap_y"] = y_val

            clustered_items.append(updated_item)

            if c_id not in cluster_map:
                cluster_map[c_id] = []
            cluster_map[c_id].append(updated_item)

        logger.info(f"Clustering Engine Completed: Processed {n_samples} items into {len(cluster_map)} topic clusters.")
        return clustered_items, cluster_map

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    engine = ClusteringEngine()
    samples = [
        {"content_clean": "I ordered electronics on Blinkit but received a defective box and no return option."},
        {"content_clean": "Fast delivery of groceries and fresh milk every morning."},
        {"content_clean": "Prices for fresh vegetables are high, recommendation widget is useless."}
    ]
    items, cmap = engine.cluster_feedback(samples)
    print(f"Clustered into {len(cmap)} clusters.")
    print("Sample Clustered Item:", items[0])
