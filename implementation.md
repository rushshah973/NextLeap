# Implementation Plan: AI-Powered Customer Discovery Engine for Blinkit

> **Target Product**: Blinkit Growth Team  
> **Platform**: Antigravity Platform  
> **Data Integrity Policy**: **Strict Real Reviews Only** — Exclusively authentic, publicly collected customer feedback is ingested and analyzed. No synthetic or generated reviews are used.  
> **Document Purpose**: Step-by-Step Production Implementation Blueprint  

---

## 1. Overview & Setup Objectives

This document details the step-by-step technical implementation plan for building the **AI-Powered Customer Discovery Engine** for Blinkit. The system ingests **real public reviews and discussions** across the quick-commerce landscape, cleans and anonymizes feedback, executes semantic vector clustering (UMAP + HDBSCAN), scores cross-platform confidence, synthesizes customer personas, and delivers an interactive UI dashboard for Blinkit Product Managers.

---

## 2. Environment Setup & Project Initialization

### 2.1 Technology Stack & Dependencies

* **Python Version**: Python 3.10+
* **Ingestion Libraries**: `google-play-scraper`, `app-store-scraper`, `praw` (Reddit API), `requests`, `beautifulsoup4`
* **NLP & Privacy**: `spacy` (`en_core_web_sm`), `presidio-analyzer`, `presidio-anonymizer`, `langdetect`
* **Vector & ML Engine**: `sentence-transformers`, `umap-learn`, `hdbscan`, `chromadb`, `numpy`, `pandas`
* **LLM & AI Orchestration**: `openai` / `google-genai` / `langchain`
* **Database & Web Server**: `sqlite3` / `sqlalchemy`, `fastapi`, `uvicorn`, `jinja2`
* **Frontend**: Vanilla HTML5, CSS3, JavaScript (ES6+), `Plotly.js` (UMAP cluster graph), `D3.js`

### 2.2 Project Directory Tree

```
Graduation Project/
├── Problemstatement.txt
├── problem.md
├── architecture.md
├── implementation.md
├── requirements.txt
├── .env.example
├── config.py
├── main.py
├── data/
│   ├── raw_feedback/
│   ├── vector_store/
│   └── discovery_engine.db
├── src/
│   ├── __init__.py
│   ├── db/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   └── models.py
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── harvester.py
│   │   ├── play_store.py
│   │   ├── app_store.py
│   │   ├── reddit.py
│   │   └── twitter.py
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   ├── pii_scrubber.py
│   │   ├── deduplicator.py
│   │   └── translator.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── extraction_agent.py
│   │   ├── clustering_engine.py
│   │   ├── synthesis_agent.py
│   │   ├── validation_agent.py
│   │   └── opportunity_agent.py
│   └── pipeline.py
└── dashboard/
    ├── index.html
    ├── styles.css
    ├── app.js
    └── server.py
```

---

## 3. Detailed Implementation Phases

---

### Phase 1: Foundation, Configuration & Database (`src/db/` & `config.py`)

#### Step 1.1: Dependency Specification (`requirements.txt`)
Define all required Python libraries:
```text
google-play-scraper>=1.2.4
app-store-scraper>=0.3.5
praw>=7.7.1
spacy>=3.7.2
presidio-analyzer>=2.2.33
presidio-anonymizer>=2.2.33
langdetect>=1.0.9
sentence-transformers>=2.6.1
umap-learn>=0.5.5
hdbscan>=0.8.33
chromadb>=0.4.24
pandas>=2.2.1
numpy>=1.26.4
fastapi>=0.110.0
uvicorn>=0.28.0
jinja2>=3.1.3
python-dotenv>=1.0.1
pydantic>=2.6.4
sqlalchemy>=2.0.28
requests>=2.31.0
beautifulsoup4>=4.12.3
```

#### Step 1.2: System Configuration (`config.py`)
Centralized settings for API keys, vector database paths, clustering parameters, and confidence weights.

#### Step 1.3: Database Models & Persistence (`src/db/models.py` & `database.py`)
Implement SQLite/SQLAlchemy ORM models:
* `Feedback`: Stores raw and cleaned real reviews, platform metadata, intent, sentiment score.
* `TopicCluster`: Stores UMAP/HDBSCAN cluster metadata, theme title, summary, quote counts.
* `CustomerPersona`: Stores synthesized persona profiles and shopping behavior traits.
* `ProductOpportunity`: Stores recommended features, target categories, confidence scores, and supporting verbatim quotes.

