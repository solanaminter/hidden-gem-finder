"""Scout agents: traits + strategies for sampling the candidate world.

Scouts NEVER see Q. They experience noisy evals (expertise-dependent),
predict others' evals (independence-dependent, for SP elicitation),
re-use privately (revealed preference, no public trace), and optionally
broadcast (feeds herd visibility / cascades).
"""
from functools import lru_cache

import numpy as np


@lru_cache(maxsize=2048)
def _wilson_lb(stars):
    s = np.asarray(stars, dtype=float)
    nn = len(s)
    if nn == 0:
        return 0.0
    phat = float(np.mean(s >= 4.0))
    z = 1.96  # 95% Wilson lower bound; crowd-lore-brief A3
    return (phat + z * z / (2 * nn)
            - z * np.sqrt(phat * (1 - phat) / nn + z * z / (4 * nn * nn))) / (1 + z * z / nn)


@lru_cache(maxsize=2048)
def _rating_std(stars):
    return float(np.std(stars))


def _clip_scalar(value, lower, upper):
    return min(max(float(value), lower), upper)


class Scout:
    def __init__(self, rng, scout_id, strategy="independent",
                 diligence=None, independence=None, expertise=None, sociability=None):
        self.id = scout_id
        self.strategy = strategy
        # Traits (cf. agent-forms E9: mixed traits beat uniform). ASSUMED ranges.
        self.diligence = diligence if diligence is not None else int(rng.choice([1, 2, 3], p=[0.25, 0.5, 0.25]))
        self.independence = independence if independence is not None else float(rng.uniform(0, 1))
        self.expertise = expertise if expertise is not None else float(rng.beta(2, 2))
        self.sociability = sociability if sociability is not None else float(rng.uniform(0, 1))
        # Sampling history vector (for detector independence computation).
        self.history = None

    def bind(self, n_candidates):
        self.history = np.zeros(n_candidates)

    # ------------------------------------------------------------------
    def _eval_noise_sigma(self):
        # Experts evaluate accurately; novices are noisy.
        # ASSUMED: sigma in [0.15, 1.05].
        return 0.15 + 0.9 * (1.0 - self.expertise)

    def sample(self, world, rng, leaderboard_visible=True):
        """Return list of candidate indices to evaluate this round."""
        n = world.n
        k = self.diligence
        attn = world.attention
        if self.strategy == "herd" and leaderboard_visible:
            # Preferential attachment: sample proportional to visibility^gamma.
            # ASSUMED gamma=1.2 (social-influence spread dynamics).
            w = (world.visibility() + 1.0) ** 1.2
            w = w / w.sum()
            return list(rng.choice(n, size=k, replace=False, p=w))
        if self.strategy == "independent":
            # Seek obscurity: sample inversely to attention.
            # ASSUMED: independent discoverers hunt where attention is thin.
            w = 1.0 / (1.0 + attn)
            w = w / w.sum()
            return list(rng.choice(n, size=k, replace=False, p=w))
        if self.strategy == "expert":
            # Curator: best Wilson lower bound among low-attention items
            # with public evals (Cheng et al. 2014 early-adopter logic).
            obs_thresh = np.quantile(attn, 0.25)
            obscure = np.flatnonzero(attn <= obs_thresh).tolist()
            cands = [i for i in obscure if len(world.stars[i]) > 0] or obscure
            scored = sorted(((_wilson_lb(tuple(world.stars[i])), i) for i in cands), reverse=True)
            picks = [i for _, i in scored[:k]]
            while len(picks) < k:  # pad with random obscure
                j = int(rng.integers(0, n))
                if j not in picks:
                    picks.append(j)
            return picks
        if self.strategy == "contrarian":
            # Hunt disagreement: high eval variance at low attention.
            scored = []
            for i in range(n):
                stars = world.stars[i]
                if len(stars) >= 2:
                    scored.append((_rating_std(tuple(stars)) / (1.0 + attn[i]), i))
            scored.sort(reverse=True)
            picks = [i for _, i in scored[:k]]
            while len(picks) < k:
                j = int(rng.integers(0, n))
                if j not in picks:
                    picks.append(j)
            return picks
        return list(rng.choice(n, size=k, replace=False))

    def evaluate(self, world, i, rng):
        """Experience (private, uncontaminated) + report (possibly hype-shifted)
        + second-order prediction (SP elicitation, Prelec et al. 2017)."""
        sigma = self._eval_noise_sigma() * world.eval_noise_scale
        experienced = _clip_scalar(world._star_mean[i] + rng.normal(0, sigma), 1.0, 5.0)
        # Reported eval: post-shift, hype contaminates stated ratings
        # proportional to attention (social desirability). Experience is not.
        # PLUS conformity: low-independence scouts pull their reported eval
        # toward the public mean (Asch; Salganik MusicLab: social influence
        # moves perceived quality, not just sampling). crowd-theory-brief 3.
        pub = np.array(world.stars[i])
        public_mean = float(np.mean(pub)) if len(pub) > 0 else 3.0
        conform = (1.0 - self.independence) * 0.5 * (public_mean - experienced)
        reported = round(_clip_scalar(experienced + world.hype_bias(i) + conform, 1.0, 5.0), 1)
        minority_gap = max(0.0, experienced - public_mean)
        obscure = 1.0 if world.attention[i] <= np.median(world.attention) else 0.0
        pred = reported - self.independence * obscure * minority_gap * 0.6
        pred += rng.normal(0, 0.3)  # ASSUMED elicitation noise
        pred = round(_clip_scalar(pred, 1.0, 5.0), 1)
        return experienced, reported, pred

    def act(self, world, i, experienced, reported, pred, rng):
        """Record eval; maybe privately re-use; maybe broadcast."""
        world.record_eval(i, self.id, reported, pred)
        self.history[i] += 1
        # Private re-use: revealed preference. Quiet, no public trace.
        # ASSUMED: p rises with experienced quality.
        p_reuse = _clip_scalar(0.08 + 0.40 * (experienced - 3.0), 0.0, 0.75)
        if rng.random() < p_reuse:
            world.record_reuse(i)
        # Broadcast: sociability-gated endorsement -> feeds herd visibility.
        if reported >= 4.0 and rng.random() < self.sociability * 0.6:
            world.record_broadcast(i)


def make_scout_population(rng, n_scouts, n_candidates, mix):
    """mix: dict strategy -> fraction. Returns list of bound Scouts."""
    strategies = []
    for s, frac in mix.items():
        strategies += [s] * int(round(frac * n_scouts))
    while len(strategies) < n_scouts:
        strategies.append("independent")
    strategies = strategies[:n_scouts]
    rng.shuffle(strategies)
    scouts = []
    for sid, s in enumerate(strategies):
        # Herd followers are low-independence; independents high (ASSUMED).
        if s == "herd":
            ind = float(rng.uniform(0.0, 0.3))
        elif s == "independent":
            ind = float(rng.uniform(0.7, 1.0))
        else:
            ind = float(rng.uniform(0.2, 0.9))
        sc = Scout(rng, sid, strategy=s, independence=ind)
        sc.bind(n_candidates)
        scouts.append(sc)
    return scouts
