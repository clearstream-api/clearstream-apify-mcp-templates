# Clearstream Apify MCP & n8n Suite (`@clearstream` — 20 Pure-HTTP Data APIs)

[![Apify Profile](https://img.shields.io/badge/Apify-%40clearstream-00C2FF?style=for-the-badge)](https://apify.com/clearstream)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-io.github.clearstream-api%2Fclearstream--mcp-111827?style=for-the-badge)](https://registry.modelcontextprotocol.io/v0/servers?search=io.github.clearstream-api/clearstream-mcp)
[![ClearStream Real-Time Web Data MCP connector](https://glama.ai/mcp/connectors/io.github.clearstream-api/clearstream-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.clearstream-api/clearstream-mcp)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/badisimo99/clearstream-apify-mcp-templates)
[![Architecture](https://img.shields.io/badge/Architecture-256MB%20Pure--HTTP%20Standby-10B981?style=for-the-badge)](https://apify.com/clearstream)
[![MCP Ready](https://img.shields.io/badge/MCP-20%20Native%20%2Fmcp%20Servers-8B5CF6?style=for-the-badge)](#30-second-mcp-setup)
[![n8n Ready](https://img.shields.io/badge/n8n-Community%20Node%20%2B%208%20Workflows-EA4B71?style=for-the-badge)](#n8n-community-node--workflows)

> **Try online on Glama:** Browse all tools, view the live connector quality score, and test ClearStream MCP directly in your browser using [Glama MCP Inspector](https://glama.ai/mcp/connectors/io.github.clearstream-api/clearstream-mcp).

Drop-in **Model Context Protocol (MCP)** server (`packages/clearstream-mcp`), **n8n Community Node** (`packages/n8n-nodes-clearstream`), **8 n8n workflow blueprints**, and **Python / Node.js / cURL** starters for the [`@clearstream`](https://apify.com/clearstream) suite of **20 ultra-fast, pure-HTTP (`256 MB` RAM), cookie-free, Standby-ready, Pay-Per-Event Apify Actors**.

---

## Why `@clearstream` Pure-HTTP + Standby MCP Actors?

| Capability | Typical Headless Browser Scrapers | `@clearstream` Pure-HTTP + Standby MCP |
| --- | --- | --- |
| **Memory & Cold Start** | `2–4 GB` RAM (`15–45s` Chromium boot) | **`256 MB` RAM (`<1–5s`, zero cold-start in Standby)** |
| **MCP Integration** | Requires external wrapper / slow batch polling | **Zero-install OAuth Streamable-HTTP (`mcp.apify.com`) + `github:clearstream-api/clearstream-mcp` stdio** |
| **Account / Cookie Risk** | Requires session cookies or logins | **Zero login, zero cookies, zero upstream API keys** |
| **Pricing** | `$2–$100 / 1,000` + heavy compute fees | **`$0.09–$4.90 / 1,000` Pay-Per-Event** (up to 40% volume discounts) |
| **Failure Billing** | Charges compute even on empty/blocked runs | **`$0` charged on failed, blocked, or empty items** |
| **AI / RAG Output** | Raw noisy HTML | **Clean JSON, LLM Markdown, SRT/VTT & overlapping RAG chunks** |

---

## The Complete 20-Actor `@clearstream` Data API Suite

All prices below are verified live Apify Store **FREE-tier** Pay-Per-Event rates (`/ 1k` items). **10 Actors are Live Now** on the public Apify Store; the remaining 10 are **Rolling Out Dec 10–11**.

| # | Actor (`clearstream/...`) | Status | Category | Live Price (`/ 1k`) | Key Advantage |
| --- | --- | --- | --- | ---: | --- |
| **1** | [`youtube-transcript-chapters-mcp`](https://apify.com/clearstream/youtube-transcript-chapters-mcp) | **Live Now** | AI / RAG | `$2.49` | 4-tier self-healing waterfall, chapters, SRT/VTT, Markdown & RAG chunks |
| **2** | [`linkedin-jobs-realtime-api`](https://apify.com/clearstream/linkedin-jobs-realtime-api) | **Live Now** | Recruiting | `$1.20` (`+$0.50` detail) | No login, normalized USD salaries, 65+ skills & full descriptions |
| **3** | [`google-ads-transparency-api`](https://apify.com/clearstream/google-ads-transparency-api) | **Live Now** | Ad Spy | `$2.25` | Search, Display & YouTube video ad creatives (`0` proxy, ~0.8s) |
| **4** | [`linkedin-company-scraper-api`](https://apify.com/clearstream/linkedin-company-scraper-api) | **Live Now** | B2B Enrich | `$2.90` | 3-in-1: LinkedIn profile + live website emails, 40+ tech & A+..D lead score (`28%` cheaper) |
| **5** | [`youtube-channel-search-api`](https://apify.com/clearstream/youtube-channel-search-api) | **Live Now** | Video Intel | `$0.99` | Full channel catalogs, keyword search, views & exact durations |
| **6** | [`youtube-comments-replies-api`](https://apify.com/clearstream/youtube-comments-replies-api) | Rolling Out Dec 9–11 | Sentiment | `$1.49` | Full nested reply trees, creator hearts, pinned & vote counts |
| **7** | [`google-trends-realtime-api`](https://apify.com/clearstream/google-trends-realtime-api) | Rolling Out Dec 9–11 | Market Intel | `$4.50` | Time series, geo rankings, rising queries & Breakout Momentum Score (`25%` cheaper) |
| **8** | [`website-contact-tech-markdown-api`](https://apify.com/clearstream/website-contact-tech-markdown-api) | Rolling Out Dec 9–11 | B2B Leads | `$2.50` | Emails, phones, socials, 40+ tech signatures & clean LLM Markdown |
| **9** | [`google-news-realtime-api`](https://apify.com/clearstream/google-news-realtime-api) | Rolling Out Dec 9–11 | News Intel | `$2.50` (`+$1.00` decode) | Date-sliced Google News + batchexecute canonical publisher URL decoder |
| **10** | [`linkedin-ad-library-api`](https://apify.com/clearstream/linkedin-ad-library-api) | Rolling Out Dec 9–11 | Ad Spy | `$2.20` (`+$0.80` detail) | B2B ad copy, CTAs, EU impressions, spend bands & targeting parameters |
| **11** | [`reddit-posts-comments-search-api`](https://apify.com/clearstream/reddit-posts-comments-search-api) | Rolling Out Dec 9–11 | Social Intel | `$1.39` | Subreddits, keyword search, nested comments & engagement velocity |
| **12** | [`youtube-shorts-viral-api`](https://apify.com/clearstream/youtube-shorts-viral-api) | Rolling Out Dec 9–11 | Video Intel | `$2.90` | Channel `/shorts`, keyword search & `viewsPerHour` viral velocity |
| **13** | [`amazon-reviews-products-api`](https://apify.com/clearstream/amazon-reviews-products-api) | Rolling Out Dec 9–11 | E-Commerce | `$3.90` | 12 marketplaces, BSR, prices, variants & verified reviews (no login) |
| **14** | [`email-verifier-smtp-mx-api`](https://apify.com/clearstream/email-verifier-smtp-mx-api) | Rolling Out Dec 9–11 | Lead Ops | `$0.69` | RFC syntax, typo fix, disposable/role, live MX/SPF/DMARC & optional SMTP probe (`enableSmtpCheck: false` default) |
| **15** | [`ats-tech-jobs-boards-api`](https://apify.com/clearstream/ats-tech-jobs-boards-api) | **Live Now** | Recruiting | `$3.50` | 6-in-1 ATS jobs: Greenhouse, Lever, Ashby, Workable, SmartRecruiters & Remotive + comp bands |
| **16** | [`appstore-googleplay-reviews-api`](https://apify.com/clearstream/appstore-googleplay-reviews-api) | Rolling Out Dec 11 | Mobile Intel | `$0.09` | Unified Apple App Store + Google Play ratings, reviews & NPS buckets |
| **17** | [`seo-technical-audit-ai-api`](https://apify.com/clearstream/seo-technical-audit-ai-api) | **Live Now** | SEO / GEO | `$4.90` | 50+ technical SEO signals, JSON-LD, AI-crawler `robots.txt` & `llms.txt` |
| **18** | [`sitemap-llms-markdown-crawler-api`](https://apify.com/clearstream/sitemap-llms-markdown-crawler-api) | **Live Now** | AI / RAG | `$2.90` | Sitemap-first 256 MB Firecrawl-killer: Markdown, RAG chunks & `llms.txt` |
| **19** | [`sec-edgar-filings-rag-api`](https://apify.com/clearstream/sec-edgar-filings-rag-api) | **Live Now** | Finance RAG | `$2.25` | Official SEC EDGAR 10-K/10-Q/8-K/Form 4/13F, XBRL financials & RAG |
| **20** | [`shopify-store-products-intel-api`](https://apify.com/clearstream/shopify-store-products-intel-api) | **Live Now** | E-Commerce | `$0.79` | Full Shopify catalogs, discounts, theme, 45+ installed apps & pixels |

---

## 30-Second MCP Setup

### Option 1 — Zero-Install Native OAuth Streamable-HTTP MCP (Recommended)

Connect directly from Claude, Cursor, Windsurf, or any Streamable-HTTP MCP client with OAuth (no local Node.js setup required) for all 10 currently live public Store Actors:

```text
https://mcp.apify.com/?tools=clearstream/youtube-transcript-chapters-mcp,clearstream/linkedin-jobs-realtime-api,clearstream/google-ads-transparency-api,clearstream/linkedin-company-scraper-api,clearstream/youtube-channel-search-api,clearstream/sitemap-llms-markdown-crawler-api,clearstream/shopify-store-products-intel-api,clearstream/sec-edgar-filings-rag-api,clearstream/ats-tech-jobs-boards-api,clearstream/seo-technical-audit-ai-api
```

### Option 2 — Local Stdio MCP via `npx` (GitHub)

1. Grab a free Apify API token (`$5/mo` free usage) at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).
2. Add [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json) or [`mcp/cursor_mcp.json`](./mcp/cursor_mcp.json):

```json
{
  "mcpServers": {
    "clearstream": {
      "command": "npx",
      "args": ["-y", "clearstream-mcp"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

Or connect any Actor directly over Apify's native Streamable-HTTP MCP (`https://mcp.apify.com/?tools=clearstream/<actor-name>`) or via [`mcp/all_20_actors_mcp_config.json`](./mcp/all_20_actors_mcp_config.json).

---

## n8n Community Node & Workflows

- **Community Node (Local GitHub Install):** [`packages/n8n-nodes-clearstream`](./packages/n8n-nodes-clearstream) — wraps all 20 Actors with one `ClearstreamApifyApi` credential (install locally via GitHub clone + `npm link`; see package README).
- **8 Plug-and-Play Blueprints (`n8n/`, zero custom node install required):**
  1. [`youtube_rag_workflow.json`](./n8n/youtube_rag_workflow.json) — YouTube Playlist → RAG Chunks
  2. [`linkedin_jobs_alerts_workflow.json`](./n8n/linkedin_jobs_alerts_workflow.json) — Real-Time LinkedIn Jobs Alerts
  3. [`competitor_ad_spy_workflow.json`](./n8n/competitor_ad_spy_workflow.json) — Google Ads + LinkedIn Ad Library Spy
  4. [`website_lead_enrichment_workflow.json`](./n8n/website_lead_enrichment_workflow.json) — Domain Contacts & Tech Stack Enrichment
  5. [`lead_enrichment_email_verify_workflow.json`](./n8n/lead_enrichment_email_verify_workflow.json) — Website Contacts → Live MX/SPF/DMARC Email Verifier (`enableSmtpCheck: false` cloud-safe default)
  6. [`reddit_market_monitor_workflow.json`](./n8n/reddit_market_monitor_workflow.json) — 6-Hour Reddit Brand & Competitor Lead Monitor
  7. [`sec_edgar_filing_alerts_workflow.json`](./n8n/sec_edgar_filing_alerts_workflow.json) — SEC EDGAR 10-K/8-K & XBRL Alerts
  8. [`shopify_competitor_price_tracker_workflow.json`](./n8n/shopify_competitor_price_tracker_workflow.json) — Daily Shopify Catalog, Price & App Stack Tracker

---

## License

MIT — Templates, MCP server, and n8n node are open source. Hosted Actors live at https://apify.com/clearstream.
