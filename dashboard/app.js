// Blinkit AI Customer Research Dashboard - Client Controller

document.addEventListener("DOMContentLoaded", () => {
    loadOverview();
    loadKeyThemes();
    loadHabitReasons();
    loadBarriers();
    loadDiscoveryBehaviour();
    loadInformationNeeds();
    loadPersonas();
    loadVoiceOfCustomer();
    loadThemeClusters();
    loadPainPoints();
    loadAIInsights();
    loadKeyTakeaways();
});

let allQuotesData = [];
let staticDataset = null;

async function getApiOrStatic(endpoint, staticKey) {
    try {
        const res = await fetch(endpoint);
        if (res.ok) return await res.json();
    } catch (e) {}

    if (!staticDataset) {
        try {
            const res = await fetch("data.json");
            if (res.ok) staticDataset = await res.json();
        } catch (e) {
            try {
                const res = await fetch("/data.json");
                if (res.ok) staticDataset = await res.json();
            } catch (err) {}
        }
    }
    return staticDataset ? staticDataset[staticKey] : null;
}

// 1. Executive Summary (Section 1), Data Sources (Section 2), Overall Sentiment (Section 3)
async function loadOverview() {
    const data = await getApiOrStatic("/api/overview", "overview");
    if (!data) return;

    // Section 1: Executive Summary
    document.getElementById("exec-reviews-count").innerText = data.total_reviews ? data.total_reviews.toLocaleString() : "888";
    document.getElementById("exec-sources-count").innerText = data.data_sources_count || 6;
    if (data.ai_summary) {
        document.getElementById("exec-ai-summary").innerHTML = `
            <strong style="color: var(--brand-yellow); display: block; margin-bottom: 4px;">AI Core Summary:</strong>
            ${data.ai_summary}
        `;
    }

        // Section 2: Data Sources
        if (data.data_sources && data.data_sources.length) {
            const sourcesContainer = document.getElementById("sources-container");
            sourcesContainer.innerHTML = "";
            data.data_sources.forEach(src => {
                const item = document.createElement("div");
                item.className = "source-item";
                item.innerHTML = `
                    <div class="source-meta">
                        <span>${src.source}</span>
                        <span><b>${src.percentage}%</b> (${src.count} reviews)</span>
                    </div>
                    <div class="progress-bar-bg">
                        <div class="progress-bar-fill" style="width: ${src.percentage}%;"></div>
                    </div>
                `;
                sourcesContainer.appendChild(item);
            });
        }

        // Section 3: Overall Sentiment
        if (data.sentiment) {
            const s = data.sentiment;
            document.getElementById("sent-bar-pos").style.width = `${s.positive_pct}%`;
            document.getElementById("sent-bar-pos").innerText = `${s.positive_pct}%`;
            document.getElementById("sent-bar-neu").style.width = `${s.neutral_pct}%`;
            document.getElementById("sent-bar-neu").innerText = `${s.neutral_pct}%`;
            document.getElementById("sent-bar-neg").style.width = `${s.negative_pct}%`;
            document.getElementById("sent-bar-neg").innerText = `${s.negative_pct}%`;
        }
    } catch (e) {
        console.warn("Using pre-populated overview HTML");
    }
}

// 2. Key Themes (Section 4)
async function loadKeyThemes() {
    const themes = await getApiOrStatic("/api/key-themes", "key_themes");
    if (!themes || !themes.length) return;
    const container = document.getElementById("key-themes-container");
    if (!container) return;
    container.innerHTML = "";

    themes.forEach(theme => {
        const card = document.createElement("div");
        card.className = "theme-card";

        const quoteText = theme.quotes && theme.quotes.length > 0 ? theme.quotes[0].quote : "";
        const quoteHtml = quoteText ? `<div class="quote-box">"${quoteText}"</div>` : "";

        card.innerHTML = `
            <div class="theme-header">
                <span class="theme-title">${theme.title}</span>
                <span class="badge badge-yellow">${theme.confidence}% Confidence</span>
            </div>
            <div class="theme-summary">${theme.summary}</div>
            <div class="theme-stats">
                <span>Mentions: <b>${theme.mentions}</b></span>
                <span>Impact: <b>High</b></span>
            </div>
            ${quoteHtml}
        `;
        container.appendChild(card);
    });
}

// 3. Why Users Keep Buying the Same Categories (Section 5)
async function loadHabitReasons() {
    const reasons = await getApiOrStatic("/api/habit-reasons", "habit_reasons");
    if (!reasons || !reasons.length) return;
    const container = document.getElementById("habit-reasons-container");
    if (!container) return;
    container.innerHTML = "";

    reasons.forEach(r => {
        const item = document.createElement("div");
        item.className = "ranked-item";
        item.innerHTML = `
            <div class="ranked-header">
                <span><span class="rank-num">#${r.rank}</span> ${r.reason}</span>
                <span class="badge badge-yellow">${r.frequency}</span>
            </div>
            <div style="font-size: 11px; color: var(--text-dim);">Frequency: ${r.mentions} customer discussions</div>
        `;
        container.appendChild(item);
    });
}

