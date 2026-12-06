"""Gem detectors. Every detector sees ONLY World.observations() (+ scout
histories for the independence term). Q is never touched -- verified by
construction since observations() excludes _star_mean.

Literature provenance is cited per component; assumed numbers marked ASSUMED.
"""
import numpy as np


def wilson_lb_vec(phat, n, z=1.96):
    """95% Wilson score lower bound on P(positive). crowd-lore-brief A3."""
    phat = np.asarray(phat, dtype=float)
    n = np.asarray(n, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        denom = 1 + z * z / n
        center = phat + z * z / (2 * n)
        margin = z * np.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n))
        lb = (center - margin) / denom
    return np.where(n > 0, lb, 0.0)


def compute_features(obs, histories=None, obscurity_alpha=25.0):
    """Shared feature block. Returns dict of N-arrays."""
    n = len(obs["stars"])
    attn = obs["attention"]
    means = np.zeros(n)
    phats = np.zeros(n)
    ns = np.zeros(n)
    sps = np.zeros(n)
    for i in range(n):
        s = obs["stars"][i]
        ns[i] = len(s)
        if len(s) > 0:
            means[i] = float(np.mean(s))
            phats[i] = float(np.mean(s >= 4.0))
            p = obs["preds"][i]
            if len(p) > 0:
                sps[i] = float(np.mean(s - p))  # SP: actual - predicted (Prelec et al. 2017)
    wilson = wilson_lb_vec(phats, ns)
    # Obscurity: alpha/(alpha+attention); Steam/Wok form, crowd-lore-brief A2.
    # ASSUMED alpha=25 for sim cohort scale (Yelp-scale: 500-2000).
    obscurity = obscurity_alpha / (obscurity_alpha + attn)
    # Independence: 1 - mean pairwise cosine similarity of evaluator histories.
    # Lorenz et al. 2011: social influence collapses diversity without accuracy
    # gain (crowd-theory-brief). <2 evaluators -> neutral 1.0 (ASSUMED).
    independence = np.ones(n)
    if histories is not None:
        for i in range(n):
            ev = [e for e in obs["evaluator_ids"][i] if e >= 0 and e in histories]
            if len(ev) >= 2:
                H = np.stack([histories[e] for e in ev])  # E x N
                norms = np.linalg.norm(H, axis=1, keepdims=True) + 1e-9
                Hn = H / norms
                G = Hn @ Hn.T
                iu = np.triu_indices(len(ev), k=1)
                independence[i] = 1.0 - float(np.mean(G[iu]))
                independence[i] = float(np.clip(independence[i], 0.0, 1.0))
    # Efficiency: outcome intensity / exposure, Laplace-smoothed (ASSUMED).
    # Cross-domain invariant #2: gems convert at low volume.
    efficiency = (1.0 + obs["reuse"]) / (1.0 + attn)
    # SP factor: bounded multiplicative bonus for surprisingly-popular items.
    # ASSUMED scaling: 1 + 0.5*tanh(SP/0.5) in [0.5, 1.5].
    sp_factor = 1.0 + 0.5 * np.tanh(sps / 0.5)
    mean_norm = (means - 1.0) / 4.0
    return {
        "mean_norm": mean_norm, "wilson": wilson, "obscurity": obscurity,
        "independence": independence, "efficiency": efficiency,
        "sp_factor": sp_factor, "sp_raw": sps, "n_evals": ns,
    }


# ---------------------------------------------------------------- detectors
def naive_mean(obs, histories=None):
    """Baseline: rank by raw mean stars. What most platforms do."""
    f = compute_features(obs)
    return f["mean_norm"]


def gem_score(obs, histories=None, include_sp=False, obscurity_alpha=25.0):
    """GemScore = wilson x obscurity x independence x efficiency [x SP].

    Multiplicative structure is load-bearing (Kotkov: unexpectedness without
    relevance hurts). Zero-eval items can never qualify (Steam's lesson).
    """
    f = compute_features(obs, histories, obscurity_alpha)
    score = f["wilson"] * f["obscurity"] * f["independence"] * f["efficiency"]
    if include_sp:
        score = score * f["sp_factor"]
    return score


