# J3C AI Cake

A private learning tool with an investment lens. It explains Jensen Huang's five-layer AI cake (energy, chips, infrastructure, models, applications), the plate underneath it (capital, data, talent, policy, materials), and where the money is flowing, then tests whether you can use the framework.

Education only, not investment advice. Personal use.

## What's in it

| Tab | What it does |
| --- | --- |
| Cake | Tap any layer or plate item. Follow-the-dollar split, current bottleneck. |
| Briefing | The weekly briefing, newest first, with every past week one tap away. |
| Layers | Full brief per layer: money model, chokepoints, bull and bear, US vs China, exit rules, and a card for every public player (revenue, how it makes money, AI exposure, link to Investing.com for price and chart). |
| Market map | 34 sub-markets across the five layers: who leads (with share), who is taking share and who is losing it, public and private, with sources and a confidence label. Also shown on each layer page. |
| Capital & Deals | Capex guidance, actual capex from SEC filings, deals, contested numbers, plate players, data centers. |
| Watchlist | 85 public names tagged by layer, with multi-layer mixes. Tap any ticker anywhere for its company page. |
| Company pages | How the company makes money, revenue by business segment, SEC financials (fiscal year and last 12 months), AI exposure, customers, what to watch, risks, sources, and a three-question knowledge check. |
| My Portfolio | Enter positions; see exposure by layer, concentration flags, and the exit rules that apply to you. |
| Cycle | Build-out → Digestion → Overbuild → Bust dial, signals, historical analogs. |
| Train | Quiz with confidence scoring and spaced review, sort drill, scenario lab, prediction log, progress. |

A Simple / Analyst switch in the header changes the reading level everywhere.

Your answers, predictions, and positions are saved in your browser only. Use **Train → Progress** to copy them to another device. Nothing personal is stored in this repo.

## Files

```
index.html, app.js          the site (no build step, no dependencies)
data/cake.json              framework, facts with source tiers, deals, cycle, scenarios, questions
data/watchlist.json         tickers by layer
data/holdings.json          EXAMPLE positions only
data/companies.json         company profiles and segment revenue from annual reports
data/fundamentals.json      SEC financials per company (Tier 1)
data/live.json              Tier 1 numbers from the weekly pull (SEC EDGAR, FRED)
data/market_map.json        leaders and share-takers per sub-market, with sources
data/briefings.json         weekly briefings bundled for the site (built by scripts/build_briefings.py)
data/snapshots/             one dated copy per weekly pull
briefings/                  weekly one-page briefings
scripts/fetch_tier1.py      weekly SEC and FRED pull with sanity checks
scripts/fetch_fundamentals.py  weekly SEC financials for every company
scripts/validate.py         data checks run before every commit
AGENT.md                    standing rules for the weekly Claude run
```

## Weekly updates

1. **Sunday ~5:15 pm ET** — GitHub Action pulls SEC capex and depreciation plus FRED credit spreads, runs the sanity checks, and opens a pull request.
2. **Sunday evening** — a Claude scheduled task follows `AGENT.md`: researches the week, applies the trust stack, adds facts, deals, and quiz questions, writes the briefing, and opens a pull request.
3. **Auto-merge** — once the data checks pass, the weekly run merges its own pull request and the site updates. You get the briefing on your phone and can revert any week.

One-time setup for the Action:
- Settings → Secrets and variables → Actions → New secret `SEC_USER_AGENT` with a value like `J3C AI Cake you@example.com` (SEC asks for a contact).
- Settings → Actions → General → Workflow permissions → tick **Allow GitHub Actions to create and approve pull requests**.

## Private hosting (Cloudflare, free)

GitHub Pages from a private repo still publishes a public website, so host it on Cloudflare instead:

1. Create a free account at cloudflare.com.
2. Workers & Pages → Create → Pages → Connect to Git → choose `J3CLEG/j3c-ai-cake`. Build command: none. Output directory: `/`.
3. Zero Trust → Access → Applications → Add → Self-hosted. Point it at your `*.pages.dev` address and allow only your email address.

Every merge to `main` redeploys automatically.

## Run locally

```
python3 -m http.server 8000
```
then open http://localhost:8000. Opening `index.html` directly from disk will not load the data files.