// 4. Barriers to Exploring New Categories (Section 6)
async function loadBarriers() {
    const barriers = await getApiOrStatic("/api/category-barriers", "category_barriers");
    if (!barriers || !barriers.length) return;
    const container = document.getElementById("barriers-container");
    if (!container) return;
    container.innerHTML = "";

    barriers.forEach(b => {
        const item = document.createElement("div");
        item.className = "barrier-item";

        const sevBadge = b.severity === "High" ? "badge-danger" : (b.severity === "Medium" ? "badge-warning" : "badge-neutral");

        item.innerHTML = `
            <div class="barrier-header">
                <span>${b.barrier}</span>
                <span class="badge ${sevBadge}">Severity: ${b.severity} (${b.frequency})</span>
            </div>
            <div style="font-size: 12.5px; color: var(--text-muted);">${b.ai_explanation}</div>
            <div class="quote-box">"${b.example_quote}"</div>
        `;
        container.appendChild(item);
    });
}

// 5. Product Discovery Behaviour (Section 7)
async function loadDiscoveryBehaviour() {
    const methods = await getApiOrStatic("/api/discovery-behaviour", "discovery_behaviour");
    if (!methods || !methods.length) return;
    const container = document.getElementById("discovery-container");
    if (!container) return;
    container.innerHTML = "";

    methods.forEach(m => {
        const item = document.createElement("div");
        item.className = "source-item";
        item.innerHTML = `
            <div class="source-meta">
                <span><b>${m.method}</b> — ${m.desc}</span>
                <span><b>${m.usage_pct}%</b> Usage</span>
            </div>
            <div class="progress-bar-bg">
                <div class="progress-bar-fill" style="width: ${m.usage_pct}%;"></div>
            </div>
        `;
        container.appendChild(item);
    });
}

// 6. Information Needed Before Trying New Category (Section 8)
async function loadInformationNeeds() {
    try {
        const res = await fetch("/api/information-needs");
        if (!res.ok) return;
        const needs = await res.json();
        const container = document.getElementById("info-needs-container");
        container.innerHTML = "";

        needs.forEach(n => {
            const item = document.createElement("div");
            item.className = "ranked-item";

            const impBadge = n.importance === "Critical" ? "badge-danger" : (n.importance === "High" ? "badge-warning" : "badge-info");

            item.innerHTML = `
                <div class="ranked-header">
                    <span><span class="rank-num">#${n.rank}</span> ${n.info_type}</span>
                    <span class="badge ${impBadge}">${n.importance} (${n.demand_pct})</span>
                </div>
            `;
            container.appendChild(item);
        });
    } catch (e) {
        console.error("Error loading information needs:", e);
    }
}

// 7. User Personas (Section 9)
async function loadPersonas() {
    try {
        const res = await fetch("/api/user-personas");
        if (!res.ok) return;
        const personas = await res.json();
        const container = document.getElementById("personas-container");
        container.innerHTML = "";

        personas.forEach(p => {
            const card = document.createElement("div");
            card.className = "persona-card";

            const isHigh = p.trial_likelihood.includes("High");
            const badgeClass = isHigh ? "badge-success" : "badge-neutral";

            card.innerHTML = `
                <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                    <span class="persona-name">${p.persona_name}</span>
                    <span class="badge ${badgeClass}">Trial: ${p.trial_likelihood}</span>
                </div>
                <div style="font-size: 12.5px; color: var(--text-muted);">${p.behavior_summary}</div>
                <div style="font-size: 12px;"><b>Shopping Habits:</b> ${p.shopping_habits}</div>
                <div style="font-size: 12px; color: var(--accent-rose);"><b>Frustrations:</b> ${p.common_frustrations}</div>
            `;
            container.appendChild(card);
        });
    } catch (e) {
        console.error("Error loading personas:", e);
    }
}

// 8. Voice of the Customer (Section 10)
async function loadVoiceOfCustomer() {
    try {
        const res = await fetch("/api/voice-of-customer?limit=90");
        if (!res.ok) return;
        allQuotesData = await res.json();
        renderQuotes(allQuotesData);
    } catch (e) {
        console.error("Error loading voice of customer:", e);
    }
}

function renderQuotes(quotes) {
    const container = document.getElementById("quotes-container");
    const countBadge = document.getElementById("quote-count-badge");
    container.innerHTML = "";

    countBadge.innerText = `Showing ${quotes.length} Quotes`;

    if (!quotes.length) {
        container.innerHTML = `<div class="quote-card"><div class="quote-text">No verbatim quotes match the current filters.</div></div>`;
        return;
    }

    quotes.forEach(q => {
        const card = document.createElement("div");
        card.className = "quote-card";

        const urlLink = q.url ? `<a href="${q.url}" target="_blank" class="source-link">View Source ↗</a>` : `<span class="source-link">Public Feedback</span>`;

        card.innerHTML = `
            <div class="quote-text">"${q.content_clean}"</div>
            <div class="quote-footer">
                <span class="badge badge-info">${q.source_platform}</span>
                ${urlLink}
            </div>
        `;
        container.appendChild(card);
    });
}

