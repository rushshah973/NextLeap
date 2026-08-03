# System Architecture: AI-Powered Customer Discovery Engine for Blinkit

> **System**: Antigravity Multi-Agent Research Platform  
> **Target Product**: Blinkit Growth Team  
> **Author**: AI Solutions Architect  
> **Document Status**: Production Architecture Specification  

---

## 1. Executive Summary & Architectural Goals

The **AI-Powered Customer Discovery Engine** is designed to continuously convert raw, unstructured public customer feedback across the quick-commerce landscape into structured, empirical insights and actionable product opportunities for Blinkit.

### Core Architectural Principles
1. **Multi-Agent Modular Design**: Decouple ingestion, cleaning, extraction, clustering, validation, and dashboard synthesis into specialized, autonomous AI agents.
2. **Deterministic & Verifiable**: Every synthesis step must preserve direct traceability back to raw customer quotes and source URLs.
3. **Cross-Platform Validation**: Insights are scored based on multi-source confirmation to prevent single-source bias or outlier rants from dominating product priorities.
4. **Privacy & Security First**: Automatic PII scrubbing ensures compliance before text reaches LLMs or vector stores.
5. **Strict Real Reviews Mandate**: Exclusively authentic, publicly collected customer feedback from real platforms (Play Store, App Store, Reddit, X/Twitter, YouTube, Quora) is processed. Synthetic or mock review generation is strictly prohibited.
6. **Interactive Exploration**: Deliver real-time filtering, semantic search, and cluster visualization via an embedded Antigravity UI Dashboard.

---

## 2. High-Level System Architecture

```mermaid
flowchart TD
    subgraph Data Sources [Layer 1: Data Ingestion & Sources]
        A1[Google Play Store Reviews]
        A2[Apple App Store Reviews]
        A3[Reddit - Quick Commerce Subreddits]
        A4[X / Twitter Data Stream]
        A5[YouTube Comments & Quora]
        A6[Product Review Sites & Blogs]
        A7[Competitor Feedback: Zepto, Instamart, BigBasket]
    end

    subgraph Preprocessing [Layer 2: Preprocessing & Privacy Pipeline]
        B1[Data Ingestion Harvester Agent]
        B2[PII Scrubbing Module - Regex + NER]
        B3[Spam & Deduplication Engine - SHA-256]
        B4[Language Detection & Translation - Hinglish to EN]
    end

    subgraph AI Engine [Layer 3: Multi-Agent Analysis & Vector Core]
        C1[Entity, Sentiment & Intent Agent]
        C2[Vector Embedding Model - OpenAI / Gemini / HuggingFace]
        C3[Semantic Vector Store - ChromaDB / pgvector]
        C4[Clustering Engine - UMAP + HDBSCAN]
        C5[Theme, Quote & Persona Agent - LLM Engine]
        C6[Cross-Source Validation & Confidence Agent]
        C7[Product Opportunity Generator Agent]
    end

    subgraph Storage [Layer 4: Storage & Data Persistence]
        D1[(Raw Feedback Lake - Parquet/JSONL)]
        D2[(Structured Database - SQLite/PostgreSQL)]
        D3[(Vector Index - ChromaDB/FAISS)]
    end

    subgraph UI Layer [Layer 5: Antigravity UI Dashboard]
        E1[Executive Summary & Metrics Widget]
        E2[Source Distribution & Ingestion Matrix]
        E3[Sentiment Analysis & Friction Heatmap]
        E4[Persona Explorer & Customer Journey]
        E5[Interactive Topic Cluster Map - D3/Plotly]
        E6[Verbatim Quote Vault]
        E7[Actionable Opportunity Backlog]
        E8[Global Filter & Search Controller]
    end

    Data Sources --> B1
    B1 --> B2 --> B3 --> B4
    B4 --> D1
    B4 --> C1
    C1 --> C2 --> C3 --> C4
    C4 --> C5 --> C6 --> C7
    C7 --> D2
    C3 --> D3
    D2 --> UI Layer
    D3 --> UI Layer
```

---

## 3. Layer-by-Layer Architectural Specification

### 3.1 Layer 1: Data Ingestion Layer (`src/ingestion/`)
Responsible for fetching raw reviews and discussions from public channels.

