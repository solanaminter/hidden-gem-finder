# Hidden-Gem Finder — Experiment Results (v1)

**Date:** 2026-10-02/03. **Method:** `experiments/run_experiments.py`, seeded RNG,
20 seeds per condition (30/seed-k for G8), no network/API/LLM calls.
Figures in `experiments/figures/` (error bars = std across seeds); tidy CSVs in
`experiments/results/`.

**World:** N=200 candidates, true quality Q ~ Pareto(α=2.05, heavy tail per VC data),
scouts sample → evaluate (noisy, expertise-dependent) → optionally broadcast.
True gems = top-5% Q AND bottom-50% attention at t0. **Q is never visible to
detectors or scouts** — only noisy evals, second-order predictions, and behavior.

**Evidence grades:** 🟢 robust / 🟡 suggestive / 🔴 assumed. Contradictions are
reported as findings (anti-tautology rule).

**Model history (for reproducibility):** v1 world had honest evals only; v2 added
conformity (low-independence scouts pull reported evals toward the public mean —
Asch/Salganik mechanism); v3 added broadcast decay (half-life ~8 rounds). All
results below are v3.

---

## G1 — Detector shootout (precision@10 / false-gem rate / time-to-detection)

| detector | precision@10 | false-gem rate | time-to-detection (rounds) |
|---|---|---|---|
| naive mean | 0.620 ± 0.16 | 0.000 | 6.4 |
| GemScore | 0.610 ± 0.17 | 0.000 | **3.9** |
| GemScore+SP | 0.625 ± 0.17 | 0.000 | **3.9** |
| UCB (λ=1.5) | 0.505 ± 0.18 | 0.000 | 19.1 |
| velocity-shape | 0.615 ± 0.19 | 0.000 | 5.3 |

- **Hypothesis** (GemScore beats naive on precision; SP cuts false gems): **NOT
  supported on precision** — all detectors tie within noise. The naive mean is a
  genuinely strong baseline when evals are honest. 🟡
- **What GemScore does win: speed.** Time-to-detection 3.9 vs 6.4 rounds —
  the obscurity term surfaces gems earlier. SP elicitation matches that speed.
- UCB pays a heavy exploration tax (ttd 19.1) for no precision gain.
- False-gem rate is 0.000 for every detector: in this world, hyped duds never
  crack the top-10 — rating aggregation is not the thing that breaks.

## G2 — Herd-fraction sweep (0–80% herd followers)

precision@10, naive: 0.62 → 0.58 → 0.61 → 0.61 → 0.59.
precision@10, GemScore: 0.60 → 0.59 → 0.62 → 0.60 → 0.62.
Cascade size (max dud attention): **33 → 70** as herd fraction goes 0 → 0.8.

- **Hypothesis** (naive collapses à la MusicLab; GemScore degrades gracefully):
  **CONTRADICTED on the collapse** 🟢 — precision is flat for both detectors.
- **What did reproduce: the inequality.** Herding doubles the hype-cascade
  footprint on duds without breaking rating aggregation. The MusicLab mechanism
  (social influence decouples popularity from quality) shows up in *attention*,
  not in *ratings* — because scouts' experiences stay honest and conformity
  anchors to the (honest) public mean rather than inflating it.
- **Sensitivity** (Pareto α ∈ {1.5, 2.05, 3.0} × eval noise ×{0.5, 1, 2}):
  precision flat across herd fractions in all 9 variants; noise degrades
  absolute precision (2× noise → ~0.52–0.56) as expected. Conclusion robust. 🟢

## G3 — Independence protocol (10 rounds blind, then leaderboard, vs always-shared)

| condition | precision@10 | false-gem rate | time-to-detection |
|---|---|---|---|
| independent-first | 0.615 ± 0.16 | 0.000 | 4.5 |
| always-shared | 0.620 ± 0.17 | 0.000 | 4.0 |

- **Hypothesis** (independent-first: faster, fewer false positives — Lorenz/Becker):
  **not supported** 🟡 — no measurable difference. Ten blind rounds merely
  delay the useful sampling signal without buying judgment independence, because
  the corruption vector in this world is weak to begin with (see G2).

## G4 — UCB obscurity premium (λ=0 vs λ=1.5, judged by fixed GemScore)

| λ | time-to-detection | regret (dud sample frac) |
|---|---|---|
| 0.0 (exploit) | 3.2 ± 3.3 | 0.475 |
| 1.5 (UCB bonus) | 3.4 ± 3.5 | 0.470 |

- **Hypothesis** (earlier detection at bounded dud cost): **not supported** 🟡.
  With 40% independent explorers already in the population, four extra UCB
  curators add nothing. Exploration bonuses are redundant when the scout mix
  already explores — the lever is scout *composition*, not the bonus formula.

