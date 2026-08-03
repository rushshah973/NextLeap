import logging
from typing import List, Dict, Any

from src.ingestion.harvester import DataHarvester
from src.preprocessing import preprocess_dataset
from src.agents import ExtractionAgent, ClusteringEngine, SynthesisAgent, ValidationAgent, OpportunityAgent
from src.db.database import save_feedback_items, save_insights_data, init_db
import config

logger = logging.getLogger(__name__)

def run_customer_discovery_pipeline(brands: List[str] = None, count_per_channel: int = 50) -> Dict[str, Any]:
    """
    Master Orchestration Engine for the AI-Powered Customer Discovery System:
    1. Real Data Ingestion
    2. Privacy & Relevance Preprocessing
    3. Attribute & Intent Extraction
    4. Dense Vector Embedding & HDBSCAN Semantic Clustering
    5. Cluster Summarization, Medoid Quote Selection & Persona Synthesis
    6. Cross-Platform Validation & Confidence Scoring
    7. Product Opportunity Backlog Synthesis
    8. Database Persistence
    """
    logger.info("==================================================================")
    logger.info("STARTING BLINKIT CUSTOMER DISCOVERY PIPELINE")
    logger.info("==================================================================")

    init_db()

    target_brands = brands or config.ECOSYSTEM_BRANDS

    # Step 1: Real Data Ingestion
    logger.info(f"Step 1/8: Ingesting real public feedback across brands: {target_brands}")
    harvester = DataHarvester(brands=target_brands)
    raw_feedback = harvester.run_ingestion(count_per_channel=count_per_channel)
    logger.info(f"Ingested {len(raw_feedback)} raw customer feedback entries.")

    if not raw_feedback:
        logger.warning("No raw feedback collected. Pipeline aborted.")
        return {"status": "error", "message": "No raw data collected."}

    # Step 2: Preprocessing & Privacy Cleaning
    logger.info("Step 2/8: Preprocessing, relevance filtering, and PII scrubbing...")
    clean_feedback = preprocess_dataset(raw_feedback)
    logger.info(f"Retained {len(clean_feedback)} clean, business-relevant, anonymized feedback items.")

    # Step 3: Feature, Sentiment & Intent Extraction
    logger.info("Step 3/8: Extracting product categories, sentiment polarity, and intent tags...")
    extractor = ExtractionAgent()
    enriched_feedback = extractor.enrich_dataset(clean_feedback)

    # Step 4: Vector Embedding & HDBSCAN Semantic Clustering
    logger.info("Step 4/8: Generating vector embeddings, 2D UMAP projection, and HDBSCAN clustering...")
    clustering = ClusteringEngine()
    clustered_items, cluster_map = clustering.cluster_feedback(enriched_feedback)

    # Save processed feedback items to DB
    save_feedback_items(clustered_items)

    # Step 5: Cluster Summarization & Persona Synthesis
    logger.info("Step 5/8: Summarizing topic cluster themes and synthesizing customer personas...")
    synthesizer = SynthesisAgent()
    raw_clusters = []
    for cid, items in cluster_map.items():
        if items:
            raw_clusters.append(synthesizer.summarize_cluster(cid, items))
    
    personas = synthesizer.generate_personas()

    # Step 6: Cross-Platform Validation & Confidence Scoring
    logger.info("Step 6/8: Scoring cross-platform confidence and validating themes...")
    validator = ValidationAgent()
    validated_clusters = validator.validate_all_clusters(raw_clusters, len(clean_feedback))

    # Step 7: Product Opportunity Backlog Generation
    logger.info("Step 7/8: Generating prioritized Product Opportunity Backlog for Blinkit PMs...")
    opp_agent = OpportunityAgent()
    opportunities = opp_agent.generate_opportunities(validated_clusters)

    # Step 8: Persistence
    logger.info("Step 8/8: Persisting clusters, personas, and product backlog to database...")
    save_insights_data(validated_clusters, personas, opportunities)

    summary = {
        "status": "success",
        "raw_feedback_count": len(raw_feedback),
        "clean_feedback_count": len(clean_feedback),
        "clusters_count": len(validated_clusters),
        "personas_count": len(personas),
        "opportunities_count": len(opportunities)
    }

    logger.info("==================================================================")
    logger.info("PIPELINE EXECUTION COMPLETE")
    logger.info(f"Raw Feedback: {summary['raw_feedback_count']} | Clean Relevant: {summary['clean_feedback_count']}")
    logger.info(f"Clusters: {summary['clusters_count']} | Personas: {summary['personas_count']} | Opportunities: {summary['opportunities_count']}")
    logger.info("==================================================================")

    return summary

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    res = run_customer_discovery_pipeline(brands=["Blinkit"], count_per_channel=20)
    print("Pipeline Execution Summary:", res)
