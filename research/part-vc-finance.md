# Hidden Gem Detection — Part: Venture Capital & Public-Market Finance

Research brief for the hidden-gem-finder project. Companion parts (not yet written): none.
Date of research: 2026-10-02. Facts below are sourced from the linked sources; numbers are copied from them, not modeled.

---

## Domain 1: Venture Capital Scouting

### 1A. Detection method — how firms actually find overlooked founders

There are three distinct sourcing machines in VC, and the best firms run all three.

**1. Thesis-driven (outbound) sourcing — "define the change, map the founders, contact before they raise."**
Step by step, per practitioners (see venturecapitalcareers.com, David Teten / Journal of Private Equity):
1. Pick one market you can study deeply; define the *change* creating company formation (regulation, platform shift, cost curve, buyer behavior, infrastructure, talent migration).
2. Build a market map: 15–40 companies, segmented usefully — plus founders, customers, incumbents, likely acquirers.
3. Rank startups by why-now, founder-market fit, traction quality, fund fit; write a short note per company on why it should/should not be contacted.
4. Proactive outbound: initiate contact with entrepreneurs *before* they are fundraising — cold outreach to specifically targeted companies, demo days, conferences, PitchBook/Crunchbase research.
5. Publish the thesis openly: 10–15% of active VCs blog (per Jeff Bussgang, Flybridge); firms like Formation 8 and Khosla post target-sector analyses — openly discussing a thesis generates inbound dealflow from founders who self-select into it.

Harvard Business Review ("How Venture Capitalists Make Decisions") quantifies where deals come from: **30% firm initiates contact with entrepreneurs, 32% referrals from VC's former colleagues, 20% referrals from other investors, 10% cold emails, 8% portfolio companies.** Typical funnel: ~300 deals received per year → ~100 pass the thesis screen → 20–25 meet the team → 10–15 get deep analysis → 6 term sheets → **3–5 closes (~1–1.7% close rate)**.

**2. Opportunistic / network-following sourcing — "follow the entrepreneurs."**
Sequoia partner Bill Coughran, describing the firm's $180M seed/scout program: *"We've actually found the most success in following the entrepreneurs. There's a bit of a virtuous cycle, where you have entrepreneurs who have inspiration of their own and as they're successful, other founders come to them with their ideas."* (TechCrunch, 2018.) In practice: recruit founders who "think about the world a little bit differently" as early as possible, then let their networks surface the next founders — founder-graph traversal rather than sector-first search.

**3. Data-driven sourcing — "the machine scores every company."**
SignalFire (Chris Farmer, TechCrunch 2023): the firm pores over **100+ proprietary datasets** with a dedicated data team ("competitive data nerds"); "every time we look at a deal or turn it down, the machine learns — we're the only venture firm with a true ML system where it's a closed loop." Earlier tooling generation: CB Insights, DataFox, Mattermark, Crunchbase used to automate signal identification and target outreach (Teten/Private Equity study).

**4. Scout / student-arm networks — extend the sensor net to people the firm can't hire.**
- **Sequoia Scout program** (invented the model, ~2010): scouts recruited from Sequoia-backed founders (Tony Xu/DoorDash, Sam Altman, Brian Chesky/Airbnb, Drew Houston & Arash Ferdowsi/Dropbox, Jason Calacanis), via founder recommendations, and campus ambassadors (Harvard, Stanford); also reputation/social-media following. Scouts onboarded in 2-year cohorts, given **$100K each to invest in a handful of companies** from a dedicated **$180M scout fund**. Scouts write investment memos, discuss deals on the "Threads" platform; carry in the fund is **shared across all scouts** (everyone benefits when one scout finds a winner). Sequoia does not take information rights or board seats on scout deals; scout money wires literally say "Sequoia." Known scout-sourced hits: **Uber and Stripe**.
- **a16z scouts**: Marc Criollo (TechCrunch): *"we use scouts, but they are responsible for zero percent of our seed-stage deals"* — the program is an independent function serving two purposes: (1) relationship-building with key people/influencers who may become entrepreneurs, (2) deal-flow visibility ("see what activity is happening now and draft off that judgment").
- **First Round's Dorm Room Fund** (2012, spun out 2026 with a $12.5M fund): $500K per city, ~10–11 students per team, ~$20K uncapped-convertible-note checks; students source and decide unilaterally (First Round signs off); 200+ portfolio companies; hits include **Brooklinen, Stacks, Snackpass**.
- **Pear (Pear Fellows + PearX)**: Pear Fellows — students selected from hundreds of applicants work directly with the investment team to *discover founders and make investment decisions* (37 alumni now VCs, incl. a Lightspeed GP). Pear Competition: **$100K uncapped** checks; PearX accelerator: **$500–750K @ $10M**, 14-week program, ~20 companies per cohort; Pear Seed: up to $3M. PearX hits: **Viz.ai (valued $1.2B in 2022), Affinity ($620M Series C valuation), Valar Labs ($22M Series A)**; **82% of companies raised follow-on funding** in the program's earlier years.

