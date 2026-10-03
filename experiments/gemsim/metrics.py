"""Evaluation metrics. True gems / duds come from World's hidden Q;
detector scores never see Q (metrics-only access)."""
import numpy as np


def precision_at_k(scores, targets, k=10):
    order = np.argsort(scores)[::-1][:k]
    return float(np.mean(targets[order])) if k > 0 else 0.0


def recall_at_k(scores, targets, k=10):
    order = np.argsort(scores)[::-1][:k]
    denom = targets.sum()
    return float(targets[order].sum() / denom) if denom > 0 else 0.0


def false_gem_rate(scores, duds, k=10):
    """Fraction of top-k that are hyped duds (bottom-50% Q)."""
    order = np.argsort(scores)[::-1][:k]
    return float(np.mean(duds[order])) if k > 0 else 0.0


def time_to_detection(rankings, gems, k=10, max_rounds=None):
    """First snapshot round each gem enters top-k; undetected -> max_rounds+1."""
    T = len(rankings)
    cap = (max_rounds if max_rounds is not None else T) + 1
    times = []
    gem_idx = np.where(gems)[0]
    for g in gem_idx:
        t_hit = cap
        for t, scores in enumerate(rankings):
            topk = np.argsort(scores)[::-1][:k]
            if g in set(topk):
                t_hit = t + 1
                break
        times.append(t_hit)
    return float(np.mean(times)) if times else float(cap)


def cascade_size(world):
    """Max attention reached by a dud: the hype-cascade footprint."""
    duds = world.duds()
    return float(world.attention[duds].max()) if duds.any() else 0.0


def consensus_time(rankings, k=10, thresh=0.8, streak=3):
    """First round the top-k list stabilizes (Jaccard >= thresh, `streak` in a row)."""
    def topk_set(s):
        return set(np.argsort(s)[::-1][:k])
    sets = [topk_set(s) for s in rankings]
    run = 0
    for t in range(1, len(sets)):
        inter = len(sets[t] & sets[t - 1])
        union = len(sets[t] | sets[t - 1])
        j = inter / union if union else 1.0
        run = run + 1 if j >= thresh else 0
        if run >= streak:
            return t + 1
    return len(rankings)


def auc_score(y_true, y_score):
    """Rank AUC for breakout prediction (G5)."""
    y_true = np.asarray(y_true, dtype=float)
    y_score = np.asarray(y_score, dtype=float)
    order = np.argsort(y_score)
    y_true = y_true[order]
    n1 = y_true.sum()
    n0 = len(y_true) - n1
    if n1 == 0 or n0 == 0:
        return 0.5
    ranks = np.argsort(np.argsort(y_score)) + 1
    return float((ranks[y_true == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
