"""Compute arbitrage opportunities."""

from __future__ import annotations

from dataclasses import dataclass

from .platforms import CompResult, Listing


# eBay seller fees: ~13% final-value fee + $0.30 per order, plus PayPal-equivalent ~2.9%
EBAY_FEE_PCT = 0.16
SHIPPING_USD_DEFAULT = 8.0


@dataclass
class ArbOpportunity:
    listing: Listing
    target_platform_median_sold: float
    estimated_net_after_fees: float
    margin_usd: float
    margin_pct: float
    confidence: str        # low | medium | high


def evaluate(listing: Listing, comp: CompResult, *,
              target_platform_fee_pct: float = EBAY_FEE_PCT,
              shipping_cost: float = SHIPPING_USD_DEFAULT) -> ArbOpportunity:
    """Estimate margin for buying `listing` and reselling on the comp's platform."""
    gross_resale = comp.median_sold_usd
    fees = gross_resale * target_platform_fee_pct + 0.30
    net = gross_resale - fees - shipping_cost
    margin = net - listing.price_usd
    margin_pct = (margin / listing.price_usd * 100) if listing.price_usd > 0 else 0.0

    if comp.sold_count_30d < 3:
        confidence = "low"
    elif comp.sold_count_30d < 10:
        confidence = "medium"
    else:
        confidence = "high"

    return ArbOpportunity(
        listing=listing,
        target_platform_median_sold=gross_resale,
        estimated_net_after_fees=round(net, 2),
        margin_usd=round(margin, 2),
        margin_pct=round(margin_pct, 1),
        confidence=confidence,
    )