### 1B. Observable early signals (quantified where possible)

What top VCs say they track in the founder/company, with thresholds where stated:

- **Tenacity / "cockroach" factor**: Paul Graham (YC, on Airbnb): *"You guys are like cockroaches. You just won't die."* Observable proxy: months surviving past when they should have died; founders doing things that don't scale (PG told Airbnb to go to NYC, meet hosts, stay with them, re-photograph listings). Airbnb's signal: weekly revenue **$460 → $1,400 by Feb 2009**, reaching "ramen profitability."
- **Rate of iteration**: thevcfactory.com argues the most overlooked predictor is *how a founder learns* — do they iterate blindly or analyze what works and why? Do they change course when new data contradicts assumptions? Observable: cadence of product changes per week/month; speed of incorporating user feedback.
- **Founder–market fit (the "why you" test)**: startupfortune.com: seed VCs assess in the first minutes whether the founder's "why you, why now" answer cites a *specific memory* (load-bearing evidence) vs. a generic mission statement (a negative signal). YC structures interviews around founder-specific questions in the first minutes rather than product demos.
- **Non-obvious backgrounds / outside the pattern**: Ada Ventures' first-of-its-kind study debunking pattern matching: diverse and non-diverse unicorn founders share the vast majority of traits; where they differ, diverse founders showed *less* tentativeness and more present-focus and "communion" (pro-social leadership) language — traits linked to better exits. Funding gap is perception, not potential — i.e., scanning beyond Stanford/CS-male pattern-matching finds mispriced talent.
- **Early weird traction**: small absolute numbers, large slopes — Airbnb's $460/wk → $1,400/wk in weeks; Sequoia scout Jason Calacanis's 2-word Uber memo: "Cabs suck." (pain density > polish).
- **Technical depth on hard problems**: Figma's Dylan Field spent 3.5 years in stealth on a browser-based design engine — "a steep technical challenge" — before launch; Index/Greylock bet on the difficulty itself as the moat.
- **Power-law fund math sets the bar**: Correlation Ventures data (21,000 investments 2004–13; 27,000 in 2009–18): **65% of financings are partial or complete write-offs; 10% return >5x; 10% of the portfolio drives all fund returns.** AngelList (1,808 investments): the 0–1x bucket averages **-81%**. Horsley Bridge: 7,000 investments over 1975–2014, same power-law shape (fitted α≈2.05). Peter Thiel's formulation: *"the best investment in a successful fund equals or outperforms the entire rest of the fund combined."* Operational consequence: a startup must plausibly be worth $1–2B (for a typical fund) — a likely $50–100M exit is a fund-math *failure* — so VCs filter for fund-returning potential, not survival probability.
- **Survival base rates**: Carta data — **a quarter to a third of seed companies reach Series A within two years** (worse for 2022-vintage cohorts). Profit concentration: 90% of VC investment *profits* are generated by ~5% of VCs (Euclid analysis of 12,151 VCs, 143,096 investments, 1996–2025).

### 1C. Famous example