* **Google Play & App Store Connector**: Fetches reviews via official RSS feeds and API endpoints (e.g. `google-play-scraper`, `app-store-scraper`).
* **Social & Forum Connectors**:
  * **Reddit API (PRAW)**: Ingests posts & comments from r/india, r/mumbai, r/bangalore, r/quickcommerce.
  * **X / Twitter Connector**: Ingests public tweets mentioning `@blinkit`, `@zepto`, `@instamart`, `#quickcommerce`.
  * **YouTube & Quora Web Crawlers**: Scrapes comments on quick-commerce review videos and Q&A posts.
* **Metadata Schema**:
  ```json
  {
    "feedback_id": "fb_984123847",
    "source_platform": "Reddit",
    "target_brand": "Blinkit",
    "author_hash": "a8f3b2...",
    "content_raw": "Ordering electronics on Blinkit is fast, but I'm worried about returns if it's defective.",
    "timestamp": "2026-07-28T14:30:00Z",
    "url": "https://reddit.com/r/india/comments/...",
    "rating": null
  }
  ```

---

### 3.2 Layer 2: Preprocessing & Privacy Pipeline (`src/preprocessing/`)
Clean, anonymize, and normalize text before LLM and vector processing.

1. **PII Scrubbing Module**:
   * Runs Regex patterns + Presidio / spaCy NER.
   * Redacts Phone Numbers (`[REDACTED_PHONE]`), Emails, Credit Cards, PAN, Aadhaar, and personal names.
2. **Deduplication & Spam Filtering**:
   * **Exact Duplicates**: Exact SHA-256 content hashing.
   * **Fuzzy Duplicates**: MinHash / LSH (Locality Sensitive Hashing) with Jaccard similarity threshold $\ge 0.85$.
   * **Spam Filter**: Heuristics for bot accounts, promotional links, and repetitive promotional text.
3. **Multilingual Processing & Hinglish Translation**:
   * Detects language using `langdetect` / `fastText`.
   * Translates Hinglish/Regional dialect reviews into English using LLM / Translation API while preserving original context.

---

### 3.3 Layer 3: Multi-Agent Analysis & Vector Core (`src/agents/`)

The core intelligence is powered by 7 specialized Agents working in concert:

#### Agent 1: Data Ingestion & State Harvester Agent (`IngestionAgent`)
* Orchestrates ingestion jobs.
* Maintains ingestion logs, API rate-limit state, and job execution schedules.

#### Agent 2: Preprocessing & Sanitization Agent (`PreprocessingAgent`)
* Executes PII masking, spam filtering, language translation, and schema validation.

#### Agent 3: Feature, Entity & Sentiment Extraction Agent (`ExtractionAgent`)
* **Entity Extraction**: Identifies product categories (e.g. *Groceries, Beauty, Electronics, Stationary*), brands, and delivery terms.
* **Sentiment Analysis**: Assigns sentiment score ($S \in [-1.0, +1.0]$) and fine-grained emotion tags (*Frustrated, Delighted, Hesitant, Confused*).
* **Intent Signals**: Tags customer intent (*First-Time Exploration, Habit Re-order, Churn Warning, Feature Request*).

#### Agent 4: Vector Embedding & Semantic Clustering Engine (`ClusteringEngine`)
* **Embedding**: Generates 1536-dim vector embeddings using `text-embedding-3-small` or `all-MiniLM-L6-v2`.
* **Dimensionality Reduction**: Runs **UMAP** (Uniform Manifold Approximation and Projection) to project vectors to lower dimensions while preserving local/global structures.
* **Density Clustering**: Applies **HDBSCAN** (Hierarchical Density-Based Spatial Clustering of Applications with Noise) to discover non-spherical, organic topic clusters without presetting cluster count $K$.

#### Agent 5: Theme, Quote & Persona Synthesis Agent (`SynthesisAgent`)
* **Cluster Summarization**: Summarizes each HDBSCAN cluster into a core theme name and concise description using LLM.
* **Verbatim Quote Selection**: Extracts top 3 representative customer quotes closest to the cluster medoid.
* **Persona Generation**: Groups users by behavioral patterns (e.g., *Habit Shoppers, Price-Sensitive Deal Seekers, Convenience Shoppers*) based on cluster features.

