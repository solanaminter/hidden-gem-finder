# Hidden-Gem Finder — Synthesis: From Crowd Wisdom to Detection Algorithms to Scout Swarms

**Date:** 2026-10-02
**Status:** Design doc. Implements `research/crowd-lore-brief.md`, `research/crowd-theory-brief.md`, `research/cross-domain-brief.md` (+ part files).

---

## 1. Definition

A **hidden gem** = an entity with **high true quality Q** and **low current attention A**, carrying **early weak signals from independent sources**.

Attention is the mispricing mechanism (cross-domain invariant #1): gems exist wherever too few qualified eyes are looking. The detector's first move is always to measure attention directly and hunt where it is thin.

## 2. The GemScore function (v1)

Multiplicative structure is load-bearing (Kotkov: unexpectedness without relevance actively hurts):

```
GemScore(v, t) = Qualitŷ(v) × Obscurity(v, t) × Independence(v) × Efficiency(v) × SP(v)
```

| Component | Formula | Source |
|---|---|---|
| **Qualitŷ** | Wilson score lower bound (95%) on P(positive eval). Small-N shrinkage; zero-eval items can never qualify (Steam's lesson: word-of-mouth must start somewhere) | SteamDB / Wilson; lore-brief A3 🟢 |
| **Obscurity** | `α / (α + attention_count(v, t))`, α = attention level at which the item is "known" in its cohort (tune per domain; 500–2000 for Yelp-scale) | Steam Wok formula; lore-brief A2 🟢 |
| **Independence** | `1 − mean pairwise cosine similarity of discoverer histories` for v's evaluators; penalize sequential/socially-exposed judgments | Lorenz et al. 2011 (influence collapses diversity, no accuracy gain); theory-brief 🟢 |
| **Efficiency** | `outcome intensity / exposure` — e.g. saves-per-listener, re-uses per sample, OBP-style. Gems show high conversion at low volume; vanity metrics measure exposure | Cross-domain invariant #2 🟢 |
| **SP** (Surprisingly Popular) | rank by `mean(eval) − mean(predicted eval of others)`; elicited per judge: "your rating + your prediction of the crowd's rating" | Prelec, Seung & McCoy 2017, Nature: −21.3% errors vs majority 🟢 |

**Velocity shape classifier** (lore-brief A4 🟡/🟢): `velocity = evals/week vs trailing baseline`. Steady trickle = organic gem; spike → bimodal backlash → decay = hype cycle (Groupon effect, Byers et al. 2012). Kleinberg burst detection for the spike.

**Two-stage ignition** (invariant #5): breakout predicted by `stored intent × trigger`, where stored intent = saves/wishlists/private re-use at low volume, trigger = tastemaker pickup / "prince" event. Either alone is noise; together they are the signature.

**Stage lexicon** (lore-brief): protective language ("don't tell anyone", "only locals") = Stage 1; backlash language ("used to be good", "overrated now") = Stage 5. Gems are a **lifecycle stage, not a permanent class** — the detector timestamps; graduated items leave the list (Steam250 behavior).

**Edge decay** (invariant #6): the predictive metric rots (Moreyball → orthodoxy; size premium reversed 2004–2023). Re-estimate signal weights continuously; never hard-code yesterday's mispricing.

## 3. Consensus formation model

Granovetter (1978) thresholds: each agent adopts/declares at a personal threshold of prior adopters. Cascade dynamics; critical-mass seeding probe (one threshold swap can kill a 100-person cascade — seed k early adopters, measure cascade probability). Round-1 **independent** elicitation, then decentralized peer revision (Becker et al. 2017: decentralized improved accuracy p<0.01; centralized amplified leader error). Large round-1→2 shifts flag cascade events.

## 4. Porting to agent swarms (the scout swarm)

| Restaurant world | Scout-swarm world |
|---|---|
| Restaurant / venue | Candidate agent, strategy, or solution (hidden true quality Q ~ heavy-tailed, power-law α≈2.05 per VC data) |
| Reviewers | Scout agents sampling candidates |
| Stars | Eval scores |
| Review count | Scouts having sampled it (attention) |
| Yelp / leaderboard | Shared memory — the cascade vector |
| "Line of locals" | Private re-use: agents quietly re-using a strategy without broadcasting (**revealed preference** — invariant #4: watch what agents spend compute on and re-use, not what they output once) |
| "Don't tell anyone" | Hoarding behavior pre-consensus |
| Tastemaker trigger | High-status scout endorsement |
| Tourist influx | Herd-follower scouts arriving post-spike |

**Scout traits** (initialization, cf. agent-forms E9): diligence (samples/round), independence (resistance to leaderboard), expertise (eval accuracy), sociability (broadcast propensity). The scout is the village's **Herald** role, specialized.

## 5. Experiments (v1, simulated world, seeded, no LLM calls)

World: N=200 candidates, Q ~ Pareto (heavy tail), attention dynamics with social-influence spread. Scouts in rounds sample → evaluate (noisy, expertise-dependent) → optionally broadcast.

| ID | Name | Manipulation | Hypothesis | Falsifier |
|---|---|---|---|---|
| G1 | Detector shootout | naive mean-rating vs GemScore vs GemScore+SP vs UCB-scored | GemScore beats naive on precision@k; SP cuts false-gem rate | naive wins |
| G2 | Herd fraction sweep | % herd-follower scouts 0–80% | naive collapses (MusicLab); independence-weighted GemScore degrades gracefully | no difference |
| G3 | Independence protocol | round-1 independent then share vs always-shared leaderboard | independent-first: faster detection, fewer false positives (Lorenz/Becker) | shared wins |
| G4 | Obscurity premium | UCB exploration bonus on/off | earlier time-to-detection at bounded dud cost (O(log T) regret) | bonus only adds dud cost |
| G5 | Two-stage ignition | trigger events injected or not | stored-intent × trigger predicts breakout; either alone ~noise | trigger alone suffices |
| G6 | Revealed preference | detector on private re-use vs stated evals | re-use predicts Q better (invariant #4) | stated evals win |
| G7 | Edge decay | predictive metric shifts mid-run; adaptive vs fixed weights | adaptive holds precision; fixed decays (Moreyball lesson) | fixed holds |
| G8 | Consensus dynamics | Granovetter thresholds; seed k early adopters | cascade probability jumps at critical mass; seeding works | no threshold effect |

**Metrics:** precision@k / recall@k of true gems (top-5% Q, bottom-50% attention at t0), time-to-detection (rounds until gem ranked top-k), false-gem rate (hyped duds flagged), regret (compute spent sampling duds), cascade size.

**Sensitivity (required):** G2 re-run with heavy-tail α ∈ {1.5, 2.05, 3.0} and eval noise ×0.5/×2.

## 6. Anti-tautology rules

1. Q is hidden from detectors; only noisy evals + behavior are observable.
2. Report where naive baselines win. Task-contingency is a result.
3. 20 seeds/condition, error bars, tidy CSVs.
4. Blog carries evidence grades; the sim is a wind tunnel, not proof.

## 7. Out of scope (future work)

LLM-backed scout swarms (real evals, real herding); applying GemScore to live discovery (e.g., ranking underexplored arXiv papers or GitHub repos); the "village chief" aggregator as a market (prediction-market scoring); adversarial astroturfing (Shed at Dulwich attacks).