function applyFilters() {
    const platform = document.getElementById("filter-platform").value;
    const category = document.getElementById("filter-category").value;
    const search = document.getElementById("filter-search").value.toLowerCase().trim();

    let filtered = allQuotesData.filter(q => {
        const matchPlatform = (platform === "All" || q.source_platform === platform);
        const matchCategory = (category === "All" || q.product_category === category);
        const matchSearch = (!search || q.content_clean.toLowerCase().includes(search));
        return matchPlatform && matchCategory && matchSearch;
    });
    renderQuotes(filtered);
}

// 9. Theme Clustering (Section 11)
async function loadThemeClusters() {
    try {
        const res = await fetch("/api/theme-clusters");
        if (!res.ok) return;
        const clusters = await res.json();
        const container = document.getElementById("clusters-container");
        container.innerHTML = "";

        clusters.forEach(c => {
            const item = document.createElement("div");
            item.className = "ranked-item";

            const subsHtml = (c.sub_themes || []).map(st => `<span class="trait-tag">${st}</span>`).join(" ");
            const sampleQuote = c.sample_quotes && c.sample_quotes.length > 0 ? c.sample_quotes[0].quote : "";

            item.innerHTML = `
                <div class="ranked-header">
                    <span>${c.theme}</span>
                    <span class="badge badge-info">${c.mentions} Mentions</span>
                </div>
                <div style="font-size: 12.5px; color: var(--text-muted);">${c.summary}</div>
                <div style="display: flex; gap: 6px; flex-wrap: wrap;">${subsHtml}</div>
                ${sampleQuote ? `<div class="quote-box">"${sampleQuote}"</div>` : ""}
            `;
            container.appendChild(item);
        });
    } catch (e) {
        console.error("Error loading theme clusters:", e);
    }
}

// 10. Recurring Pain Points (Section 12)
async function loadPainPoints() {
    try {
        const res = await fetch("/api/pain-points");
        if (!res.ok) return;
        const points = await res.json();
        const container = document.getElementById("pain-points-container");
        container.innerHTML = "";

        points.forEach(p => {
            const item = document.createElement("div");
            item.className = "pain-item";

            const sevBadge = p.severity === "High" ? "badge-danger" : (p.severity === "Medium" ? "badge-warning" : "badge-neutral");

            item.innerHTML = `
                <div class="pain-header">
                    <span><span class="rank-num">#${p.rank}</span> ${p.pain_point}</span>
                    <span class="badge ${sevBadge}">${p.severity} Severity (${p.frequency})</span>
                </div>
                <div style="font-size: 11px; color: var(--text-dim);">AI Confidence Score: ${p.confidence}%</div>
            `;
            container.appendChild(item);
        });
    } catch (e) {
        console.error("Error loading pain points:", e);
    }
}

// 11. AI Strategic Observations (Section 13)
async function loadAIInsights() {
    try {
        const res = await fetch("/api/ai-observations");
        if (!res.ok) return;
        const insights = await res.json();
        const container = document.getElementById("ai-insights-container");
        container.innerHTML = "";

        insights.forEach(ins => {
            const card = document.createElement("div");
            card.className = "insight-card";
            card.innerHTML = `
                <div class="insight-title">${ins.title}</div>
                <div style="font-size: 13px; color: var(--text-main);">${ins.observation}</div>
            `;
            container.appendChild(card);
        });
    } catch (e) {
        console.error("Error loading AI insights:", e);
    }
}

// 12. Key Takeaways (Section 14)
async function loadKeyTakeaways() {
    try {
        const res = await fetch("/api/key-takeaways");
        if (!res.ok) return;
        const takeaways = await res.json();
        const container = document.getElementById("takeaways-container");
        container.innerHTML = "";

        takeaways.forEach((t, idx) => {
            const card = document.createElement("div");
            card.className = "takeaway-card-item";
            card.innerHTML = `
                <div class="takeaway-q">Q${idx + 1}. ${t.question}</div>
                <div style="font-size: 13px; color: var(--text-main); line-height: 1.5;">${t.takeaway}</div>
            `;
            container.appendChild(card);
        });
    } catch (e) {
        console.error("Error loading key takeaways:", e);
    }
}

// On-Demand Pipeline Trigger
async function triggerPipelineRun() {
    const btn = document.getElementById("btn-run-pipeline");
    btn.disabled = true;
    btn.innerHTML = `<span class="status-dot"></span> Ingesting & Analyzing...`;

    try {
        const res = await fetch("/api/run-pipeline?count=30", { method: "POST" });
        if (res.ok) {
            alert("Pipeline Ingestion & Analysis Started! Data will update automatically.");
            setTimeout(() => {
                loadOverview();
                loadVoiceOfCustomer();
                btn.disabled = false;
                btn.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="23 4 23 10 17 10"></polyline><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path></svg> Refresh Ingested Feedback`;
            }, 6000);
        }
    } catch (e) {
        alert("Pipeline refresh failed.");
        btn.disabled = false;
    }
}