#### Agent 6: Cross-Platform Validation & Confidence Agent (`ValidationAgent`)
Enforces strict empirical verification before promoting insights to the dashboard:
* **Multi-Source Rule**: High-confidence flags are assigned to themes present in $\ge 2$ independent platforms.
* **Confidence Metric ($S_{conf}$)**:
  $$S_{conf} = w_1 \cdot \text{NormalizedFrequency} + w_2 \cdot \text{CrossPlatformAgreement} + w_3 \cdot \text{SentimentConsistency} + w_4 \cdot \text{DataFreshness}$$
  *Where $w_1 = 0.35, w_2 = 0.35, w_3 = 0.15, w_4 = 0.15$.*
* **Contradiction Resolver**: Flags opposing feedback (e.g., "UI too busy" vs "Need more product details") as separate sub-clusters.

#### Agent 7: Product Opportunity Generator Agent (`OpportunityAgent`)
* Maps validated friction clusters directly into structured Product Opportunity Backlog items for Blinkit PMs:
  * **Opportunity Title**
  * **Target Category**
  * **Friction Addressed** (e.g., *Trust deficit in electronics return policy*)
  * **Proposed Feature Solution** (e.g., *7-Day Easy Replacement Badge on PDP*)
  * **Supporting Evidence Count & Representative Quotes**
  * **Estimated Impact vs Effort Rating**

---

### 3.4 Layer 4: Storage & Data Persistence (`data/` & `src/db/`)

```
data/
├── raw_feedback/       # Parquet/JSONL files partitioned by date and platform
├── vector_store/       # ChromaDB / Qdrant local vector index
└── sqlite_db/          # SQLite / PostgreSQL database
```

#### Database Schema Overview

```sql
-- Raw & Processed Reviews Table
CREATE TABLE customer_feedback (
    feedback_id VARCHAR(64) PRIMARY KEY,
    source_platform VARCHAR(32) NOT NULL,
    target_brand VARCHAR(32) NOT NULL,
    author_hash VARCHAR(64),
    content_raw TEXT NOT NULL,
    content_clean TEXT NOT NULL,
    language VARCHAR(10),
    sentiment_score REAL,
    intent_tag VARCHAR(32),
    timestamp DATETIME NOT NULL,
    url TEXT,
    cluster_id INTEGER,
    FOREIGN KEY(cluster_id) REFERENCES topic_clusters(cluster_id)
);

-- Topic Clusters Table
CREATE TABLE topic_clusters (
    cluster_id INTEGER PRIMARY KEY AUTOINCREMENT,
    theme_title VARCHAR(128) NOT NULL,
    theme_description TEXT NOT NULL,
    category_context VARCHAR(64),
    feedback_count INTEGER DEFAULT 0,
    cross_platform_score REAL,
    confidence_score REAL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Customer Personas Table
CREATE TABLE customer_personas (
    persona_id VARCHAR(32) PRIMARY KEY,
    persona_name VARCHAR(64) NOT NULL,
    description TEXT NOT NULL,
    key_characteristics TEXT, -- JSON array
    primary_barriers TEXT,     -- JSON array
    target_categories TEXT    -- JSON array
);

-- Product Opportunities Table
CREATE TABLE product_opportunities (
    opportunity_id VARCHAR(64) PRIMARY KEY,
    title VARCHAR(128) NOT NULL,
    target_category VARCHAR(64) NOT NULL,
    friction_summary TEXT NOT NULL,
    proposed_solution TEXT NOT NULL,
    confidence_score REAL NOT NULL,
    impact_effort_rating VARCHAR(16),
    cluster_id INTEGER,
    FOREIGN KEY(cluster_id) REFERENCES topic_clusters(cluster_id)
);
```

---

## 4. Antigravity UI Dashboard Architecture

The frontend is an interactive, single-page application (SPA) integrated into Antigravity.

