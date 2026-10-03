# Hidden-Gem Detection: Sports/Hiring Talent Scouting × Product/App Discovery

*Research brief for quantified gem-detection algorithms. Compiled 2026-10-02 from web research.*
*The core principle shared across every domain below: the market prices the wrong metric, so gems are found by measuring what actually predicts outcomes and comparing it to what the market rewards.*

---

## Domain 1: Talent Scouting (Sports "Moneyball" + Hiring)

### Detection method (step by step)

**Baseball (Billy Beane / Paul DePodesta, Oakland A's):**
1. Pick an outcome that matters: wins, which are driven by runs scored.
2. Find which player stats actually correlate with runs: on-base percentage (OBP) and slugging percentage (SLG), combined as OPS. The old scouting orthodoxy priced batting average (BA), RBIs, stolen bases, and subjective "good face" traits instead.
3. Scan the market for players whose OBP/OPS is high but whose price is low because the market rewards the wrong metrics: injury-discounted veterans (Scott Hatteberg, catcher with a ruined throwing elbow, converted to first base — a position he'd never played), aging players (David Justice), and college prospects with ugly bodies but elite plate discipline (Jeremy Brown).
4. Accumulate enough of these mispriced assets on a small payroll that the ensemble reproduces the lost production of departed stars (the book's math: Giambi .477 OBP + Damon .324 + Saenz .291 ≈ .364 composite; the replacements younger Giambi + Justice + Hatteberg (.352 OBP in 2001) could match it for a fraction of the cost).
5. Important corrective (the "Moneyball Myth" literature): this was *one piece* of a 2000–06 run that averaged 95 wins. The real engine was three homegrown aces (Barry Zito, Tim Hudson, Mark Mulder) drafted through the *traditional scouting system* the book derides. Gem detection = stats + scouting, not stats instead of scouting. Jeremy Brown, lionized in the book for his stat profile, played only 5 MLB games.

**NBA (Daryl Morey, Houston Rockets — "Moreyball"):**
1. Compute expected value per shot type: a 3-pointer at 36% accuracy = 1.08 points per attempt vs. a 2-pointer at 50% = 1.00; shots at the rim ≈ 1.2–1.28; mid-range jumpers ≈ 0.79. Conclusion: the mid-range jumper, the most-practiced and most-aesthetic shot, is the least efficient shot in basketball.
2. Rebuild the roster around the three efficient shot zones (rim, corner 3s, free throws) and ban the mid-range. Acquire undervalued assets that fit: 3-and-D role players, and a centerpiece (James Harden) whose shot profile was already 81% non-midrange in Oklahoma City.
3. Bonus mechanics: more possessions per game (statistically favors the better team), corner 3s (shorter distance due to court geometry ≈ 1.16 pts/shot).
4. Market shift as proof: league 3PA/game went from ~14.7 (2001–02) to 35+ (2023–24); league midrange share fell from 43.6% (2011–12) to 29.3% while the Rockets cut theirs to 17.7% (2019–20). 3-point efficiency explained ~34% of variance in team wins over a 5-year window. Irony: Morey now argues the corner 3 made the game "unbalanced" and should be abolished — the edge decayed once everyone adopted it.

**Soccer (Matthew Benham's Brentford / FC Midtjylland):**
1. Use expected goals (xG) as the ground-truth measure of chance quality, not goals scored. A striker with high xG but few goals is *undervalued* (buy signal); one with many goals but low xG is *overvalued* (sell signal).
2. Apply xG models cross-league: Midtjylland's model ranked every European club "as if they competed in the same league," so a standout in the Danish or French second division could be compared to Premier League players — buying talent in leagues the market ignores. (Tim Sparv signed in 2014 from Greuther Fürth because the model said the club "was good enough to play in the English Premier League.")
3. Buy from structurally undervalued pools (France's second division, lower Danish leagues; British domestic players carry a premium) and sell at peak xG-realized value — the "player trading" model.
4. Institutional patience: Thomas Frank lost 8 of his first 10 games as Brentford manager; the xG data showed the team's luck was rotten but the process was sound, so they kept him — and were promoted to the Premier League three years later (2021, first top-flight appearance since 1947).

**NFL (Cade Massey & Richard Thaler, "The Loser's Curse"):**
1. Compute each draft pick's *surplus value* = expected performance value (proxied by second-contract veteran salaries at that draft slot) minus the rookie contract cost at that slot.
2. Finding: the highest picks are massively overvalued relative to their NFL performance; expected surplus value *increases* through the early first round and peaks mid-round, with the best bargains in the mid-to-late first and second rounds.
3. Actionable trade: since the market's draft-value chart is much steeper than the surplus-value curve, teams systematically overpay to trade up. Over 14 years of drafts, teams that traded down gained ~5.4 extra man-starts per season at roughly the same Pro Bowl rate, for less money. The prescription: trade down, accumulate picks. (Example: in the 2013 Dolphins–Raiders deal, the 12th overall pick carried *higher* expected surplus value than the 3rd overall.)
4. On combine measurables: regressions show combine numbers explain at best ~21% of variance in career production (Career Approximate Value); only the 40-yard dash consistently correlates. College game production predicts far better. Positional arbitrage: offensive linemen are slightly *underdrafted* while defensive backs and tight ends are *overdrafted* relative to actual value.

**Hiring (Google: Laszlo Bock's *Work Rules!*, Project Oxygen, Project Aristotle):**
1. Google crunched tens of thousands of interviews against on-the-job performance and found interview scores had **"zero relationship"** with performance; brainteasers were "a complete waste of time"; GPAs and test scores were "worthless" (except a slight correlation for brand-new grads).
2. What *does* predict (from the Schmidt & Hunter 1998 meta-analysis of 85 years of research, cited by Bock): work-sample tests (~29% of variance explained), general cognitive ability (~26%), and structured interviews (~26%) — behavioral questions scored on a consistent rubric, decided by committee.
3. Operationalized: the "Rule of Four" — 4 structured interviews predict the hire/no-hire decision with 86% confidence; time-to-hire fell from ~6 months to 45 days. Dropped the college-degree requirement; the best students from *any* school outperform the average (60–70th percentile) Ivy League students — cast a wider net.
4. Project Oxygen (set out to prove managers don't matter; proved the opposite): 8 trainable behaviors distinguish great managers — coaching, empowering, showing interest in the person, etc.
5. Project Aristotle (studied 180 teams): five dynamics of effective teams, in order — psychological safety (runaway #1), dependability, structure & clarity, meaning, impact. "Who is on the team matters less than how the team interacts." Observable proxies on the best teams: equal conversational turn-taking, high social sensitivity.
6. Overlooked-signal research: **Grit** (Duckworth) predicted West Point retention where aptitude tests did not (~20% of cadets dropped out; grit separated stayers from leavers), and sales-job retention; resume-level proxy = "multi-year commitments with evidence of progress" (per Duckworth herself), which she says predicts the same outcomes as questionnaire measures. Caveat: meta-analytic work finds grit overlaps heavily with conscientiousness, so its *incremental* validity is contested. **Referrals**: Burks, Cowgill, Hoffman & Housman (QJE 2015, personnel data from 9 large firms) — referred applicants are more likely to be hired and to accept, and 10–30% less likely to quit; a later RCT finds referral hires have ~40% lower attrition and that a referral program cuts overall store turnover ~15%. Ohio State study: referral hires retain 25% better; Jobvite: 46% one-year retention for referral hires vs. 33% for job-board hires. Ashby 2021–24 data: 40% referred-to-interview conversion vs. ~0.2% for inbound.

### Observable early signals (quantified)

- **Metric divergence:** a player whose OPS is in the top quartile of their position but whose salary is in the bottom quartile = gem candidate. In 2002 the A's ran a ~$40M payroll to 103 wins and the AL West title while the Yankees and Red Sox carried ~$235M *combined* — the win-per-dollar ratio, not the win total, was the inefficiency detector.
- **xG surplus/deficit:** player or team xG-for minus actual goals. A striker underperforming xG by ≥0.15 goals/game over a season is a buy candidate; a team whose xG differential is far below its point total is due for regression (Brentford kept Frank after an 8-in-10 losing start because xG said the process was fine).
- **Trade-down surplus:** any draft trade where expected-surplus-value(received picks) / expected-surplus-value(given picks) > 1.2 against the market chart is a positive-EV move; historically teams capture +5.4 man-starts/season doing this systematically.
- **Combine-vs-tape residual:** prospect's college production percentile minus combine-athleticism percentile; positive residuals (production without elite measurables) are the undervalued pool.
- **Hiring screens:** (a) structured-interview score + work-sample score predict; (b) resume grit proxy = ≥1 multi-year commitment with objective progression; (c) referral hires retain ~40%+ better than job-board hires; (d) prestige credentials (GPA, Ivy brand) add ~zero beyond the above for experienced hires.

### Famous example (named, with numbers)

**Scott Hatteberg, Oakland A's (2002):** A 32-year-old catcher coming off throwing-elbow surgery, released by Colorado, signed by Oakland for **$950,000** (one year + incentives) to play a position — first base — he had never played. In 2002 he hit **.280/.374/.433** with 15 HR, 61 RBI, and **3.4 Wins Above Replacement**; his **.374 OBP ranked 2nd on the team** (behind David Justice's .376) and he led the team with a .580 OBP in that year's playoffs. His walk-off pinch-hit homer on September 4, 2002 capped the A's **20-game winning streak**, then an AL record. Over four Oakland seasons he earned just **$7.05M total** (49 HR, 263 RBI, .269/.355/.396) — a middle-of-the-order bat at backup-catcher prices. Beane's own description of the edge: Hatteberg's on-base skill was "one of the most affordable skills at that time for small-market clubs."

### Sources

- Michael Lewis, *Moneyball* (2003) — the canonical account: https://en.wikipedia.org/wiki/Moneyball
- SI on how the 2002 A's were really built (GIambi .477/.324/.291 OBP math; 103 wins, 20-game streak): https://www.si.com/more-sports/2011/09/22/moneyball-impact
- The "Moneyball Myth" correction (Big Three pitchers were scouted traditionally; Jeremy Brown played 5 MLB games): https://www.thecrimson.com/article/2014/3/10/the-moneyball-myth/
- Scott Hatteberg 2002 line and the $950k signing: https://www.nbcsportsbayarea.com/mlb/as-free-agent-signing-anniversary-first-baseman-scott-hatteberg/1276189/ ; https://en.wikipedia.org/wiki/Scott_Hatteberg
- Moreyball expected-value math (1.08 pts/3PT vs 1.00 pts/2PT; midrange 0.79; shot-share shifts): https://thehoya.com/sports/brennan-how-daryl-morey-changed-the-nba/ ; https://datafield.dev/blog/basketball-analytics-beginners.html
- Brentford/Midtjylland xG revolution (Benham/Smartodds, Frank kept after 8-in-10, 2021 promotion, set-piece goals): https://d33gy59ovltp76.cloudfront.net/news/how-brentford-fcs-data-revolution-turned-the-premier-league-upside-down
- Transfer-value multiples (Ollie Watkins £1.8m→£28m, Maupay £1.8m→£20m, etc.): https://www.foottheball.com/news/thomas-frank-brentford-coaching-money-ball-xg-scouting-toney-premier-league-xp/
- Massey & Thaler, "The Loser's Curse" (2005/2013); trade-down +5.4 man-starts/season: https://www.nbcsports.com/nfl/profootballtalk/rumor-mill/news/richard-thaler-who-changed-thinking-about-the-nfl-draft-wins-nobel-prize-in-economics ; replication on 2013–2023 data: https://arxiv.org/pdf/2411.10400
- Combine vs. college production (college production far stronger; only 40-yard dash correlates): https://bleacherreport.com/articles/1535606 ; Harvard Sports Analysis regressions (≤21% variance explained): https://harvardsportsanalysis.org/2012/02/does-the-nfl-combine-matter-offense/
- Laszlo Bock / *Work Rules!*: zero-relationship interview scores, "worthless" GPAs, Rule of Four at 86% confidence, 6-month→45-day hiring: https://www.fastcompany.com/3013389/yes-you-can-get-a-job-at-google ; https://www.weforum.org/stories/leadership/googles-sharing-its-hr-secrets-can-you-make-them-work-in-your-organization/
- Schmidt & Hunter 1998 predictor strengths (work sample 29%, GCA 26%, structured interview 26%): cited in Bock's materials; summary: https://www.goodreads.com/book/show/48619436-google
- Project Aristotle five keys (180 teams, psychological safety runaway #1): https://www.leaderfactor.com/learn/project-aristotle-psychological-safety/
- Duckworth grit: West Point retention where aptitude failed; resume proxy = multi-year commitments with progress: https://www.linkedin.com/posts/angeladuckworth_how-do-you-find-grit-in-a-resume-look-activity-7468725588414095360-EZy7
- Referrals: Burks/Cowgill/Hoffman/Housman (QJE 2015) 10–30% lower quit rates: https://www.aeaweb.org/conference/2014/retrieve.php?pdfid=722 ; Bloom et al. RCT (~40% lower attrition, ~15% store-wide turnover cut): https://sites.insead.edu/facultyresearch/research/file.cfm?fid=64244

### Candidate algorithmic signals (computable)

1. **Mispricing ratio** — performance-on-ground-truth-metric (OPS / points-per-shot / xG-added) divided by market price (salary, draft slot, transfer fee). Rank assets by this ratio within their peer group; the top decile is the gem shortlist.
2. **Regression-to-process detector** — gap between process metric (xG differential, run differential, expected points) and actual results over a rolling window. Negative gaps = buy/hold signals (undervalued form); positive gaps = sell/avoid signals (overvalued luck).
3. **Trade-market arbitrage check** — compare any pick/asset trade against both the market price curve and the expected-surplus-value curve; flag trades where you gain ≥20% surplus value versus the market chart (the NFL trade-down rule).
4. **Validated-hiring score** — weighted combination of structured-interview rubric score, work-sample score, and a grit proxy (count of multi-year commitments with evidence of progression), with prestige-credential features (GPA, school rank) down-weighted to ~0 for experienced candidates.
5. **Team-context multiplier** — psychological-safety proxies (turn-taking equality, question-asking rate, blameless postmortems) as a multiplier on individual-skill sums, per Project Aristotle's finding that team interaction dynamics dominate individual talent in predicting effectiveness.

---

## Domain 2: Products / Apps Discovery

### Detection method (step by step)

**Product Hunt — how good-but-obscure products surface (and why most don't):**
1. **Launch mechanics:** the day runs 12:01am–11:59pm PT and the ranking algorithm rewards *early velocity* in the first few hours. The practical recipe: pre-warm an email list/community; launch at 12:01–12:15am PT; push hard in hour one (practitioners target 80–100 upvotes in the first hour) because the homepage's organic traffic votes on whatever is already on top.
2. **Hunter effect:** a well-connected hunter posting on your behalf generates 2–5× the initial upvotes of self-posting. The first 100–200 upvotes in the first two hours determine whether you crack the front page.
3. **The featured gate:** PH staff decide featuring, and the interface shows only ~19 products by default — everything below requires "Show more." A founder who finished ~#20 out of ~300 launches that day (45 upvotes, 27 comments) reported near-total invisibility: almost all activity came from people contacted directly, yielding **2 registrations**. Launch-day rank is thus a gatekeeper, not a measurement.
4. **Quality signals within the noise:** healthy launches hold a comment-to-upvote ratio of 0.08–0.12 (lower screams astroturf; much higher means curiosity is under-monetized). One practitioner modeled his launch as a logistic curve (r ≈ 0.58, K ≈ 736 upvotes, inflection t₀ ≈ 8:30am PT when 50% of votes land) and forecast within 2% of the actual total.
5. **The crucial caveat for gem detection:** launch-day success ≠ sustained success. PH is a one-day spike machine; relaunches are allowed only with substantial changes. A product can win the day and die the month. Comment *quality* (specific objections, feature requests, "shut up and take my money") predicts post-launch life far better than raw upvote counts.

**App Store — featuring and rating-distribution signals:**
1. **Editorial featuring is the breakout lever:** Apple's editorial team selects featured apps on innovation, design quality, UX, and cultural-moment fit — not downloads. Developers nominate via App Store Connect ≥3 weeks before launch (≥10 weeks for cultural-moment features). A recent example: *Pools* drew **70% of its downloads from editorial featuring**. Evaluation criteria named by Apple's editors: gameplay design/UI/mechanics, art and animation, sound and story, controls and performance, localization and accessibility.
2. **Charts are velocity machines:** top charts respond to download volume and engagement velocity in a window, so a coordinated launch spike (press + featuring + update) compounds. Rating *distribution* is the quality signal sophisticated users read: 4.8★ with 200 reviews and a right-skewed distribution (mostly 5★, few 1★) signals a loved niche product; 4.5★ with 50k reviews is a mass-market product whose rating reflects breadth, not intensity.
3. **The indie whitespace play:** recent analysis of indie-app traffic shows attention is thin-but-strong in categories like Food & Drink and Finance while makers crowd into Productivity. A 4.8★ indie app in a thin category with rising review velocity is exactly the "hidden gem" profile — the gem is where attention-per-competitor is high, not where absolute attention is high.

**Steam — how obscure games break out:**
1. **The harsh base rates (GameDiscoverCo / Simon Carless, surveying developers since 2020):** pre-launch wishlists convert to first-week sales at ~36% mean but only **~20% median**, with 1,000–2,000% variance between titles. Valve itself says wishlists barely move visibility. Review counts convert to sales at roughly **20–60×** (one review ≈ 20–60 owners). Fewer than **5%** of titles significantly improve their sales trajectory after the first few weeks — the launch window *is* the game. Year-1 revenue has a median of **3.05×** Week-1 revenue (for games grossing ≥$1K in week 1).
2. **The demo → wishlist → Next Fest funnel:** Steam Next Fest (3×/year) is the main algorithmic amplifier for unknowns; "most-played demos" lists create a secondary discovery chart. Pre-launch, devs track wishlist *velocity* (wishlists/day, with spikes from festivals/press) and demo-to-wishlist conversion.
3. **Review-score thresholds as trust gates:** Steam's bands are public — "Overwhelmingly Positive" requires **≥95% positive across ≥500 reviews**; "Very Positive" ≥80% with ≥50 reviews. Crossing into Overwhelmingly Positive with accelerating review velocity is the strongest known breakout signal; it feeds Steam's "More Like This" and discovery-queue placement.
4. **The cautionary counterexample — *Doomblade* (2024):** 20k wishlists, **90% positive** rating, Metacritic 83 — and fewer than **5,000 units sold**. Quality signals without reach = invisible. Contrast *Power Of Ten*: 12k wishlists, "Popular Upcoming" placement for 2–3 days, then a **1.9%** wishlist-to-sales ratio on launch day (~300 sales). Wishlists measure *intent to be reminded*, not intent to buy.
5. **Curator/streamer ignition:** the recurring breakout story is a tastemaker lighting the fuse — Twitch streamers for *Vampire Survivors*, YouTubers/streamers for *Stardew Valley*. Steam Curators provide a weaker but real version of the same effect (follower-count × engagement of the curator's audience).

**General obscure-product breakout mechanics:**
1. **Two-stage ignition:** (a) a high-intent core community is built *before* launch (Stardew Valley's Harvest Moon forums + subreddit + Steam Greenlight votes; Vampire Survivors' itch.io + Phaser-framework Discord), then (b) a tastemaker or algorithmic window converts that stored intent into a visible spike.
2. **Depth beats breadth:** a small, vocal, identity-invested community (mod-makers, fan artists, forum regulars) outperforms a large passive audience for conversion. The Dev.to indie analysis generalizes this: gems live where *attention per competitor* is high.
3. **The 72-hour window:** across PH (first 2–4 hours), Steam (launch week; <5% recover later), and the App Store (featuring window), algorithmic amplification is front-loaded. Products must arrive at the window with stored intent (wishlists, email lists, community) and a trust signal (reviews, ratings) ready to convert.
4. **Signal vs. vanity:** upvotes, wishlists, and downloads are vanity-prone (Power Of Ten's 1.9% conversion; the 45-upvote/2-registration PH launch). Depth metrics — comment quality, review velocity × rating percentile, curator/streamer pickup rate, repeat-engagement rates — are the real early-warning signals.

### Observable early signals (quantified)

- **Product Hunt:** 80–100 upvotes in hour one; 100–200 upvotes by hour two (front-page threshold); comment/upvote ratio 0.08–0.12; vote curve inflection t₀ ≈ 8–10am PT; finishing outside the featured ~19 is near-invisible regardless of absolute vote count.
- **App Store:** 4.8★+ with right-skewed distribution at low review counts (niche-loved) vs. 4.5★ at high counts (mass-loved); rating velocity (reviews/day accelerating post-update); editorial feature nomination ≥3 weeks out; category attention-per-competitor ratio.
- **Steam:** pre-launch wishlist velocity (wishlists/day) with festival spikes; demo→wishlist conversion; launch-week wishlist→sales conversion benchmarked against the 20% median / 36% mean; review-velocity × rating band — crossing "Overwhelmingly Positive" (≥95%, ≥500 reviews) with accelerating reviews is the breakout threshold; <5% of games recover from a weak launch, so week-1 sales × 3.05 ≈ year-1 ceiling.
- **Cross-platform:** count of distinct tastemaker endorsements (streamers, curators, hunters, editors) in the first 72 hours; ratio of depth metrics (comments, reviews, Discord actives) to breadth metrics (upvotes, wishlists, impressions).

### Famous example (named, with numbers)

**Vampire Survivors (poncle / Luca Galante):** A solo developer in London built a $3 auto-shooter in his spare time using a bought asset pack, released it on itch.io in October 2021 and shared it on the Phaser game-framework Discord — near-zero audience. Twitch streamers picked it up; the game "exploded" and sold **more than 1 million copies within 2–3 months** of its Steam early-access launch (December 2021), and has since surpassed **27 million players**. Galante himself expected nobody to play it "for more than two hours." The breakout anatomy is the textbook two-stage ignition: stored intent in a tiny, high-affinity community (framework Discord, itch.io) → tastemaker (streamer) ignition → algorithmic amplification on Steam (review velocity into "Overwhelmingly Positive"). *(Companion example: Stardew Valley — Eric Barone, solo dev, 4.5 years; 425,000 copies in its first 12 days at $14.99 in Feb–Mar 2016; 20M+ copies and $300M+ revenue lifetime. His pre-launch method: a website a year into development, Harvest Moon fan forums, Steam Greenlight votes from the community, and Chucklefish sending codes to streamers — nearly a month on Twitch's front page before launch.)*

### Sources

- Product Hunt first-hour/first-day playbook (80–100 votes hour one; hunter 2–5×; 19-product visible gate; 45 upvotes → 2 registrations): https://www.welaunch.sh/blog/the-first-24-hours-after-launch-a-minute-by-minute-playbook-for-product-hunt-red ; https://medium.com/@pavel.manovich/the-product-hunt-launch-myth-d6446b91e054 ; https://pengen.diewe.workers.dev/kanta13jp1/indie-dev-launch-strategy-getting-traction-on-producthunt-hackernews-and-reddit-18g6
- Logistic-curve launch forecasting (r ≈ 0.58, K ≈ 736, <2% error) and 0.08–0.12 comment/upvote ratio: https://medium.com/@huzaifa.shd/the-silent-math-behind-product-hunt-launches-63d18a8c1156
- Apple's App Store team on featuring (nomination ≥3 weeks out; evaluation criteria; *Pools* 70% of downloads from featuring): https://mobilegamer.biz/apples-app-store-team-reveal-their-tips-and-tricks-for-getting-featured/
- Indie-app attention-per-competitor analysis (thin categories: Food & Drink, Finance; crowded: Productivity): https://dev.to/dzuamaafk/indie-makers-build-productivity-apps-the-visits-go-to-food-drink-and-finance-3mbm
- GameDiscoverCo: wishlist→sales 36% mean / 20% median; Valve on wishlists; <5% recover post-launch; reviews-to-sales 20–60×: https://www.techspot.com/news/109938-steam-wishlists-have-little-impact-game-success-new.html ; https://www.gamesindustry.biz/gamediscoverco-founder-its-not-selling-out-to-use-metrics-in-development
- Year-1 revenue = 3.05× Week-1 revenue (median): https://www.gamesindustry.biz/what-might-your-steam-long-tail-revenue-be
- *Doomblade* case (20k wishlists, 90% positive, <5k sales): https://gameworldobserver.com/?p=20619
- *Power Of Ten* case (12k wishlists → 1.9% conversion → ~300 launch-day sales): https://gameworldobserver.com/?p=10689
- Steam Next Fest most-played demos (Oct 2025: horror + sim dominance): https://www.theflagshipeclipse.com/2025/10/18/steam-next-fests-most-played-demos-dominated-by-2-surprising-genres/
- *Vampire Survivors* breakout (itch.io Oct 2021 → 1M+ copies in 2–3 months → 27M players): https://www.thegamebusiness.com/p/the-vampire-survivors-developer-is ; https://www.gamesradar.com/games/action/vampire-survivors-kicked-off-a-game-development-gold-rush-but-has-a-legitimately-new-genre-emerged-between-the-cash-ins/
- *Stardew Valley* (425k copies in 12 days; 20M+ copies, $300M+; Greenlight + streamer strategy): https://www.gamesindustry.biz/stardew-valley-has-sold-425-000-copies ; https://yourstory.com/2023/10/eric-barone-stardew-valley-journey-success ; https://devkam321.medium.com/how-eric-barone-made-stardew-valley-go-viral-with-a-zero-marketing-budget-f501cdbbf390

### Candidate algorithmic signals (computable)

1. **Velocity gate** — upvotes/wishlists/downloads in the platform's critical window (PH: first 2 hours; Steam: launch week; App Store: featuring window) divided by the category median for that window. Values >2× median = breakout candidate; <0.5× = invisible.
2. **Depth-over-breadth ratio** — (comments + reviews + saves) / (upvotes + wishlists + impressions). High depth at modest breadth = hidden gem; high breadth with near-zero depth = vanity (the 45-upvote/2-registration pattern).
3. **Trust-threshold crossing** — rating percentile × review velocity, with a step-up when a product crosses a platform trust gate (Steam "Overwhelmingly Positive" ≥95%/≥500 reviews; App Store 4.8★ with skewed distribution). Acceleration *after* crossing predicts sustained lift.
4. **Tastemaker ignition count** — number of distinct curators/streamers/editors/hunters endorsing the product in the first 72 hours, weighted by each tastemaker's audience engagement rate. Two-stage ignition (stored community intent + tastemaker spike) is the recurring breakout signature.
5. **Conversion-mismatch detector** — observed wishlist→purchase or upvote→signup conversion versus the platform baseline (Steam: ~20% median; PH launches vary). Large *negative* mismatches flag marketing/audience mismatch; large *positive* mismatches on a small base flag an undiscovered gem about to scale.

---

## Cross-domain synthesis: the gem-detection recipe

Every case above reduces to the same four-step algorithm:

1. **Define the true outcome** (wins, runs, job performance, sustained revenue) — not the visible proxy (batting average, interview smoothness, upvotes, wishlists).
2. **Find the predictive metric** that correlates with the outcome but that the market underprices (OBP/OPS, points-per-shot, xG, surplus value, structured-interview + work-sample scores; comment depth, review velocity × rating, tastemaker pickup).
3. **Measure the mispricing gap** between the predictive metric and the market price (salary, draft slot, prestige credentials, launch-day rank).
4. **Act inside the amplification window** before the market reprices: trade down on draft day, hire the gritty non-Ivy candidate, sign the high-xG striker from Ligue 2, ship the demo before Next Fest, warm the list before the PH launch. Edges decay — Moreyball went from revolution to orthodoxy to "abolish the corner 3" in a decade — so the detector must continuously re-estimate which metrics are *currently* underpriced, not hard-code yesterday's inefficiency.
