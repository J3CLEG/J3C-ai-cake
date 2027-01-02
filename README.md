# J3C AI Cake

A private learning tool with an investment lens. It explains Jensen Huang's five-layer AI cake (energy, chips, infrastructure, models, applications), the plate underneath it (capital, data, talent, policy, materials), and where the money is flowing, then tests whether you can use the framework.

Education only, not investment advice. Personal use.

## What's in it

| Tab | What it does |
| --- | --- |
| Today | Phone-first front page: this week's headline, cycle stage, credit spreads, latest capex, exit rules, signals, who is taking share, what to watch. |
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
scripts/stamp_version.py    writes version.json so open apps reload after an update
scripts/build_briefings.py  bundles briefings into data/briefings.json
manifest.webmanifest, icon-*.png  home-screen app name and icons
AGENT.md                    standing rules for the weekly Claude run
```

## How it updates (mirrors the Inflation Monitor)

- **Numbers update on their own.** The "Refresh data" GitHub Action runs every weekday at 22:15 UTC and Sundays at 21:15 UTC. It pulls SEC capex and financials and FRED spreads, runs the checks and, if nothing is flagged, commits straight to `main` and restamps `version.json`. If something is flagged, it opens a "Weekly Tier 1 data" pull request instead.
- **The briefing updates every Sunday evening.** A Claude scheduled task follows `AGENT.md`: it researches the week, applies the trust stack, updates facts, deals, market map and quiz questions, writes the briefing, opens a pull request and merges it once the checks pass.
- **The app refreshes itself.** When you reopen it, the page checks `version.json` and reloads if anything changed.

One-time setup for the Action: a repo secret `SEC_USER_AGENT` (like `J3C AI Cake you@example.com`) and Settings → Actions → General → Workflow permissions → Read and write.

## Website and phone app (GitHub Pages)

Like the Inflation Monitor, the site is served by GitHub Pages straight from `main` (no build step):

1. Settings → Pages → Build and deployment → Source: **Deploy from a branch** → Branch: **main**, folder **/ (root)** → Save.
2. After a minute the site is at **https://j3cleg.github.io/j3c-ai-cake/**. Every commit to `main` redeploys it.
3. On iPhone, open it in Safari → Share → **Add to Home Screen**. It opens full-screen like an app (icon and name come from `manifest.webmanifest`).
4. On Android, open it in Chrome → menu → **Add to Home screen** (or **Install app**).

On a phone (screens up to 700px wide) the site uses an app layout: a bottom tab bar (Today, Cake, Briefing, Watchlist, More) replaces the scrolling tab strip, the header is one row, and buttons are sized for thumbs. Wider screens keep the tab strip.

Note: a GitHub Pages site is public to anyone who has the link, even from a private repo. Nothing personal is in the repo: your positions, quiz answers and predictions stay in your browser. A private copy is also kept at https://claude.ai/artifact/FxCuiEwGXfdnig5k8Cfhbi and refreshed by the Sunday run.
