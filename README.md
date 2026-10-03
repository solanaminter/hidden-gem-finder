# Hidden-Gem Finder

**How does a crowd find the great thing nobody's noticed yet — and can a swarm of agents do the same?**

A hidden gem = **high true quality Q** + **low current attention A** + **early weak signals from independent sources**. This repo turns a century of crowd-wisdom research (restaurant lore, information cascades, VC scouting, science's "sleeping beauties") into quantified detection algorithms, tests them in a simulated scout swarm, and ports the winner back to multi-agent AI.

Companion to [agent-forms](../agent-forms): there, we designed the village; here, we train its scouts (the **Herald** role, specialized).

## The GemScore function (v1)

```
GemScore(v, t) = Qualitŷ(v) × Obscurity(v, t) × Independence(v) × Efficiency(v) × SP(v)
```

| Component | Formula | Provenance |
|---|---|---|
| **Qualitŷ** | Wilson 95% lower bound on P(stars ≥ 4). Zero-eval items can never qualify | SteamDB / Wilson; lore-brief A3 🟢 |
| **Obscurity** | `α / (α + attention(v,t))` — α = attention level at which an item is "known" | Steam hidden-gem hunter "Wok" (α≈2.8M); lore-brief A2 🟢 |
| **Independence** | `1 − mean pairwise cosine similarity of discoverer histories` | Lorenz et al. 2011 (influence collapses diversity, no accuracy gain) 🟢 |
| **Efficiency** | `re-uses / exposure` — gems convert at low volume; vanity metrics measure exposure | Cross-domain invariant #2 (OBP, saves-per-listener) 🟢 |
| **SP** | `mean(eval) − mean(predicted eval of others)` — second-order elicitation | Prelec, Seung & McCoy 2017, *Nature*: −21.3% errors vs majority 🟢 |

Supporting machinery: **velocity-shape classifier** (steady trickle = organic; spike → backlash = hype; Kleinberg burst detection; Byers et al. 2012 Groupon effect), **two-stage ignition** (`stored intent × trigger`; either alone is noise), **Granovetter threshold cascades** for consensus dynamics, and **adaptive weight re-estimation** (edge decay: predictive metrics rot — Moreyball → orthodoxy).

## Restaurant world → scout-swarm world

| Restaurant world | Scout-swarm world |
|---|---|
| Restaurant / venue | Candidate agent, strategy, or solution (hidden Q ~ Pareto, α≈2.05) |
| Reviewers | Scout agents sampling candidates |
| Stars | Eval scores (noisy, expertise-dependent) |
| Review count | Scouts having sampled it (attention) |
| Yelp / leaderboard | Shared memory — the cascade vector |
| "Line of locals" | Private re-use: quiet re-use without broadcasting (**revealed preference**) |
| "Don't tell anyone" | Hoarding behavior pre-consensus |
| Tastemaker trigger | High-status scout endorsement |
| Tourist influx | Herd-follower scouts arriving post-spike |

## Experiments (all simulated, seeded, no LLM calls)

| ID | Question | Headline result |
|---|---|---|
| G1 | Detector shootout: naive vs GemScore vs GemScore+SP vs UCB vs velocity | see `experiments/RESULTS.md` |
| G2 | Herd-fraction sweep 0–80% (+ Pareto α / noise sensitivity) | naive collapses (MusicLab); independence-weighted degrades gracefully |
| G3 | Round-1 independent elicitation vs always-shared leaderboard | independent-first: faster, fewer false positives (Lorenz/Becker) |
| G4 | UCB obscurity premium on/off | earlier detection at bounded dud cost |
| G5 | Two-stage ignition: stored intent × trigger | interaction predicts breakout; either alone ~ noise |
| G6 | Revealed preference (re-use) vs stated evals | re-use tracks true Q better |
| G7 | Edge decay: adaptive vs fixed weights after metric shift | adaptive holds; fixed rots |
| G8 | Granovetter seeding: cascade probability vs k early adopters | jump at critical mass |

Full quantitative write-up with evidence grades: [`experiments/RESULTS.md`](experiments/RESULTS.md).

## Run it

```bash
pip install -r requirements.txt
cd experiments
python run_experiments.py   # ~5 min; writes results/*.csv + figures/*.png
```

Load-bearing rule, enforced in code: **Q is never visible to detectors or scouts** — only noisy evals, second-order predictions, and observable behavior. Parameters from literature carry citation comments; guesses are marked `ASSUMED`. Where naive baselines win, it's reported as a finding.

## Layout

- `research/` — crowd-lore brief (Reddit/forums), crowd-theory brief (academic), cross-domain brief (VC/science/music/sports), `SYNTHESIS.md` (design doc)
- `experiments/gemsim/` — `world.py`, `scouts.py`, `detectors.py`, `metrics.py`
- `experiments/run_experiments.py`, `experiments/RESULTS.md`, `experiments/results/`, `experiments/figures/`
- `blog/` — the blog post with visualizations

## Limitations (honesty box)

Simulated parametric scouts, not LLM agents; stylized restaurant-like world; magnitudes marked `ASSUMED` are explicit guesses. This is a wind tunnel for discovery algorithms — the cheapest place to be wrong — not proof. Next: LLM-backed scout swarms, live ranking of underexplored arXiv/GitHub items, adversarial astroturfing tests.