## G5 — Two-stage ignition (stored intent × trigger → breakout)

Breakout AUCs, two horizons (trigger at round 40, influx +40 broadcasts):

| predictor | early spike (r40–60) | sustained (r60–80) |
|---|---|---|
| stored intent (reuse) | 0.43 ± 0.15 | 0.45 ± 0.13 |
| trigger (endorsement) | **0.58 ± 0.14** | **0.39 ± 0.12** |
| stored × trigger | 0.52 ± 0.16 | 0.43 ± 0.11 |

- **Hypothesis** (stored × trigger predicts breakout; either alone ~ noise):
  **not supported as stated** 🟡 — but something more interesting happened.
- The trigger buys an **early spike (0.58)** and then goes **below noise (0.39)**
  for sustained growth: triggered items grow *slower* than organic ones late.
  Mechanism: the influx spends the obscurity premium — triggered items become
  high-attention, so independent scouts (w ∝ 1/attention) stop discovering them,
  while untriggered gems keep accumulating organic discovery.
- **Inversion of the lore:** the trigger doesn't ignite a breakout; it
  *cannibalizes* future organic discovery. Suggestive (AUCs weak, high variance),
  but the sign flip on trigger_late is the most surprising result in the battery.

## G6 — Revealed preference (private re-use) vs stated evals

| detector | precision@10 | rank corr. with true Q |
|---|---|---|
| revealed (re-use) | 0.530 ± 0.14 | 0.784 |
| naive (stated evals) | **0.620 ± 0.16** | **0.984** |

- **Hypothesis** (re-use predicts Q better — invariant #4): **CONTRADICTED** 🟢.
- In an honest world, stated evals are the efficient signal (rank corr 0.98);
  re-use is sparse and noisy. Revealed preference is the *robust* signal —
  uncontaminated by hype/conformity — not the *accurate* one. Its value should
  appear exactly where stated evals rot (adversarial settings; see G7 note).

## G7 — Edge decay (adaptive vs fixed weights after hype shift at round 40)

precision@10 per 10-round window, hype_strength=4.0 post-shift:

| window | adaptive | fixed |
|---|---|---|
| 10–30 (pre) | 0.465 → 0.510 | 0.465 → 0.520 |
| 40–80 (post) | 0.525 → 0.570 | 0.515 → 0.555 |

- **Hypothesis** (adaptive holds; fixed decays — Moreyball lesson): **not
  supported** 🟡 — neither decays; adaptive has no edge.
- **Boundary condition identified:** popularity-correlated hype doesn't rot the
  metric *when popularity correlates with quality*. The hype boosts already-
  popular items, which are mostly gems — it helps as much as it hurts. Real
  edge decay (Goodhart) needs *adversarial* metric exploitation: hype targeted
  at duds specifically (astroturfing — the Shed at Dulwich attack), which is
  explicitly out of scope for v1 and first on the future-work list.

## G8 — Granovetter consensus dynamics (seed k early adopters, n=100)

| k | P(cascade ≥ 50%) | mean final declarers |
|---|---|---|
| 1 | 0.27 | 30 |
| 2 | 0.50 | 53 |
| 3 | 0.47 | 50 |
| 5 | 0.87 | 88 |
| 8 | 1.00 | 100 |
| 13 | 1.00 | 100 |

- **Hypothesis** (cascade probability jumps at critical mass): **HELD** 🟢 —
  clean S-curve with the jump at k≈5–8. Seeding works, and the threshold is
  sharp: the difference between 3 and 8 seeds is the difference between a
  fizzle and a certainty. (Thresholds ~ Normal(0.25, 0.12); Granovetter's
  uniform demo always cascades, so the normal was chosen to exhibit critical
  mass — ASSUMED distribution.)

---

## Cross-cutting notes

- **What survived:** critical-mass seeding (G8), cascade inequality without
  rating collapse (G2), GemScore detection speed (G1), the trigger-spike-then-
  fade with obscurity cannibalization (G5 inversion).
- **What didn't:** GemScore precision edge over naive (G1 — tie), naive collapse
  under herding (G2), independence protocol (G3), UCB bonus (G4), stored×trigger
  interaction (G5 as hypothesized), revealed > stated (G6), adaptive edge under
  shift (G7).
- **The through-line:** this world is *honest* — experiences track quality,
  conformity anchors to honest means, popularity tracks quality. In honest
  worlds, simple aggregation is nearly optimal and fancy detectors buy speed,
  not accuracy. The corruption mechanisms that would separate them —
  expectation bias, fabricated reviews, adversarial hype — are the documented
  next experiments, not assumptions smuggled into this one.
- **Wind-tunnel caveats:** parametric scouts, not LLM agents; stylized world;
  `ASSUMED`-marked magnitudes are explicit guesses; 20 seeds/condition.