def ucb_score(obs, histories=None, lam=1.5):
    """UCB scorer: quality estimate + exploration bonus (obscurity premium).
    Bandit formalism; crowd-theory-brief P-algorithm primitive."""
    f = compute_features(obs)
    total = max(1, int(obs["total_samples"]))
    bonus = lam * np.sqrt(np.log(total + 1) / (f["n_evals"] + 1.0))
    return f["mean_norm"] + bonus


def velocity_score(obs, histories=None, recent_w=5, base_w=15):
    """Penalize hype spikes, reward steady trickles (burst detection).
    lore-brief A4: spike = >5x baseline or >3sigma; Groupon effect (Byers 2012).
    ASSUMED penalty shape: min(1,(ratio-3)/5), 0.7 weight."""
    f = compute_features(obs)
    hist = obs["attn_history"]
    t = obs["round"]
    penalty = np.zeros(len(f["wilson"]))
    if t >= recent_w + base_w:
        recent = (hist[t] - hist[t - recent_w]) / recent_w
        base = (hist[t - recent_w] - hist[t - recent_w - base_w]) / base_w
        ratio = recent / (base + 1.0)
        penalty = np.clip((ratio - 3.0) / 5.0, 0.0, 1.0)
    return f["wilson"] * (1.0 - 0.7 * penalty)


def ignition_score(obs, histories=None):
    """Two-stage ignition: stored_intent x trigger (invariant #5).
    Either alone is noise; together the breakout signature."""
    reuse = obs["reuse"]
    stored = reuse / (1.0 + reuse.max() + 1e-9)
    trig = obs["trigger_exposed"].astype(float)
    return stored * (1.0 + 4.0 * trig)  # ASSUMED trigger weight


def revealed_pref(obs, histories=None):
    """Rank by private re-use counts (invariant #4: watch what agents
    spend compute on and re-use, not what they output once)."""
    return obs["reuse"].astype(float)


class AdaptiveDetector:
    """Online weight re-estimation (edge-decay defense, invariant #6).

    Fits ridge regression of observable features onto a stable behavioral
    proxy (reuse rate -- revealed preference is uncontaminated by the
    hype shift that rots stated-eval metrics). Refit every window;
    the fixed-weight variant freezes window-0 weights (yesterday's mispricing).
    """

    FEATURES = ["mean_norm", "wilson", "obscurity", "independence", "efficiency", "sp_factor"]

    def __init__(self, ridge=1.0):
        self.ridge = ridge
        self.w = None

    def _feature_matrix(self, obs, histories):
        f = compute_features(obs, histories)
        return np.stack([f[k] for k in self.FEATURES], axis=1)

    def fit(self, obs, histories):
        return self._fit_features(obs, self._feature_matrix(obs, histories))

    def _fit_features(self, obs, F):
        # Standardize columns for stable ridge (using current-window stats).
        mu = F.mean(axis=0)
        sd = F.std(axis=0) + 1e-9
        Fz = (F - mu) / sd
        y = obs["reuse"] / (1.0 + obs["attention"])  # stable proxy target
        mask = obs["attention"] >= 3  # need minimal exposure (ASSUMED)
        Fm = Fz[mask]
        ym = y[mask]
        A = Fm.T @ Fm + self.ridge * np.eye(Fm.shape[1])
        self.w = np.linalg.solve(A, Fm.T @ ym)
        self._mu, self._sd = mu, sd
        return self

    def predict(self, obs, histories):
        return self._predict_features(self._feature_matrix(obs, histories))

    def _predict_features(self, F):
        # Re-standardize with fit-time stats for comparability.
        Fz = (F - self._mu) / self._sd
        return Fz @ self.w