**Airbnb — found via the "cockroach" signal, rejected by the establishment.**
- Late 2008: broke founders Brian Chesky, Joe Gebbia, Nathan Blecharczyk selling self-made cereal boxes ("Obama O's" and "Cap'n McCain's" at $40/box) to clear credit-card debt; "on the verge of quitting" (phys.org/Nathan Blecharczyk).
- Jan 2009: YC interview going badly until Gebbia pulls out a cereal box and explains *they made and sold it to fund the company*. Paul Graham: *"Wow. You guys are like cockroaches. You just won't die."* YC invests **$20,000 for 6%** — backing the founders, explicitly not the idea.
- Graham's prescription: "do things that don't scale" — go to NYC, meet hosts, stay with them. Weekly revenue $460 → $1,400 by Feb 2009 → ramen profitability.
- **Sequoia (Greg McAdoo) then led a ~$600,000 seed round in 2009** (later $7.2M Series A with Greylock, Nov 2010).
- **IPO Dec 10, 2020 at ~$86.5B valuation.** YC's $20K stake and Sequoia's $600K seed both compounded >10,000x in outcome terms.

Second scout-program example: **Uber via Sequoia scout Jason Calacanis.** Calacanis flagged it to Sequoia pre-fame; Sequoia passed — then Roelof Botha asked *"What if we'd just given you some money to make those investments?"* Calacanis's scout memo on Uber was two words — **"Cabs suck."** Sequoia approved the scout investment; the stake grew to **"over nine figures"** (from ~$600K Calacanis deployed across 20 scout bets).

### 1D. Sources

- Sequoia scout mechanics (TechCrunch, 2018): https://techcrunch.com/2018/01/16/sequoia-capital-just-closed-a-giant-new-seed-fund-and-heres-how-it-works/
- Sequoia scout Europe, $100K/2yr cohorts, Uber+Stripe hits (Sifted): https://sifted.eu/articles/sequoia-scout-programme-europe
- Calacanis / "Cabs suck" / Uber nine figures (TechCrunch, 2019): https://techcrunch.com/2019/06/07/a-peek-inside-sequoia-capitals-low-flying-wide-reaching-scout-program/
- Inside the VC scout world — Lightspeed's 42-scout class, exclusivity norms (nytech.media): https://nytech.media/inside-the-secretive-world-of-venture-capital-scouts/
- a16z scouts = 0% of seed deals, two functions (TechCrunch): http://business.theantlersamerican.com/theantlersamerican/news/read/41745458/andreessen_horowitz_just_rolled_out_a_$400_million_fund_that%E2%80%99s_expressly_for_seed_deals
- Dorm Room Fund mechanics, $20K notes, student-run (TechCrunch, 2013): https://techcrunch.com/2013/02/25/first-round-expands-500k-student-run-investment-arm-dorm-room-fund-to-new-york-city-universities/
- Dorm Room Fund spin-out, $12.5M, 200+ companies, Brooklinen/Stacks/Snackpass (Technical.ly): https://technical.ly/startups/dorm-room-fund-spun-out-first-round-capital/
- Pear Fellows, Pear Competition $100K, PearX $500–750K @ $10M (pear.vc): https://pear.vc/pear-fellows-2022-cohort/
- PearX accelerator, Viz.ai $1.2B / Affinity $620M / Valar Labs, 82% follow-on (TechCrunch, 2024): https://techcrunch.com/2024/10/15/our-favorite-startups-from-pear-vcs-invitational-demo-day/
- HBR sourcing split + 300→3–5 funnel (via CAV Angels deck): https://cavangels.com/wp-content/uploads/securepdfs/2024/06/Deal-Sourcing-Analysis-and-Due-Diligence.pdf
- SignalFire 100 datasets, closed-loop ML (TechCrunch, 2023): https://techcrunch.com/2023/02/21/signalfire-900million-vc/
- Sourcing channels: thesis-outbound, data providers, open blogging (David Teten): https://teten.com/8724
- Correlation Ventures 65% write-offs / 10% >5x + Horsley Bridge 7,000-investment data (via VC portfolio-construction paper, arXiv): https://arxiv.org/pdf/2303.11013
- Seed→Series A: quarter to a third within 2 years (Carta, via Waveup): https://waveup.com/blog/series-a-benchmarks/
- Profit concentration: 90% of profits from 5% of VCs (Euclid): https://insights.euclid.vc/p/venture-is-not-an-asset-class-it
- Founders Fund's Airbnb: ~$150M at $2B valuation, second-most money made (Private Markets Insights / Brian Singerman): https://www.privatemarketsinsights.com/post/ownership-is-the-wrong-number-the-share-of-fund-behind-a-winner-is-what-returns-venture-singerman
- Airbnb cereal-boxes / cockroaches / $20K for 6% (gbspod, HN/Wired): https://gbspod.com/blog/brian-chesky-and-airbnb-the-100-billion-bad-idea and https://news.ycombinator.com/item?id=25375979
- Airbnb $600K Sequoia seed, $86.5B IPO (jumpstartmag): https://www.jumpstartmag.com/4-billion-dollar-startups-built-by-y-combinator-airbnb-stripe-doordash-and-coinbase/
- Airbnb $7.2M Sequoia+Greylock round, 50K listings (VentureBeat, 2010): https://venturebeat.com/technology/airbnb-funding
- Figma: $14M Series A, Greylock's John Lilly, 23-year-old Thiel Fellow (TechCrunch, 2015): https://techcrunch.com/2015/12/03/figma-vs-goliath/amp/
- Figma stealth 3.5 years, $200M at $10B (2021), 2025 IPO (Newcomer / Fast Company): https://www.newcomer.co/p/investors-rush-to-get-figma-shares and https://www.fastcompany.com/90939386/figma-dylan-field-dev-mode-future-ai-adobe?ref=target-is-new.ghost.io
- Debunking pattern matching, Ada Ventures study (Entrepreneur UK): https://uk.entrepreneur.com/entrepreneurs/first-of-its-kind-study-debunks-vc-pattern-matching/497970
- Founder learning as predictor (thevcfactory): https://thevcfactory.com/learn/
- Founder-market-fit assessment at seed (startupfortune): https://startupfortune.com/what-founder-market-fit-actually-means-to-seed-stage-vcs/

