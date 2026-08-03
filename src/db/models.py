from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from src.db.database import Base

class Feedback(Base):
    __tablename__ = "customer_feedback"

    feedback_id = Column(String(64), primary_key=True, index=True)
    source_platform = Column(String(32), nullable=False, index=True)
    target_brand = Column(String(32), nullable=False, index=True)
    author_hash = Column(String(64), nullable=True)
    content_raw = Column(Text, nullable=False)
    content_clean = Column(Text, nullable=False)
    language = Column(String(10), default="en")
    sentiment_score = Column(Float, default=0.0)
    sentiment_label = Column(String(16), default="Neutral")
    intent_tag = Column(String(32), nullable=True, index=True)
    product_category = Column(String(64), nullable=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    url = Column(Text, nullable=True)
    
    cluster_id = Column(Integer, ForeignKey("topic_clusters.id"), nullable=True)
    umap_x = Column(Float, nullable=True)
    umap_y = Column(Float, nullable=True)

    cluster = relationship("TopicCluster", back_populates="feedback_items")

    def to_dict(self):
        return {
            "feedback_id": self.feedback_id,
            "source_platform": self.source_platform,
            "target_brand": self.target_brand,
            "content_clean": self.content_clean,
            "sentiment_score": self.sentiment_score,
            "sentiment_label": self.sentiment_label,
            "intent_tag": self.intent_tag,
            "product_category": self.product_category,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "url": self.url,
            "cluster_id": self.cluster_id,
            "umap_x": self.umap_x,
            "umap_y": self.umap_y
        }


class TopicCluster(Base):
    __tablename__ = "topic_clusters"

    id = Column(Integer, primary_key=True, autoincrement=True)
    theme_title = Column(String(128), nullable=False)
    theme_description = Column(Text, nullable=False)
    category_context = Column(String(64), nullable=True, index=True)
    feedback_count = Column(Integer, default=0)
    cross_platform_score = Column(Float, default=0.0)
    confidence_score = Column(Float, default=0.0)
    primary_friction_type = Column(String(32), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    feedback_items = relationship("Feedback", back_populates="cluster")
    opportunities = relationship("ProductOpportunity", back_populates="cluster")

    def to_dict(self):
        return {
            "id": self.id,
            "theme_title": self.theme_title,
            "theme_description": self.theme_description,
            "category_context": self.category_context,
            "feedback_count": self.feedback_count,
            "cross_platform_score": self.cross_platform_score,
            "confidence_score": self.confidence_score,
            "primary_friction_type": self.primary_friction_type,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }


class CustomerPersona(Base):
    __tablename__ = "customer_personas"

    persona_id = Column(String(32), primary_key=True, index=True)
    persona_name = Column(String(64), nullable=False)
    description = Column(Text, nullable=False)
    key_traits = Column(Text, nullable=True)       # Stored as JSON string
    primary_barriers = Column(Text, nullable=True) # Stored as JSON string
    target_categories = Column(Text, nullable=True)# Stored as JSON string
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        import json
        return {
            "persona_id": self.persona_id,
            "persona_name": self.persona_name,
            "description": self.description,
            "key_traits": json.loads(self.key_traits) if self.key_traits else [],
            "primary_barriers": json.loads(self.primary_barriers) if self.primary_barriers else [],
            "target_categories": json.loads(self.target_categories) if self.target_categories else [],
            "created_at": self.created_at.isoformat() if self.created_at else None
        }


class ProductOpportunity(Base):
    __tablename__ = "product_opportunities"

    opportunity_id = Column(String(64), primary_key=True, index=True)
    title = Column(String(128), nullable=False)
    target_category = Column(String(64), nullable=False, index=True)
    friction_summary = Column(Text, nullable=False)
    proposed_solution = Column(Text, nullable=False)
    confidence_score = Column(Float, default=0.0)
    impact_rating = Column(String(16), default="Medium")
    effort_rating = Column(String(16), default="Medium")
    supporting_quotes_json = Column(Text, nullable=True) # Stored as JSON string
    
    cluster_id = Column(Integer, ForeignKey("topic_clusters.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    cluster = relationship("TopicCluster", back_populates="opportunities")

    def to_dict(self):
        import json
        return {
            "opportunity_id": self.opportunity_id,
            "title": self.title,
            "target_category": self.target_category,
            "friction_summary": self.friction_summary,
            "proposed_solution": self.proposed_solution,
            "confidence_score": self.confidence_score,
            "impact_rating": self.impact_rating,
            "effort_rating": self.effort_rating,
            "supporting_quotes": json.loads(self.supporting_quotes_json) if self.supporting_quotes_json else [],
            "cluster_id": self.cluster_id,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
