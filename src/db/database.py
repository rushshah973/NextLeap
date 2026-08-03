import logging
from typing import List, Dict, Any
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import config

logger = logging.getLogger(__name__)

engine = create_engine(
    config.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in config.DATABASE_URL else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Dependency for obtaining a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database tables."""
    try:
        import src.db.models  # noqa: F401
        Base.metadata.create_all(bind=engine)
        logger.info(f"Database initialized successfully at: {config.DB_PATH}")
    except Exception as e:
        logger.warning(f"Database initialization warning (e.g. read-only filesystem): {e}")

def save_feedback_items(items: List[Dict[str, Any]]) -> int:
    """Saves or updates feedback items in the database."""
    from src.db.models import Feedback
    init_db()
    db = SessionLocal()
    saved_count = 0
    
    try:
        for item in items:
            fid = item.get("feedback_id")
            if not fid:
                continue
                
            existing = db.query(Feedback).filter(Feedback.feedback_id == fid).first()
            if existing:
                # Update clean fields
                existing.content_clean = item.get("content_clean", existing.content_clean)
                existing.sentiment_score = item.get("sentiment_score", existing.sentiment_score)
                existing.sentiment_label = item.get("sentiment_label", existing.sentiment_label)
                existing.intent_tag = item.get("intent_tag", existing.intent_tag)
                existing.product_category = item.get("product_category", existing.product_category)
                existing.cluster_id = item.get("cluster_id", existing.cluster_id)
                existing.umap_x = item.get("umap_x", existing.umap_x)
                existing.umap_y = item.get("umap_y", existing.umap_y)
            else:
                new_fb = Feedback(
                    feedback_id=fid,
                    source_platform=item.get("source_platform", "Unknown"),
                    target_brand=item.get("target_brand", config.TARGET_BRAND),
                    author_hash=item.get("author_hash"),
                    content_raw=item.get("content_raw", ""),
                    content_clean=item.get("content_clean", item.get("content_raw", "")),
                    language=item.get("language", "en"),
                    sentiment_score=item.get("sentiment_score", 0.0),
                    sentiment_label=item.get("sentiment_label", "Neutral"),
                    intent_tag=item.get("intent_tag"),
                    product_category=item.get("product_category"),
                    url=item.get("url"),
                    cluster_id=item.get("cluster_id"),
                    umap_x=item.get("umap_x"),
                    umap_y=item.get("umap_y")
                )
                db.add(new_fb)
                saved_count += 1
        db.commit()
        logger.info(f"Database: Saved {saved_count} new feedback entries.")
    except Exception as e:
        db.rollback()
        logger.error(f"Error saving feedback to database: {e}")
    finally:
        db.close()
        
    return saved_count

def save_insights_data(clusters: List[Dict[str, Any]], personas: List[Dict[str, Any]], opportunities: List[Dict[str, Any]]):
    """Saves synthesized clusters, personas, and product opportunities into DB."""
    import json
    from src.db.models import TopicCluster, CustomerPersona, ProductOpportunity
    init_db()
    db = SessionLocal()

    try:
        # 1. Clear old clusters, personas, and opportunities for fresh pipeline run
        db.query(ProductOpportunity).delete()
        db.query(CustomerPersona).delete()
        db.query(TopicCluster).delete()
        db.commit()

        # 2. Save Topic Clusters
        cluster_id_mapping = {}
        for c in clusters:
            tc = TopicCluster(
                theme_title=c.get("theme_title", "General Cluster"),
                theme_description=c.get("theme_description", ""),
                category_context=c.get("category_context", "General Quick Commerce"),
                feedback_count=c.get("feedback_count", 0),
                cross_platform_score=c.get("cross_platform_score", 0.0),
                confidence_score=c.get("confidence_score", 0.0),
                primary_friction_type=c.get("primary_friction_type", "")
            )
            db.add(tc)
            db.flush()
            cluster_id_mapping[c.get("cluster_id")] = tc.id

        # 3. Save Personas
        for p in personas:
            cp = CustomerPersona(
                persona_id=p.get("persona_id"),
                persona_name=p.get("persona_name"),
                description=p.get("description"),
                key_traits=json.dumps(p.get("key_traits", [])),
                primary_barriers=json.dumps(p.get("primary_barriers", [])),
                target_categories=json.dumps(p.get("target_categories", []))
            )
            db.add(cp)

        # 4. Save Product Opportunities
        for opp in opportunities:
            orig_cid = opp.get("cluster_id")
            mapped_cid = cluster_id_mapping.get(orig_cid) if orig_cid in cluster_id_mapping else None

            po = ProductOpportunity(
                opportunity_id=opp.get("opportunity_id"),
                title=opp.get("title"),
                target_category=opp.get("target_category"),
                friction_summary=opp.get("friction_summary"),
                proposed_solution=opp.get("proposed_solution"),
                confidence_score=opp.get("confidence_score", 0.0),
                impact_rating=opp.get("impact_rating", "Medium"),
                effort_rating=opp.get("effort_rating", "Medium"),
                supporting_quotes_json=json.dumps(opp.get("supporting_quotes", [])),
                cluster_id=mapped_cid
            )
            db.add(po)

        db.commit()
        logger.info(f"Database: Saved {len(clusters)} clusters, {len(personas)} personas, and {len(opportunities)} opportunities.")
    except Exception as e:
        db.rollback()
        logger.error(f"Error saving insights to database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