### 1E. Candidate algorithmic signals (VC)

1. **Founder-graph proximity to outlier founders** — shortest-path distance in a founder/alumni/employment graph (LinkedIn, GitHub, Crunchbase) to known unicorn founders and their early employees; Sequoia's "follow the entrepreneurs" as a computable centrality/score.
2. **Iteration velocity** — code commit + changelog + release cadence per week (GitHub, release notes); early weird traction as week-over-week growth slope on a small base (flag: ≥10% WoW for ≥8 weeks before meaningful revenue).
3. **Pain-density / "Cabs suck" detector** — NLP over user complaints/forums/reviews: high-frequency, high-intensity problem statements in a category with low existing-solution satisfaction; pain density × founder obsession (founder posting cadence about the problem).
4. **Hiring velocity** — headcount growth rate from employee-count datasets post-seed; expanding teams as a revealed-preference quality signal.
5. **Obscure-hard-problem index** — technical-depth signals (papers, patents, hard-tech repos, PhD-heavy team) × *inversely* weighted media/social attention: finds the "steep technical challenge, low hype" quadrant that thesis-driven firms love.

---

## Domain 2: Public-Market Finance — Finding Overlooked Stocks

### 2A. Detection method — how value investors find gems before the crowd

**1. Factor screens — start with the universe nobody reads.**
Step by step:
1. Define "overlooked": market cap below institutional thresholds (small/micro-cap, typically <$1–2B) — big funds literally cannot buy these without moving the price, so competition is thin.
2. Screen for cheapness: low P/E, low price-to-book, high free-cash-flow yield, low EV/EBIT (Fama-French *value* factor; Benjamin Graham–style net-nets are the extreme).
3. Add quality filters so you don't buy value traps: consistent revenue growth (Monster/Hansen's grew sales 31 years straight), insider ownership, low debt.
4. The Motley Fool's decade-by-decade "best stocks" research gives the pattern its motto — the top 10 performers of 1996–2005 were all: **(1) Obscure, (2) Ignored, (3) Small.** Nobody is looking at these names, so mispricings persist.

