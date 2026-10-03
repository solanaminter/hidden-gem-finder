# The Hidden-Gem Formula: How Crowds Find the Great Thing Nobody's Noticed

*Some restaurant in a strip mall has a 40-person line at 11am on a Tuesday, no website, a hand-written menu, and regulars who beg you not to tell anyone. How did the crowd figure out it was great before anyone "official" did — and can we bottle that into an algorithm, then hand it to a swarm of AI agents?*

---

## 1. The question

A hidden gem is an **arbitrage on attention**: something with high true quality and low current visibility, carrying early weak signals from independent sources. Restaurants are the purest example — everyone has argued about one — but the shape recurs everywhere: the VC's overlooked founder, science's "sleeping beauties" (papers uncited for a decade, then explosive), the A&R scout's demo tape, Moneyball's on-base percentage.

The two questions this project answers:

1. **What are the observable mechanics** by which crowds identify hidden gems — quantified into an actual detection function?
2. **Can a swarm of agents run the same playbook** — scouts hunting undervalued candidates the way food obsessives hunt strip-mall noodles?

We researched it the same way as the agent-forms project: crowd lore (Reddit, forums, review culture), academic theory (cascades, wisdom of crowds), and cross-domain invariants (VC, science, music, sports, products) — then built a simulation wind tunnel and ran eight experiments. The results contain a genuine surprise that inverted one of our hypotheses.

## 2. What the crowd actually looks at

The lore research distilled dozens of Reddit threads and review-culture analysis into observable, quantifiable signals:

- **The rating–count gap**: high rating at low review count is the core signature. Steam's hidden-gem hunter "Wok" formalized it: `gemScore = quality × α/(α + players)` with α ≈ 2.8M — Half-Life 2 can't top the list no matter its score, because it's *known*.
- **Small-N quality via Wilson shrinkage**: SteamDB's published formula shrinks scores toward 0.5 for low-count items; the restaurant port is the Wilson 95% lower bound on P(stars ≥ 4). And Steam's hard lesson: **zero-eval items can never qualify** — word of mouth has to start somewhere.
- **Velocity shape**: gems accumulate attention at a low steady rate; a sudden spike marks virality, mainstreaming, or a bought burst. Spike-then-revert = flash hype (the Groupon effect, Byers et al. 2012); sustained post-spike elevation = mainstreaming — at which point the thing *graduates* and leaves the gem list. **Gems are a lifecycle stage, not a permanent class.**
- **Reviewer mix**: real gems are found by socially disconnected locals (independent discovery). Astroturfed gems show reviewer overlap, burst synchrony, template text. The Shed at Dulwich — a fake restaurant that became TripAdvisor's #1 in London — proves ratings alone are gameable.
- **Protective language**: "don't tell anyone," "only locals know" = Stage 1. "Used to be good," "overrated now" = Stage 5 backlash. The lexicon timestamps the lifecycle.

## 3. What the theory adds

- **Wisdom needs independence.** Condorcet's jury theorem assumes independent votes; Lorenz et al. (2011) showed social influence *collapses* judgment diversity with no accuracy gain. Surowiecki's four conditions — diversity, independence, decentralization, aggregation — are the checklist.
- **Cascades are fragile.** Granovetter (1978): with thresholds 0–99 across 100 people, you get a full 100-person riot; swap the threshold-1 person for a threshold-2 and **the riot dies at 1**. Popularity is hypersensitive to tiny early-distribution changes — don't overfit to it.
- **The informed minority knows it's a minority.** Prelec, Seung & McCoy (2017, *Nature*): ask each judge for their rating *and* their prediction of the crowd's rating; rank by actual − predicted. Errors fell **21.3% vs majority vote** (48% on hard questions). The cascade becomes the diagnostic: second-order elicitation exposes exactly the items cascades are suppressing.
- **Quality sets the floor; social dynamics pick the winner.** Salganik's MusicLab: social influence increased inequality and unpredictability — the same song could flop or top charts depending on early dynamics.

## 4. The GemScore function (v1)

```
GemScore(v, t) = Qualitŷ(v) × Obscurity(v, t) × Independence(v) × Efficiency(v) × SP(v)
```