### 4.1 UI Layout Breakdown
```
+-----------------------------------------------------------------------------------+
|  Blinkit AI Customer Discovery Engine                                [Filter Bar] |
+-----------------------------------------------------------------------------------+
|  [ Executive Summary ]  |  [ Feedback Count ]  | [ Positive/Neg Ratio ] | [Top Barrier]|
+-------------------------+----------------------+------------------------+----------+
|                                                                                   |
|  +-------------------------------------+  +------------------------------------+  |
|  | Topic Cluster Map (UMAP / Plotly)   |  | Friction Heatmap per Category       |  |
|  |                                     |  |                                    |  |
|  +-------------------------------------+  +------------------------------------+  |
|                                                                                   |
|  +-------------------------------------+  +------------------------------------+  |
|  | Customer Persona Explorer           |  | Verbatim Quote Vault               |  |
|  | - Habit Shoppers                    |  | - "Returns process on non-grocery  |  |
|  | - Deal Seekers                      |  |   is unclear..." [Reddit]          |  |
|  +-------------------------------------+  +------------------------------------+  |
|                                                                                   |
|  +-----------------------------------------------------------------------------+  |
|  | AI-Generated Product Opportunity Backlog                                   |  |
|  | 1. Clear Return/Replacement Badge on Electronics PDP (Conf: 92%)          |  |
|  | 2. Low-Cost Category Trial Bundles (Conf: 88%)                            |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

### 4.2 Key Interactive Dashboard Components
1. **Global Filter Controller**: Filters dashboard data by Source Platform, Sentiment Polarity, Category, Persona Type, Date Range, and Search Query.
2. **2D Semantic Topic Cluster Visualizer**: Plotly / D3 scatter plot of UMAP clusters allowing PMs to click clusters to view underlying customer quotes.
3. **Friction Heatmap**: Matrix comparing product categories vs adoption barriers (Trust, Price, UI/UX, Information Gap).
4. **Verbatim Quote Vault**: Filterable card view displaying real user quotes with platform badges, sentiment tags, and direct source links.
5. **Product Opportunity Backlog**: Actionable list of feature solutions with impact/effort scores, confidence badges, and supporting feedback links.

---

## 5. Security, Privacy & Compliance

1. **PII Masking at Ingestion**: Text scrubbing occurs in local memory before data reaches vector stores or external LLM APIs.
2. **No User Tracking**: Anonymous public data only. No account credentials, PAN, Aadhaar, or user identifiers stored.
3. **API Key Security**: Credentials (OpenAI, Gemini, Reddit API, Twitter API) stored strictly in `.env` configuration, managed by environment variables outside public repositories.

---

## 6. Execution & Deployment Strategy

### 6.1 Directory Structure
```
Graduation Project/
├── Problemstatement.txt
├── problem.md
├── architecture.md
├── requirements.txt
├── config.py
├── main.py
├── src/
│   ├── ingestion/
│   │   ├── app_store.py
│   │   ├── play_store.py
│   │   ├── reddit.py
│   │   └── twitter.py
│   ├── preprocessing/
│   │   ├── pii_scrubber.py
│   │   ├── deduplicator.py
│   │   └── translator.py
│   ├── agents/
│   │   ├── extraction_agent.py
│   │   ├── clustering_engine.py
│   │   ├── synthesis_agent.py
│   │   ├── validation_agent.py
│   │   └── opportunity_agent.py
│   └── db/
│       ├── database.py
│       └── models.py
└── dashboard/
    ├── index.html
    ├── styles.css
    └── app.js
```

### 6.2 Execution Flow & Cadence
* **Batch Mode**: Runs on a periodic schedule (e.g. weekly / daily) to update vector indexes and refresh cluster analytics.
* **On-Demand Mode**: Allows PMs to run incremental updates or search queries via the Antigravity UI.

---

## 7. Verification & Success Criteria

| Dimension | Target Metric / Goal | Verification Method |
| :--- | :--- | :--- |
| **PII Redaction** | 100% masking of emails, phone numbers, identifiers | Automated regex unit tests |
| **Clustering Quality** | Silhouette Score $> 0.5$, organic cluster formation | HDBSCAN validation metrics |
| **Quote Accuracy** | 100% quote match with raw source text | Automated string alignment verification |
| **Confidence Scoring** | Multi-source confirmed themes scored $> 80\%$ | Validation Agent verification rules |
| **Dashboard Usability** | $< 2$ sec render time, interactive filtering & search | UI responsiveness testing |
