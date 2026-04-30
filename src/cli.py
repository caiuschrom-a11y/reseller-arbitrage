"""reseller-arbitrage CLI."""

from __future__ import annotations

import click

from .arb import evaluate
from .platforms import ebay_sold_comps, search_mercari


@click.group()
def cli() -> None:
    """Cross-platform reseller arbitrage scanner."""


@cli.command()
@click.argument("query")
@click.option("--source", default="mercari", show_default=True,
               type=click.Choice(["mercari", "poshmark", "ebay"]))
@click.option("--target", default="ebay", show_default=True,
               type=click.Choice(["ebay"]))
@click.option("--min-margin-pct", type=float, default=30.0, show_default=True)
def scan(query: str, source: str, target: str, min_margin_pct: float) -> None:
    """Scan SOURCE for QUERY; comp against TARGET; print +margin opportunities."""
    listings = search_mercari(query) if source == "mercari" else []
    if not listings:
        click.echo("(source returned 0 listings — wire your scraper or eBay API key)")
        return

    comp = ebay_sold_comps(query)
    if comp.sold_count_30d == 0:
        click.echo("(no comps — wire eBay Marketplace Insights API)")
        return

    opps = []
    for l in listings:
        opp = evaluate(l, comp)
        if opp.margin_pct >= min_margin_pct:
            opps.append(opp)
    opps.sort(key=lambda x: x.margin_usd, reverse=True)

    for o in opps[:25]:
        click.echo(f"  ${o.listing.price_usd:7.2f} → est ${o.target_platform_median_sold:7.2f}  "
                   f"margin ${o.margin_usd:+7.2f} ({o.margin_pct:+.0f}%)  "
                   f"[{o.confidence}]  {o.listing.title[:50]}")


if __name__ == "__main__":
    cli()