| Component | Formula | Why |
|---|---|---|
| **Qualitŷ** | Wilson 95% lower bound on P(stars ≥ 4) | Small-N shrinkage; zero-eval items can't qualify |
| **Obscurity** | `α / (α + attention)` | The mispricing mechanism: hunt where attention is thin |
| **Independence** | `1 − mean pairwise cosine similarity of discoverer histories` | Penalize sequential, socially-exposed judgments |
| **Efficiency** | `re-uses / exposure` | Gems convert at low volume (OBP, saves-per-listener); vanity metrics measure exposure |
| **SP** | `mean(eval) − mean(predicted eval of others)` | The surprisingly-popular correction |

Multiplicative structure is load-bearing: unexpectedness without relevance actively hurts (Kotkov). Supporting machinery: a velocity-shape classifier (trickle vs spike via burst detection), two-stage ignition (`stored intent × trigger`), and adaptive weight re-estimation — because predictive metrics rot (Moreyball → orthodoxy; the size premium reversed 2004–2023).

## 5. The scout swarm

Port the restaurant world to agents:

| Restaurant world | Scout-swarm world |
|---|---|
| Restaurant | Candidate strategy/solution (hidden Q ~ Pareto α≈2.05) |
| Reviewers | Scout agents (independent, herd-follower, expert curator, contrarian) |
| Stars | Noisy evals (expertise-dependent) |
| Yelp leaderboard | Shared memory — the cascade vector |
| "Line of locals" | **Private re-use**: quiet re-use without broadcasting (revealed preference) |
| "Don't tell anyone" | Hoarding pre-consensus |
| Tastemaker trigger | High-status endorsement → visibility influx |
| Tourist influx | Herd followers arriving post-spike |

The scouts are the village's **Herald** role from the agent-forms project, specialized. The load-bearing rule, enforced in code: **Q is never visible** — only noisy evals, second-order predictions, and behavior.

## 6. What held

**Critical mass is real and sharp (G8).** Seeding k early adopters in a Granovetter threshold model: cascade probability jumps 0.27 → 0.50 → 0.87 → 1.00 as k goes 1 → 2 → 5 → 8. The difference between 3 seeds and 8 is the difference between a fizzle and a certainty. If you want a gem found, seed the threshold-1 slot.

![G8: consensus dynamics](../experiments/figures/g8_consensus.png)

**Herding doubles hype cascades without breaking ratings (G2).** As herd-follower fraction rose 0 → 80%, the max attention on duds doubled (33 → 70) — the MusicLab inequality mechanism, reproduced — while precision@10 stayed flat for *both* detectors, robustly across 9 sensitivity variants (Pareto α ∈ {1.5, 2.05, 3.0}, noise ×0.5–2). Social influence decouples *popularity* from quality without corrupting *rating aggregation* — because scouts' experiences stay honest.

![G2: herd sweep](../experiments/figures/g2_herd.png)

**GemScore's edge is speed, not accuracy (G1).** Against the naive mean-rating baseline: precision ties (0.61–0.63, all within noise), but GemScore detects gems in **3.9 rounds vs 6.4** — the obscurity term surfaces them earlier. The naive mean is a genuinely strong baseline when evals are honest; UCB exploration, meanwhile, pays a brutal tax (detection in 19 rounds) for no precision gain.

![G1: detector shootout](../experiments/figures/g1_shootout.png)

## 7. What broke (and the inversion)

**Revealed preference loses to stated evals (G6).** Private re-use — the "line of locals," invariant #4 — managed precision 0.53 and rank-correlation 0.78 with true quality, vs 0.62 / **0.98** for plain stated evals. In an honest world, stated evals are the *efficient* signal; re-use is sparse and noisy. Re-use is the *robust* signal — uncontaminated by hype — and its value should appear exactly where stated evals rot. Which brings us to…

**The metric didn't rot (G7).** After a hype shift injecting up to +4 stars proportional to attention, neither the fixed-weight detector nor the adaptive one decayed (both ~0.55–0.57 precision). Boundary condition identified: **popularity-correlated hype doesn't rot the metric when popularity correlates with quality.** Real edge decay needs *adversarial* exploitation — hype targeted at duds specifically (the Shed at Dulwich attack). That's the next experiment, not an assumption.