---

### Phase 2: Real Data Ingestion Harvester (`src/ingestion/`)

Build modular data collection agents dedicated exclusively to pulling authentic public feedback from real platforms:

1. **`play_store.py`**: Scrapes real Google Play Store reviews for Blinkit, Zepto, Swiggy Instamart, BigBasket.
2. **`app_store.py`**: Fetches real Apple App Store reviews for quick-commerce apps.
3. **`reddit.py`**: Uses PRAW to harvest real public posts & comments from r/india, r/mumbai, r/quickcommerce, r/bangalore.
4. **`twitter.py`**: Ingests real public tweets mentioning Blinkit and quick-commerce category discovery.
5. **`harvester.py`**: Orchestrates all real data connectors into a unified, authenticated ingestion pipeline.

> **Data Authenticity Rule**: No synthetic, AI-generated, or mock reviews are permitted in the ingestion pipeline. All processed entries must originate from real public URLs and verified API feeds.

---

### Phase 3: Preprocessing & Privacy Pipeline (`src/preprocessing/`)

Ensure data safety and cleanliness before text reaches vector models or LLMs:

1. **`pii_scrubber.py`**:
   * Uses Microsoft Presidio Analyzer/Anonymizer + Regex.
   * Replaces phone numbers (`[REDACTED_PHONE]`), emails (`[REDACTED_EMAIL]`), names, and numbers with privacy tokens.
2. **`deduplicator.py`**:
   * Exact hash matching via SHA-256.
   * Fuzzy deduplication via MinHash / Jaccard similarity ($\ge 0.85$ threshold).
3. **`translator.py`**:
   * Detects language using `langdetect`.
   * Standardizes Hinglish and non-English reviews into clean English text.

---

### Phase 4: Multi-Agent Analysis Core (`src/agents/`)

Implement the intelligence layer comprising 5 core agent modules:

#### Step 4.1: `extraction_agent.py` (Feature & Sentiment Extraction)
* Extracts product categories (*Groceries, Beauty, Electronics, Household Essentials*).
* Computes sentiment polarity score ($-1.0$ to $+1.0$).
* Identifies customer intent (*Habit Re-order, Category Exploration, Churn Risk, Return Complaint*).

#### Step 4.2: `clustering_engine.py` (Vector Embedding & HDBSCAN Clustering)
* Embeds real review text using `sentence-transformers` (`all-MiniLM-L6-v2`).
* Stores embeddings in ChromaDB local vector store.
* Applies **UMAP** dimensionality reduction ($2\text{D}$ projection for UI scatter plot).
* Applies **HDBSCAN** density clustering to identify organic topic clusters automatically.

#### Step 4.3: `synthesis_agent.py` (Theme & Persona Synthesis)
* Summarizes each HDBSCAN cluster into a distinct theme name and description.
* Extracts authentic verbatim customer quotes closest to the cluster medoid.
* Synthesizes 6 core Blinkit personas: *Habit Shopper, Price-Sensitive Deal Seeker, Convenience Shopper, Family Bulk Buyer, Premium Quality Buyer, Category Experimenter*.

#### Step 4.4: `validation_agent.py` (Cross-Platform Confidence Scoring)
Calculates cross-source validation scores for each theme using the architectural formula:
$$S_{conf} = 0.35 \cdot \text{FreqScore} + 0.35 \cdot \text{CrossSourceScore} + 0.15 \cdot \text{SentimentScore} + 0.15 \cdot \text{FreshnessScore}$$
Filters isolated outlier complaints and tags high-confidence insights ($\ge 80\%$).

#### Step 4.5: `opportunity_agent.py` (Product Opportunity Backlog)
Maps friction clusters directly into structured Product Opportunity Backlog items for Blinkit PMs (e.g. *7-Day Replacement Guarantee Badge on PDP*, *Low-Cost Trial Packs*, *Personalized Category Bundles*), backed by real verbatim user quotes.

---

### Phase 5: Pipeline Orchestrator & CLI (`src/pipeline.py` & `main.py`)

