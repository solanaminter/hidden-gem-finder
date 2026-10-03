# Hidden-Gem Detection: Cross-Domain Research Brief

**For the hidden-gem-finder project** — building quantified gem-detection algorithms from real-world observation, then applying them to agent swarms.
**Date:** 2026-10-02. Six domains surveyed via three parallel research tracks. Full detail lives in the part files; this brief condenses each domain to method + quantified signals + example + sources.

- `research/part-vc-finance.md` — venture capital scouting + public-market finance (full)
- `research/part-science-music.md` — sleeping beauties + music/entertainment (full)
- `research/part-sports-products.md` — sports/hiring talent scouting + product/app discovery (full)

---

## Domain 1: Venture Capital Scouting

**Detection method.** Top firms run three sourcing machines at once: (1) *thesis-driven outbound* — define the change creating company formation, map 15–40 companies, contact founders before they raise, publish the thesis to attract self-selecting inbound (10–15% of active VCs blog); (2) *founder-graph traversal* — Sequoia's Bill Coughran: "follow the entrepreneurs," letting successful founders' networks surface the next ones; (3) *scout networks* — Sequoia's $180M scout fund ($100K per scout, 2-year cohorts, carry shared across all scouts) sourced Uber and Stripe; First Round's Dorm Room Fund ($20K student checks) produced Brooklinen/Stacks/Snackpass; Pear's Fellows+X accelerator hit Viz.ai ($1.2B) and Affinity ($620M). SignalFire layers ML over 100+ proprietary datasets in a closed loop.

**Observable early signals (quantified).** HBR: deals come 30% firm-initiated / 32% ex-colleague referrals / 20% investor referrals; funnel ~300 deals/yr → 3–5 closes (~1–1.7% close rate). Founder signals: "cockroach" tenacity (Airbnb: $460/wk → $1,400/wk revenue in weeks, ramen profitability); iteration velocity (product changes per week, speed of incorporating feedback); founder–market fit via specific memories not mission statements; early weird traction = small absolute numbers, large slopes; technical depth on hard problems (Figma: 3.5 years stealth on a browser engine). Power-law math sets the bar: Correlation Ventures (21k investments): 65% write-offs, 10% return >5x, 10% of the portfolio drives all fund returns; seed→Series A within 2 years is only 25–33% (Carta).

**Famous example.** Airbnb: broke founders selling $40 cereal boxes to clear debt; YC invested $20K for 6% on the founders not the idea ("You guys are like cockroaches"); Sequoia led the ~$600K seed in 2009; IPO Dec 2020 at ~$86.5B. Uber via Sequoia scout Jason Calacanis: his two-word memo — "Cabs suck" — became a nine-figure stake.

**Sources.** https://techcrunch.com/2019/06/07/a-peek-inside-sequoia-capitals-low-flying-wide-reaching-scout-program/ · https://arxiv.org/pdf/2303.11013 (portfolio power laws) · https://techcrunch.com/2023/02/21/signalfire-900million-vc/

## Domain 2: Public-Market Finance

**Detection method.** (1) *Neglect screens* — Arbel & Strebel (1982/83): rank firms by analyst coverage ("research concentration"); buy the least-covered quartile. Their S&P study (1972–76) found neglected stocks outperform *beyond* the size effect — inattention is an independent return source (mechanism: illiquidity premium, Bertin et al. 2008). (2) *Insider-buying filter* — Lakonishok & Lee (2001): heavy insider buying → ~+6%/yr over 12 months; Cohen, Malloy & Pomorski (2012): the critical refinement is routine vs *opportunistic* trades (deviations from an insider's own seasonal history predict; routine trades don't). Buying ≫ selling in informativeness. (3) *13F copycatting* — Martin & Puthenpurackal: mimicking Buffett's disclosed purchases earned 24.6%/yr vs 12.8% S&P over 30 years, beating the index in 27 of 31 years (+10.75% post-disclosure drift — the market under-reacts to disclosures). (4) *Small-cap value factor* — 13.1%/yr vs 10.2% S&P, 1928–2025 ($10K → $12.2M vs $3.5M), but episodic: the size premium was negative 2004–2023.

**Observable early signals (quantified).** Neglect: analyst coverage ≤2, institutional ownership <20–30%, zero initiations in 12 months. Screens: market cap <$1–2B, P/E and P/B in bottom quintile, EV/EBIT <8–10x. Insider: cluster of ≥2–3 officers buying open-market within 90 days (excluding plan trades) → +4–6%/yr abnormal. 13F: superinvestor new position still within ±5% of estimated purchase price.