**The independence protocol did nothing (G3), and the UCB bonus was redundant (G4).** Ten blind rounds merely delayed the useful signal; four UCB curators added nothing atop 40% independent explorers. The lever is scout *composition*, not protocol tweaks.

**And the inversion (G5): the trigger cannibalizes discovery.** We hypothesized stored-intent × trigger predicts breakout. Instead: the trigger buys an early spike (AUC 0.58), then goes *below noise* (0.39) for sustained growth — triggered items grow **slower** late than organic ones. Mechanism: the influx spends the obscurity premium. Triggered items become high-attention, so independent scouts (who sample ∝ 1/attention) stop discovering them, while untriggered gems keep accumulating organic discovery. The interaction term never rose above noise.

![G5: two-stage ignition](../experiments/figures/g5_ignition.png)

Read that twice, because it inverts the lore: **the tastemaker doesn't ignite the breakout — it spends the obscurity that made the gem discoverable.** A trigger is a loan against future organic growth, and in this world the loan doesn't pay back. (Suggestive, not settled — AUCs are weak — but the sign flip is the most surprising result in the battery, and it matches the "don't tell anyone" protective instinct of Stage-1 gem culture better than the naive trigger story does.)

## 8. The field guide (v1, graded)

- **Hunt where attention is thin** — obscurity is the mispricing mechanism. 🟢
- **Weight independence, not just ratings** — penalize socially-exposed judgments; elicit second-order predictions (actual − predicted). 🟢 (theory) / 🟡 (sim: speed, not precision)
- **Seed the threshold-1 slot** — 5–8 independent early adopters flip cascade probability from fizzle to certainty. 🟢
- **Track velocity shape, not just velocity** — steady trickle = organic; spike-then-fade = hype. Timestamp the lifecycle; graduate mainstreamed items off the list. 🟡
- **Distrust the trigger** — endorsements buy spikes and spend obscurity; sustained growth comes from underlying quality being re-found, not from the influx. 🟡 (inversion — needs LLM-swarm validation)
- **Keep revealed preference as the reserve currency** — weaker than stated evals when honest, uncontaminated when they're not. 🟢
- **Re-estimate what "good" looks like continuously** — but know the boundary: non-adversarial hype doesn't rot metrics; adversarial exploitation does. Test with astroturfing, not assumptions. 🟡

## 9. What's next

In order: **adversarial astroturfing** (fabricated-review attacks à la Shed at Dulwich — the stress test this battery was missing); **LLM-backed scout swarms** (real evals, real herding, real second-order elicitation); **live ranking** of underexplored arXiv papers or GitHub repos with GemScore; the **prediction-market aggregator** (scouts betting on candidates instead of voting).

The deepest lesson mirrors the agent-forms one: **the crowd already ran the experiment.** The strip-mall line, the "don't tell anyone," the tastemaker spike and the backlash — that's a distributed detection algorithm with centuries of uptime. We just wrote down its source code.

---

*All experiments: `experiments/run_experiments.py` (seeded, 20 seeds/condition). Research briefs: `research/` — crowd lore, crowd theory, cross-domain invariants, and the synthesis doc. Evidence grades: 🟢 robust / 🟡 suggestive / 🔴 assumed. The sim is a wind tunnel, not proof.*

### References (selected)

- Prelec, Seung & McCoy (2017). A solution to the single-question crowd wisdom problem. *Nature.*
- Prelec (2004). A Bayesian truth serum. *Science.*
- Granovetter (1978). Threshold models of collective behavior. *AJS.*
- Salganik, Dodds & Watts (2006). Experimental study of inequality and unpredictability. *Science.*
- Lorenz et al. (2011). How social influence can undermine the wisdom of crowd effect. *PNAS.*
- Becker et al. (2017). Network dynamics of social influence in the wisdom of crowds. *PNAS.*
- Bikhchandani, Hirshleifer & Welch (1992). A theory of fads, fashion, custom, cultural change. *JPE.*
- Ke, Ferrara, Radicchi & Flammini (2015). Defining and identifying sleeping beauties. *PNAS.*
- Cheng et al. (2014). Can cascades be predicted? *WWW.*
- Byers, Mitzenmacher & Zervas (2012). The Groupon effect on Yelp ratings.
- Surowiecki (2004). *The Wisdom of Crowds.* Page (2007). *The Difference.*