Build the master pipeline runner connecting all real data ingestion phases:
```python
def run_discovery_pipeline(platforms=None, limit_per_source=500):
    # 1. Ingest Real Public Customer Feedback
    raw_data = harvester.run_ingestion(platforms=platforms, limit=limit_per_source)
    
    # 2. Preprocess & Scrub PII
    clean_data = preprocessing.clean_dataset(raw_data)
    
    # 3. Save Real Reviews to DB
    db.save_feedback(clean_data)
    
    # 4. Extract Sentiment & Entities
    enriched_data = extraction_agent.enrich(clean_data)
    
    # 5. Embed & Cluster (UMAP + HDBSCAN)
    clusters, umap_coords = clustering_engine.cluster_feedback(enriched_data)
    
    # 6. Synthesize Themes, Real Quotes & Personas
    themes, personas = synthesis_agent.synthesize(clusters)
    
    # 7. Validate & Score Confidence
    validated_themes = validation_agent.validate(themes)
    
    # 8. Generate Product Opportunities
    opportunities = opportunity_agent.generate_opportunities(validated_themes)
    
    # 9. Store Insights in DB
    db.save_insights(validated_themes, personas, opportunities)
    
    print("Pipeline Execution Complete. Insights ready for Dashboard.")
```

---

### Phase 6: Antigravity Interactive UI Dashboard (`dashboard/` & `server.py`)

Build a standalone, responsive web dashboard for Blinkit Product Managers:

1. **`dashboard/server.py`**:
   * FastAPI backend serving JSON endpoints (`/api/overview`, `/api/clusters`, `/api/personas`, `/api/quotes`, `/api/opportunities`).
   * Static file server for dashboard assets.
2. **`dashboard/index.html`**:
   * Executive KPI Summary Cards.
   * Interactive UMAP Cluster Scatter Plot (Plotly.js).
   * Friction Heatmap per Category.
   * Persona Explorer Cards.
   * Verbatim Real Quote Vault with sentiment, platform tags, and source links.
   * AI-Generated Product Opportunity Backlog with impact/effort badges.
3. **`dashboard/styles.css`**: Premium dark/modern dashboard layout with clean cards and responsive grids.
4. **`dashboard/app.js`**: Dynamic JavaScript state controller for live filtering by platform, sentiment, category, persona, and search term.

---

## 4. Implementation Schedule & Checklist

| Component | Target File | Status |
| :--- | :--- | :---: |
| **Dependencies & Config** | `requirements.txt`, `config.py` | Completed |
| **Database ORM & Persistence** | `src/db/database.py`, `src/db/models.py` | Completed |
| **Real Data Ingestion Harvesters** | `src/ingestion/play_store.py`, `app_store.py`, `reddit.py`, `harvester.py` | Pending |
| **Preprocessing & Privacy** | `src/preprocessing/pii_scrubber.py`, `deduplicator.py` | Pending |
| **Extraction Agent** | `src/agents/extraction_agent.py` | Pending |
| **Vector & Cluster Core** | `src/agents/clustering_engine.py` | Pending |
| **Synthesis Agent** | `src/agents/synthesis_agent.py` | Pending |
| **Validation Agent** | `src/agents/validation_agent.py` | Pending |
| **Opportunity Agent** | `src/agents/opportunity_agent.py` | Pending |
| **Master Pipeline** | `src/pipeline.py`, `main.py` | Pending |
| **Dashboard Server & UI** | `dashboard/server.py`, `index.html`, `styles.css`, `app.js` | Pending |

---

## 5. Verification & Testing Plan

### 5.1 Real Data Ingestion Verification
* Execute `python main.py --ingest` to verify real customer review harvesting from Play Store, App Store, and Reddit.
* Confirm that no raw PII exists in `discovery_engine.db` (`SELECT * FROM customer_feedback WHERE content_clean LIKE '%@%'`).
* Verify 100% of stored reviews have valid source URLs and real author metadata hashes.

### 5.2 Dashboard Verification
* Start local dashboard server: `python dashboard/server.py`.
* Access `http://localhost:8000`.
* Verify that:
  - UMAP Scatter Plot renders interactive topic clusters from real reviews.
  - Persona cards display empirical shopping habits and barriers.
  - Quote vault displays authentic user quotes with live source links.
  - Global search and category filters dynamically update displayed widgets.
