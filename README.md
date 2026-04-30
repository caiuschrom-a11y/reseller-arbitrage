# reseller-arbitrage

Cross-platform reseller arbitrage scanner. Buy underpriced on
Mercari/Poshmark; resell on eBay where comps are higher. Or any
combination. Margin = (eBay sold median × (1 - fees)) - source price - shipping.

## Niches that work in 2026

- **Vintage workwear** (Carhartt, Pendleton, Filson)
- **Trading cards** (specific player rookie cards)
- **LEGO sets** (retired sets w/ established sold prices)
- **Specific watch refs** (Tudor 1926, Seiko mods)
- **Vintage Pyrex / kitchenware**
- **Designer handbags** (Coach legacy, Dooney, vintage Gucci)
- **Out-of-print books** (cookbooks, niche academics)

## Pricing

- **Operator-as-owner** $0; you keep all margin
- **Alerts subscription** $49-149/mo per niche (we send you opportunities)
- **DFY operation** 50/50 split on margin (we run the buying + listing)

## Architecture

```
search_mercari/poshmark   →   listings list
                              │
                              ▼
                     ebay_sold_comps  → median + sold-count
                              │
                              ▼
                            arb.py    → margin / margin_pct / confidence
                              │
                              ▼
                            alerts (CLI today; Telegram/SMS in v1)
```

v0 ships the scoring; the scrapers are stubs (eBay API requires a free
app key + OAuth; Mercari/Poshmark need Playwright with stealth).

## Run

```powershell
cd C:\openclaw-products\reseller-arbitrage
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

arbscan scan "vintage carhartt jacket" --source mercari --target ebay --min-margin-pct 35
```

## Roadmap
- [ ] Wire eBay Browse + Marketplace Insights (free app key)
- [ ] Playwright scrapers for Mercari + Poshmark
- [ ] Telegram alerts on found opportunities
- [ ] Buy-it-now auto-purchase (with dollar-cap safety)
- [ ] Auto-list on resale platform after purchase + photo