**Famous example.** Monster Beverage (Hansen's): bankrupt penny-stock juice company, $10M market cap; launched Monster Energy 2002; sales grew 31 straight years; Feb 1994→2024: ~+200,000% ($1K → ~$2M); #1 US stock of 1997–2006 at +25,538%. The Motley Fool triad: obscure, ignored, small.

**Sources.** https://www.fool.com/investing/small-cap/2008/06/18/the-markets-10-best-stocks-revealed.aspx · https://www.fool.com/investing/value/2007/11/26/copy-warren-buffett-and-beat-the-pros.aspx · https://www.aaii.com/journal/article/547424-is-the-small-cap-value-premium-dead

## Domain 3: Science — Sleeping Beauties

**Detection method.** Ke, Ferrara, Radicchi & Flammini (2015, PNAS) defined the parameter-free **beauty coefficient B** — the normalized area between a paper's citation curve and the straight line to its peak year — and applied it to 22.4M papers: sleeping beauties are a *continuous spectrum, not rare*. Van Raan's "Grand Sleeping Beauty Equation": sleep length × sleep depth × awakening intensity follow power laws. Detection = compute B on rolling citation windows; flag papers whose B is rising while total volume is still low. Prediction is admittedly unsolved: triggers ("princes") are usually external events — a new technology, a Nobel, a pandemic — hard to foresee from citation data alone (Miura et al. 2021: can't predict *which* citation awakens an SB).

**Observable early signals (quantified).** The dominant pre-awakening feature: **~80% of top beauties have ≥75% interdisciplinary citations** — cross-field spread while volume is low. Prematurity markers: high text-novelty (embedding distance from contemporary literature) + low early citations. Trigger pattern: sudden citation burst from a cluster of recent papers in a *new* field (Kleinberg burst detection), or one high-impact recent paper. Author-Q mismatch: estimate author Q (Sinatra et al. 2016, Science: impact = Q × luck, Q fixed per scientist) and flag high-Q authors with unexpectedly low citations — the random-impact rule says the biggest hit is uniformly random in a career, so timing is noise, latent Q is signal.

**Famous example.** Hummers & Offeman (JACS 1958, "Preparation of Graphitic Oxide"): uncited ~45 years, awakened 2002–2004 by the graphene boom (2010 Nobel). Karl Pearson (1904, PCA's founding paper): slept ~98 years, awakened ~2002 by machine learning.

**Sources.** https://www.pnas.org/cgi/doi/10.1073/pnas.1424329112 (Ke et al.; PDF: https://arxiv.org/pdf/1505.06454) · https://link.springer.com/article/10.1007/s41109-021-00389-0 (Miura et al.) · DOI 10.1126/science.aaf5239 (Sinatra et al.)

## Domain 4: Music / Entertainment

**Detection method.** Data-driven A&R: Sodatone (acquired by Warner 2018) fused streaming + social + touring data with ML, tracking loyalty/engagement of a growing fanbase and "potential virality," plus fraud detection; Instrumental's TalentAI scans billions of data points/day from Spotify and social for genuine early momentum. Spotify's algorithmic stack weights **saves (highest) > playlist adds > completion/no-skip > repeats/shares/follows > passive streams**, with **immediate skips (<30s) strongly negative**. TikTok breaks on *sound adoption* — video-creates per stream, with a deliberate "simmer" phase of private sound saves before algorithmic boosting. Industry rule: **10–20% save-to-listener ratio** signals staying power.

**Observable early signals (quantified).** Save-to-listener 10–20%; below-baseline early skip rates in the first 72h; count/diversity of *independent* curator-playlist adds per week (the music analog of cross-field citations); true-fan density — Kevin Kelly's 1,000 True Fans math: 1,000 fans × ~$100/yr = $100K living; proxies: repeat-purchase rate, merch sell-through, direct subscriptions. For film: per-screen average vs marketing spend (Shawshank: $22K/screen in 33 theaters while flopping) + second-channel (rental/cable/VOD) velocity vs first-window decay.

**Famous example.** Lil Nas X, "Old Town Road": $30 beat from BeatStars, dormant ~3 months on SoundCloud/YouTube, exploded via the TikTok "Yeehaw Challenge" (millions of creations) → 19 weeks at #1, the all-time Hot 100 record. Billie Eilish's "Ocean Eyes": SoundCloud upload at 13 to send a link to her dance teacher → 1,000 plays day one → millions within months.

**The fundamental limit (Salganik, Dodds & Watts 2006, Science; 14,341 participants, 48 songs, 8 parallel worlds):** quality sets a floor and ceiling — "the best songs rarely did poorly, and the worst rarely did well" — but social dynamics choose the outcome ("Lockdown," ranked 26th on quality, finished 1st in one world and 40th in another). **Prediction must weight early weak social signals over pure quality scoring.**

**Sources.** https://www.wmg.com/news/warner-music-group-acquires-sodatone-33396 · https://kk.org/thetechnium/1000-true-fans/ · https://marketing.wharton.upenn.edu/wp-content/uploads/2018/09/09.18.2018-Watts-Duncan-PAPER-1-s_d_w_Science.pdf

## Domain 5: Sports / Hiring Talent Scouting

**Detection method.** The universal move: (a) pick the true outcome (wins, runs, job performance), (b) find the metric that predicts it but the market underprices, (c) measure the mispricing gap, (d) accumulate. Baseball: OBP+SLG (=OPS) vs the overvalued batting average/RBIs/"good face" — the 2002 A's won 103 games on a ~$40M payroll. NBA (Morey): expected points per shot — 3PT at 36% = 1.08 pts/attempt vs mid-range 0.79; ban the mid-range. Soccer (Brentford/Midtjylland): xG vs goals — buy high-xG/low-goals (undervalued), sell the reverse; Brentford kept Thomas Frank after 8 losses in 10 because xG said the process was sound → promoted 2021. NFL (Massey & Thaler's "Loser's Curse"): expected surplus value peaks mid-round; trading down gained +5.4 man-starts/season. Hiring (Google/Bock): interview scores had "zero relationship" with performance, GPAs "worthless"; what predicts is work samples (~29% variance), general cognitive ability (~26%), structured interviews (~26%) — the "Rule of Four" hits 86% decision confidence. Referrals: ~40% lower attrition (RCT); grit predicted West Point retention where aptitude tests failed.

**Observable early signals (quantified).** Mispricing ratio: ground-truth-metric percentile ÷ market-price percentile within peer group (top decile = shortlist). xG surplus/deficit ≥0.15 goals/game = buy signal. Combine-vs-tape residual: college production percentile minus athleticism percentile (positive = undervalued). Hiring: structured-interview + work-sample composite; grit proxy = ≥1 multi-year commitment with objective progression; prestige credentials down-weighted to ~0 for experienced hires.

**Famous example.** Scott Hatteberg, Oakland A's (2002): 32-year-old catcher with a ruined throwing elbow, signed for $950K to play first base — a position he'd never played. Hit .280/.374/.433 (3.4 WAR); his walk-off homer capped the 20-game win streak. Four Oakland seasons, $7.05M total: a middle-of-the-order bat at backup-catcher prices.

**Sources.** https://en.wikipedia.org/wiki/Moneyball · https://d33gy59ovltp76.cloudfront.net/news/how-brentford-fcs-data-revolution-turned-the-premier-league-upside-down · https://arxiv.org/pdf/2411.10400 (draft-value replication) · https://www.fastcompany.com/3013389/yes-you-can-get-a-job-at-google

## Domain 6: Products / Apps Discovery

**Detection method.** Every platform is a front-loaded amplification window with a trust gate: Product Hunt rewards first-2-hour velocity (practitioners target 80–100 upvotes in hour one; only ~19 products visible by default — a #20 finish out of ~300 launches at 45 upvotes was near-invisible, yielding 2 registrations); Steam's launch week *is* the game (<5% of titles recover later; year-1 ≈ 3.05× week-1); App Store editorial featuring is the breakout lever (*Pools* drew 70% of downloads from featuring). The breakout anatomy is always **two-stage ignition**: (a) stored high-intent community pre-launch (Stardew Valley's forums + Greenlight votes; Vampire Survivors' itch.io + Phaser Discord), then (b) a tastemaker converts it into a visible spike (Twitch streamers, YouTubers, PH hunter, Apple editors). Crossing Steam's "Overwhelmingly Positive" (≥95% positive, ≥500 reviews) with accelerating review velocity is the strongest known sustained-breakout signal.

**Observable early signals (quantified).** Velocity gate: window metric ÷ category median (>2× = candidate). Depth-over-breadth: (comments + reviews + saves) ÷ (upvotes + wishlists + impressions) — high depth at modest breadth = gem; the reverse = vanity (the 45-upvote/2-registration pattern). Comment/upvote ratio 0.08–0.12 (healthy). Trust-threshold crossing: rating percentile × review velocity, with a step-up at platform gates. Tastemaker ignition count in the first 72h. Conversion-mismatch: wishlist→sales vs the 20%-median / 36%-mean baseline (Power Of Ten: 12K wishlists → 1.9% conversion → ~300 sales; Doomblade: 20K wishlists, 90% positive, <5K sales — quality without reach is invisible).

**Famous example.** Vampire Survivors: solo dev, $3 auto-shooter, itch.io Oct 2021 → streamer pickup → 1M+ copies in 2–3 months of Steam early access → 27M+ players. Stardew Valley: 4.5 years solo, 425K copies in 12 days, 20M+ copies lifetime.

**Sources.** https://www.gamesindustry.biz/gamediscoverco-founder-its-not-selling-out-to-use-metrics-in-development · https://gameworldobserver.com/?p=20619 (Doomblade) · https://mobilegamer.biz/apples-app-store-team-reveal-their-tips-and-tricks-for-getting-featured/

---

## Cross-domain invariants — the 4–6 patterns in EVERY domain

**1. Attention is the mispricing mechanism: gem = quality ÷ attention.**
Every domain's gems exist because too few qualified eyes are on them — analyst coverage (neglected-firm effect), scout networks (partners can't look everywhere), sleeping beauties (the right field isn't looking), indie games (attention-per-competitor, not absolute attention), founders (pattern-matching blind spots), songs (no playlist curator yet). The detector's first move is always to *measure attention directly* — coverage counts, follower counts, playlist adds, media mentions — and hunt where it is thin. Inverted attention is the universal screening variable.

**2. Efficiency ratios beat raw totals.**
Every domain converges on per-unit intensity over scale: save-to-listener (10–20%), per-screen average ($22K Shawshank while flopping), xG per shot, OBP (not hits), comment/upvote (0.08–0.12), insider-buying *rate*, iteration velocity. Gems show high conversion efficiency at low volume; vanity metrics (streams, upvotes, wishlists, batting average, interview smoothness) measure exposure, not quality. The algorithm: intensity = engagement-or-outcome ÷ exposure, ranked within peer group.

**3. Find the predictive metric the market underprices, then measure the gap.**
This is the master algorithm, identical in all six domains: (a) define the true outcome (wins, returns, citations, job performance, sustained revenue); (b) identify the metric that predicts it but the market doesn't price (OBP not BA; xG not goals; structured interviews not GPA/charm; saves not streams; cross-field citations not raw counts; insider buys not analyst ratings; iteration velocity not pitch polish); (c) rank candidates by predictive-metric percentile ÷ market-price percentile. The 2002 A's, Brentford, Buffett-cloners, and Spotify's algorithm are all running this same computation.

**4. Revealed preference over stated claims.**
Insider buying (capital at risk) ≫ analyst opinions; founder iteration velocity ≫ pitch decks; repeat listens and saves ≫ streams; referral hires ≫ resumes; commit cadence ≫ claims. Every literature stresses the asymmetry (insider *buying* ≫ selling; founder *action* ≫ pitch). The detector weights what agents *do with their own resources* — money, time, reputation — over what they *say*. For agent swarms: watch what agents spend compute on and what they re-use, not what they output once.

**5. Two-stage ignition: stored intent + tastemaker trigger.**
Gems don't go linear; they store potential, then ignite: Vampire Survivors (Discord → streamers → Steam algo); Lil Nas X (3-month dormancy → TikTok meme → Billboard); sleeping beauties (dormant paper → "prince" paper/event → citation explosion); Airbnb (cockroach survival → YC → Sequoia); Product Hunt (warmed list → hunter → front page). The detector watches for the *combination*: high stored intent (wishlists, saves, community depth, cross-field diffusion at low volume) AND a trigger event (tastemaker pickup, prince citation, scout memo, editorial feature). Either alone is noise; together they are the breakout signature.

**6. Edges decay — the detector must be adaptive, not hard-coded.**
Moreyball went from revolution to orthodoxy to "abolish the corner 3"; the size premium reversed 2004–2023; the January effect faded; 13F-tracking ETFs became a gimmick; Moneyball's OBP edge got priced in. Every inefficiency in this brief has a documented half-life. The meta-invariant: continuously re-estimate *which* metrics are currently underpriced and monitor each signal's validity over time. A gem-finder that hard-codes yesterday's mispricing becomes tomorrow's consensus — and consensus is where gems go to die.

**Corollaries for algorithm design** (from the parts' signal lists): optimize for right-tail recall, not average accuracy (VC α≈2.05; TikTok: 10% of songs = 95% of creations; Monster +200,000% — the game is finding the tail); respect the MusicLab limit (quality sets floor/ceiling, social dynamics choose outcomes — weight early *social* signals over pure quality scoring); and treat "obscure + hard + tenacious" as the highest-expected-value quadrant (Figma's 3.5-year stealth engine, Monster's 31-year sales growth, Pearson's 98-year sleep).
