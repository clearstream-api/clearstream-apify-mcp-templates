"""Drop-in LangChain / LangGraph tools backed by ClearStream 256 MB pure-HTTP Apify Scrapers."""
from __future__ import annotations

import os
from typing import Any
import requests


APIFY_BASE = "https://api.apify.com/v2/acts"


def call_clearstream_actor(actor_slug: str, payload: dict[str, Any], timeout: int = 90) -> list[dict[str, Any]]:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise RuntimeError("Set APIFY_TOKEN (free $5/mo account at https://apify.com/clearstream)")
    url = f"{APIFY_BASE}/clearstream~{actor_slug}/run-sync-get-dataset-items"
    resp = requests.post(url, params={"token": token}, json=payload, timeout=timeout)
    resp.raise_for_status()
    return resp.json()


def build_langchain_tools():
    """Returns ready-to-bind LangChain @tool functions (requires langchain-core)."""
    from langchain_core.tools import tool

    @tool
    def youtube_transcript_rag(video_url: str) -> list[dict[str, Any]]:
        """Extract timestamped YouTube transcript, chapters, and RAG chunks ($2.49/1k)."""
        return call_clearstream_actor(
            "youtube-transcript-chapters-mcp",
            {"urls": [video_url], "includeChapters": True, "includeRagChunks": True},
        )

    @tool
    def seo_geo_ai_audit(urls: list[str]) -> list[dict[str, Any]]:
        """Audit URLs for 67+ technical SEO signals, /llms.txt, JSON-LD, and 6 AI search bots ($3.90/1k)."""
        return call_clearstream_actor(
            "seo-technical-audit-ai-api",
            {"urls": urls, "checkDomainFiles": True},
        )

    @tool
    def sec_edgar_filings(tickers: list[str]) -> list[dict[str, Any]]:
        """Fetch live SEC EDGAR 10-K, 10-Q, 8-K, Form 4 insider trades & XBRL financials ($2.25/1k)."""
        return call_clearstream_actor(
            "sec-edgar-filings-rag-api",
            {"tickersOrCiks": tickers, "formTypes": ["10-K", "10-Q", "8-K", "4"], "maxFilingsPerCompany": 5},
        )

    @tool
    def reddit_buyer_intent(subreddits: list[str], queries: list[str]) -> list[dict[str, Any]]:
        """Monitor Reddit posts & comments for buyer-intent signals and pain points ($1.39/1k)."""
        return call_clearstream_actor(
            "reddit-posts-comments-search-api",
            {"subreddits": subreddits, "searchQueries": queries, "maxPostsPerTarget": 10},
        )

    return [youtube_transcript_rag, seo_geo_ai_audit, sec_edgar_filings, reddit_buyer_intent]
