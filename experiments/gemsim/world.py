"""Simulated discovery world: candidates with HIDDEN true quality, attention dynamics.

Load-bearing rule: Q (true quality) is never exposed to detectors or scouts.
Only noisy evals, second-order predictions, and observable behavior are visible.
See World.observations().
"""
import numpy as np


class World:
    def __init__(self, rng, n_candidates=200, pareto_alpha=2.05,
                 init_attn_lambda=3.0, hype_shift_round=None, hype_strength=2.0,
                 eval_noise_scale=1.0):
        self.rng = rng
        self.n = n_candidates
        self.round = 0
        self.total_samples = 0
        # Eval-noise multiplier (G2 sensitivity: 0.5 / 1.0 / 2.0).
        self.eval_noise_scale = eval_noise_scale

        # True quality: heavy-tailed. raw ~ Pareto(xm=1); star_mean in [1,5].
        # Most candidates mediocre, a few excellent.
        # Power-law tail per VC data (alpha ~= 2.05; cross-domain-brief).
        raw = rng.pareto(pareto_alpha, size=n_candidates) + 1.0
        q01 = 1.0 - 1.0 / raw                      # in [0,1), skewed low
        self._star_mean = 1.0 + 4.0 * q01          # HIDDEN from everyone else

        # Public attention: cumulative scout samples. Seeded small.
        # ASSUMED: Poisson(3) initial attention ("t0" for gem definition).
        self.attention = rng.poisson(init_attn_lambda, size=n_candidates).astype(float)
        self.attn0 = self.attention.copy()

        # Observable eval data (public reviews)
        self.stars = [[] for _ in range(n_candidates)]      # reported stars
        self.preds = [[] for _ in range(n_candidates)]      # predicted-others stars (SP elicitation)
        self.eval_scout = [[] for _ in range(n_candidates)]  # evaluator ids
        # Seed a couple of public evals per candidate so detectors have priors.
        # ASSUMED: sigma 0.8 pseudo-reviewers.
        for i in range(n_candidates):
            for _ in range(int(rng.poisson(2))):
                s = float(np.clip(self._star_mean[i] + rng.normal(0, 0.8), 1, 5))
                self.stars[i].append(round(s, 1))
                self.preds[i].append(round(float(np.clip(s + rng.normal(0, 0.3), 1, 5)), 1))
                self.eval_scout[i].append(-1)  # -1 = pre-existing public

        # Private re-use counts: observable to detectors (revealed preference),
        # but NOT part of public attention / leaderboard (no cascade fuel).
        # Invariant #4, cross-domain-brief.
        self.reuse = np.zeros(n_candidates)

        # Broadcasts: public endorsements; feed herd visibility.
        self.broadcasts = np.zeros(n_candidates)

        # Trigger events (G5 two-stage ignition): tastemaker endorsements.
        self.trigger_exposed = np.zeros(n_candidates, dtype=bool)
        self.trigger_round = None

        # Metric-shift regime (G7 edge decay): post-shift, stated evals get a
        # hype contamination proportional to attention (Moreyball lesson).
        self.hype_shift_round = hype_shift_round
        self.hype_strength = hype_strength
        self.hype_active = False

        # Attention history for velocity-shape classification (burst detection).
        self.attn_history = [self.attention.copy()]

    # ------------------------------------------------------------------
    # Recording (called by scouts)
    # ------------------------------------------------------------------
    def record_eval(self, i, scout_id, stars_reported, pred_others):
        self.stars[i].append(stars_reported)
        self.preds[i].append(pred_others)
        self.eval_scout[i].append(scout_id)
        self.attention[i] += 1
        self.total_samples += 1

    def record_reuse(self, i):
        self.reuse[i] += 1

    def record_broadcast(self, i):
        self.broadcasts[i] += 1

    def visibility(self):
        """What herd-followers see: attention amplified by broadcasts."""
        return self.attention + 2.0 * self.broadcasts

    def hype_bias(self, i):
        if not self.hype_active or self.attention.max() <= 0:
            return 0.0
        return self.hype_strength * (self.attention[i] / self.attention.max())

    def inject_trigger(self, indices, boost_rounds=3):
        """Tastemaker endorsement: marks trigger_exposed; visibility influx."""
        self.trigger_exposed[np.array(indices, dtype=int)] = True
        self.trigger_round = self.round
        # Visibility influx: broadcasts act as the influx channel.
        for i in indices:
            self.broadcasts[i] += 6.0  # ASSUMED influx magnitude

    def end_round(self):
        self.round += 1
        if self.hype_shift_round is not None and self.round >= self.hype_shift_round:
            self.hype_active = True
        # Broadcast visibility decays (ASSUMED half-life ~8 rounds): tastemaker
        # attention fades; only items earning fresh endorsements stay visible.
        # Without decay, a trigger influx would confer permanent visibility and
        # the follow-through mechanism (re-use -> new broadcasts) is swamped.
        self.broadcasts *= 0.92
        self.attn_history.append(self.attention.copy())

    # ------------------------------------------------------------------
    # Observation interface: the ONLY thing detectors may touch.
    # Q (_star_mean) is deliberately absent. Verified by construction:
    # no key here can reconstruct it beyond noisy-eval inference.
    # ------------------------------------------------------------------
    def observations(self):
        return {
            "stars": [np.array(s, dtype=float) for s in self.stars],
            "preds": [np.array(p, dtype=float) for p in self.preds],
            "evaluator_ids": [list(e) for e in self.eval_scout],
            "attention": self.attention.copy(),
            "reuse": self.reuse.copy(),
            "broadcasts": self.broadcasts.copy(),
            "trigger_exposed": self.trigger_exposed.copy(),
            "round": self.round,
            "total_samples": self.total_samples,
            "attn_history": [a.copy() for a in self.attn_history],
        }

    def true_gems(self):
        """Top-5% Q AND bottom-50% attention at t0. Uses hidden Q: metrics only."""
        q = self._star_mean
        top_q = q >= np.quantile(q, 0.95)
        low_attn = self.attn0 <= np.median(self.attn0)
        return top_q & low_attn

    def duds(self):
        """Bottom-50% Q: hyped-dud candidates for false-gem measurement."""
        return self._star_mean <= np.median(self._star_mean)
