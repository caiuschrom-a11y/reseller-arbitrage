"""Platform adapters for eBay, Mercari, Poshmark.

eBay: official Browse API (free public) for live listings, Marketplace
Insights for sold-comps (requires app key).
Mercari: web scrape (no public API). v0 = stub.
Poshmark: web scrape. v0 = stub.

For real use, operator should:
  - Get an eBay app key (free) and use Browse + Marketplace Insights
  - Run Mercari/Poshmark scrapers via Playwright (rate-limit carefully)
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Listing:
    platform: str
    title: str
    url: str
    price_usd: float
    condition: str | None
    seller: str | None


@dataclass
class CompResult:
    median_sold_usd: float
    sold_count_30d: int
    avg_days_to_sell: float | None


def search_ebay_active(query: str, *, limit: int = 25) -> list[Listing]:
    """Stub. Operator wires eBay Browse API.

    Real implementation:
      GET https://api.ebay.com/buy/browse/v1/item_summary/search?q={query}&limit={limit}
      Authorization: Bearer {OAUTH_APP_TOKEN}
    """
    return []


def ebay_sold_comps(query: str, *, condition: str | None = None) -> CompResult:
    """Stub. Operator wires eBay Marketplace Insights (or scrapes
    'sold listings' filtered search).

    Real implementation:
      GET https://api.ebay.com/buy/marketplace_insights/v1_beta/item_sales/search?q=...
    """
    return CompResult(median_sold_usd=0.0, sold_count_30d=0, avg_days_to_sell=None)


def search_mercari(query: str, *, limit: int = 25) -> list[Listing]:
    """Stub. Use Playwright to drive search."""
    return []


def search_poshmark(query: str, *, limit: int = 25) -> list[Listing]:
    """Stub."""
    return []