**2. The neglected-firm screen — measure attention directly.**
Arbel & Strebel (1982/83): rank firms by *research concentration* — the number of analysts regularly following the security. Buy the least-covered quartile. Their S&P-stock study (1972–1976) found **neglected stocks outperformed well-researched peers, and the effect persisted *over and above* the small-firm effect** — inattention is a separate, independent source of excess return. Bertin, Michayluk & Prather (2008) add the mechanism: neglected firms are less liquid (wider bid-ask spreads), so investors demand a **higher return premium** to hold them — the premium is compensation for illiquidity + uncertainty.

**3. Insider-buying filter — follow the people who know.**
Legal open-market purchases by officers/directors (SEC Form 4) are the strongest documented behavioral signal:
- **Lakonishok & Lee (2001, Review of Financial Studies)**: 1975–1995 data; stocks with heavy insider buying outperformed by **~6% annually over the next 12 months**; heavy insider *selling* only slightly underperformed. Buying ≫ selling in informativeness.
- **Jeng, Metrick & Zeckhauser (2003, Journal of Finance)**: insider purchases earned **abnormal returns >6%/yr**, concentrated in smaller firms; sales earned no significant negative abnormal return.
- **Seyhun (1986)**: firms with more insider purchases than sales earned **+4.3% abnormal return over 300 days** (−2.2% for net sellers); 60% of transactions occur in small firms.
- **Cohen, Malloy & Pomorski (2012)**: the critical filter — distinguish *routine* trades (predictable seasonal pattern for that insider → no predictive power) from *opportunistic* trades (deviations from the insider's own history → predict future returns). Implementation: screen out 10b5-1 plan sales and seasonal patterns.
- Asymmetry logic: buying is voluntary and exposes capital; selling is often liquidity/tax/diversification — and selling ahead of bad news carries legal risk, so insiders under-sell.

**4. 13F copycatting — draft off superinvestor judgment.**
Every quarter, managers with >$100M in US equities disclose holdings on Form 13F (45 days after quarter-end). Method: wait for filings, buy newly disclosed positions of elite investors.
- **Martin & Puthenpurackal ("Imitation Is the Sincerest Form of Flattery")**: analyzed Berkshire Hathaway's portfolio 1976–2006. A portfolio mimicking Buffett's *disclosed* purchases — bought the month *after* public disclosure — earned **24.6% annualized vs 12.8% for the S&P 500**; beat the S&P in **27 of 31 years**, by an average of **+11.14%/yr** (+8.56%/yr vs a Fama-French characteristic benchmark). $10,000 at 24.6% for 30 years → **>$7 million**. Crucially: the market *under-reacts* to Berkshire disclosures — buying at the start of the month after disclosure still earned **+10.75% abnormal return over the S&P**. Top 5 holdings averaged 73% of the portfolio ("diversification is an excuse for ignorance").
- Real-world cloner: Mohnish Pabrai built his fund on "shamelessly copying" Buffett — **517% return vs 43% for the market** over the cited period.
- Caveats (Investopedia; Motley Fool): 13Fs are **stale by up to 45 days**; positions may have been trimmed; by disclosure time the stock may already have run up; ETFs that package 13F-tracking are widely called a gimmick. Copycatting works best combined with independent judgment (Pabrai's "intelligent cloning": limit your pond to superinvestor holdings, then pick the one or two a year you truly understand).

**Independent screens vs copycatting — which wins?** Both beat the market historically, but on different terms: Buffett-cloning captured ~24.6%/yr (1976–2006, Martin & Puthenpurackal), while a mechanical small-cap-value screen compounded ~13.1%/yr (1928–2025, AAII/Merriman). Cloning rides one genius's judgment with 45-day staleness and concentration risk; independent screens are systematic, diversifiable, and don't depend on any individual's continued edge — but require discipline through decade-long drawdowns (size premium was *negative* 2004–2023).

### 2B. Observable early signals (quantified)

- **Neglect metrics**: analyst coverage ≤ 2 (vs. 15–20 for large caps); institutional ownership < 20–30%; zero sell-side initiations in 12 months — the Arbel & Strebel "research concentration" rank, bottom quartile.
- **Size/value screens**: market cap <$1B (micro-cap) or <$2B (small-cap); P/E and P/B in the bottom quintile of the universe; EV/EBIT < 8–10x.
- **Insider signal**: cluster of ≥2–3 officers/directors buying on the open market within 30–90 days (excluding plan/routine trades per Cohen-Malloy-Pomorski); net-buyer firms → +4–6%/yr abnormal (Seyhun +4.3%/300d; Lakonishok & Lee +6%/12mo).
- **Small-cap premium (the base rate)**: Banz (1981) → Fama-French (1992) three-factor model. Numbers: Fama-French U.S. Small Research Index **11.7%/yr vs 10.1%/yr** for large caps, 1927–2023 (**+1.6 pp/yr**); but **negative −1.2 pp/yr over 2004–2023** — the premium is real but episodic (Morningstar). Small-cap *value* specifically: **13.1%/yr vs 10.2%/yr** for the S&P 500, 1928–2025 (AAII/Merriman); $10,000 → **$12.2M vs $3.5M**. Post-recession snapback: in the 12 months after the Nov-1982 recession trough, Russell 2000 Value gained **41% vs 25.1%** for Russell 1000 (**+15.9 pp**).
- **January effect (small-cap seasonality)**: small caps historically averaged **5.8% in January vs 1.5%** for large caps (Keim-era studies); the effect has faded materially with tax-advantaged accounts and algorithmic trading (Nasdaq; fundlibrary).
- **13F edge**: +10.75%/yr abnormal return buying the month after Berkshire's disclosure (1976–2006); concentration 73% in top 5 holdings.

### 2C. Famous example

**Monster Beverage (formerly Hansen's Natural) — the best-performing U.S. stock of 30 years, found in the "obscure, ignored, small" bin.**
- Founded 1935 as a family juice company (Hansen's); filed for **bankruptcy 1988**; acquired and taken public in **1990** by Rodney Sacks and Hilton Schlosberg — trading for *pennies*.
- Launched the Monster Energy drink in **2002**; sales then grew consistently for **31 straight years** (Stifel's Mark Astrachan: "you can't be as lucky as they've been for as long as they've been without being really good at running a business").
- Numbers: from **Feb 14, 1994** to ~2024, the stock appreciated **~200,000%** — **$1,000 → ~$2 million** (South Florida Reporter). Motley Fool / Capital IQ decade rankings: **#1 U.S. stock of 1997–2006 at +25,538% from a $10M market cap**; #1 of 1998–2007 at **+19,449% from a $16.5M market cap** — beating Apple, Celgene, and Green Mountain Coffee in both windows.
- Why it was a gem: a bankrupt penny-stock juice company with new operators quietly building a new category (energy drinks) — zero analyst attention, micro-cap, misunderstood business. Exactly the Arbel & Strebel neglected-firm profile plus the Motley Fool's "obscure, ignored, small" triad.

### 2D. Sources

- Neglected-firm effect, Arbel & Strebel — abstract, S&P 1972–1976, persists beyond size effect: https://sci-hub.box/storage/2024/5070/74540df13260b345abb9dfcf7ae6785a/arbel1982.pdf
- Neglected-firm effect explainer, Bertin/Michayluk/Prather 2008 liquidity finding (Stockopedia): https://www.stockopedia.com/content/the-neglected-firm-effect-in-search-of-superior-returns-from-unloved-stocks-67800/
- "Obscure, ignored, small" top-10-stocks research, Hansen Natural #1 (Motley Fool, 2008): https://www.fool.com/investing/small-cap/2008/06/18/the-markets-10-best-stocks-revealed.aspx and https://www.fool.com/investing/small-cap/2007/01/31/the-markets-10-best-stocks-revisited.aspx?v=729201505
- Small-cap premium 1927–2023 (+1.6pp) and 2004–2023 reversal (Morningstar): https://www.morningstar.com/alternative-investments/what-happened-size-premium
- Small-cap value 13.1% vs S&P 10.2%, 1928–2025; $10K→$12.2M vs $3.5M (AAII): https://www.aaii.com/journal/article/547424-is-the-small-cap-value-premium-dead
- Post-recession small-cap value snapback +15.9pp (fa-mag, Fama-French/Ibbotson): https://www.fa-mag.com/news/small-cap-value-is-beautiful-again-4212.html?print
- Insider buying: Lakonishok & Lee +6%/yr, Jeng-Metrick-Zeckhauser >6%/yr, Seyhun 4.3%/300d, Cohen-Malloy-Pomorski routine-vs-opportunistic (skill-library summary): https://github.com/npbuilds/skill-library/blob/HEAD/./skills/investing/special-situations/insider-signals/SKILL.md and https://www.insidermonkey.com/insider-trading/education-center/academic-studies-on-insider-trading
- Buffett 13F cloning: 24.6% vs 12.8%, 27/31 years, +10.75% post-disclosure (Martin & Puthenpurackal via Motley Fool / Insider Monkey): https://www.fool.com/investing/value/2007/11/26/copy-warren-buffett-and-beat-the-pros.aspx and https://www.insidermonkey.com/blog/imitating-warren-buffetts-stock-picks-11378/
- Mohnish Pabrai cloning: 517% vs 43% (DataDrivenInvestor): https://medium.datadriveninvestor.com/how-mohnish-pabrai-beat-the-market-by-shamelessly-copying-other-investors-594cf145e6eb
- 13F ETF caveats — stale filings, "gimmick" critique (Investopedia): https://www.investopedia.com/downsides-to-copying-billionaire-investments-11757073
- January effect 5.8% vs 1.5% and its fade (FasterCapital / Nasdaq): https://fastercapital.com/topics/historical-evidence-against-market-timing.html and https://www.nasdaq.com/articles/january-effect-myth-or-market-opportunity
- Monster Beverage: ~200,000% since Feb 1994, $1K→~$2M, 31 years of sales growth (South Florida Reporter): https://southfloridareporter.com/why-monster-beverage-is-the-best-performing-stock-of-the-last-30-years-video/
- Monster 1990s SEC filing, Hansen's early performance graph: https://investors.monsterbevcorp.com/static-files/20ddae38-1d3b-4889-8b0a-2599b709d9a1

### 2E. Candidate algorithmic signals (finance)

1. **Neglect index** — (analyst coverage count) × (institutional ownership %) × (media-mention volume), all inverted; bottom-decile "attention score" defines the neglected universe (Arbel & Strebel research-concentration rank, computable daily).
2. **Opportunistic insider-buying cluster** — ≥2 officers/directors open-market buying in 90 days, filtered against each insider's own seasonal history (Cohen-Malloy-Pomorski routine-vs-opportunistic); restricted to small caps where the +6%/yr effect concentrates.
3. **Small-cap value composite** — market cap <$1–2B + bottom-quintile P/B and P/E + positive 3-yr revenue CAGR + low debt; the 13.1%/yr long-run factor basket.
4. **13F momentum** — superinvestor newly disclosed positions (Buffett, Druckenmiller, Burry, Klarman) where the stock is still within ±5% of the estimated purchase price (i.e., the crowd hasn't front-run the disclosure yet); exploits the +10.75% post-disclosure drift.
5. **Unfollowed earnings surprise** — positive earnings surprise ≥5% with zero analyst estimate revisions in the following 5 trading days: post-earnings-announcement drift in the neglected bin, where no one is updating models.

---

## Cross-domain notes (for algorithm design)

- Both domains exploit **attention asymmetry**: the gem is mispriced because too few qualified eyes are on it (scout networks exist precisely because partners can't look everywhere; analyst coverage is the public-market analog).
- Both use **revealed-preference signals over stated claims**: insider buying and founder iteration velocity are "money/skin where the mouth is" signals; both literatures stress the asymmetry (insider *buying* ≫ selling; founder *action* ≫ pitch).
- Both are **power-law / fat-tail games**: VC returns follow α≈2.05; public-market decade winners are dominated by a handful of obscure names (+25,538% Hansen's). Gem-detection should optimize for right-tail recall, not average accuracy.
- Both have **documented decay**: the size premium reversed 2004–2023; the January effect faded; Buffett's alpha compressed as Berkshire scaled. Any signal needs a freshness/validity monitor.
