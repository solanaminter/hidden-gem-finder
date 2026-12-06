"""Run G1..G8 + G2 sensitivity. Seeded RNG, >=20 seeds/condition.
Writes tidy CSVs to experiments/results/ and PNGs to experiments/figures/.
No network/API/LLM calls. Runtime: minutes.
"""
import csv
import os
import time
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from gemsim.world import World
from gemsim.scouts import Scout, make_scout_population
from gemsim import detectors as D
from gemsim import metrics as M

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
FIG = os.path.join(HERE, "figures")
os.makedirs(RES, exist_ok=True)
os.makedirs(FIG, exist_ok=True)

DEFAULT_MIX = {"independent": 0.40, "herd": 0.25, "expert": 0.20, "contrarian": 0.15}
K = 10  # top-k for precision/recall/false-gem


# ---------------------------------------------------------------- core loop
def simulate(seed, mix=DEFAULT_MIX, n_scouts=36, n_rounds=60, pareto_alpha=2.05,
             eval_noise_scale=1.0, leaderboard_visible_fn=None, hype_shift_round=None,
             hype_strength=2.0, score_every=5, hooks=None, extra_scouts_fn=None):
    rng = np.random.default_rng(seed)
    world = World(rng, pareto_alpha=pareto_alpha, hype_shift_round=hype_shift_round,
                  hype_strength=hype_strength, eval_noise_scale=eval_noise_scale)
    scouts = make_scout_population(rng, n_scouts, world.n, mix)
    if extra_scouts_fn is not None:
        scouts += extra_scouts_fn(rng, world)
    snapshots = []  # (round, obs, histories)
    for r in range(n_rounds):
        if hooks and r in hooks:
            hooks[r](world, scouts, rng)
        lv = leaderboard_visible_fn(r) if leaderboard_visible_fn else True
        for s in scouts:
            for i in s.sample(world, rng, leaderboard_visible=lv):
                experienced, reported, pred = s.evaluate(world, i, rng)
                s.act(world, i, experienced, reported, pred, rng)
        world.end_round()
        if (r + 1) % score_every == 0:
            obs = world.observations()
            histories = {s.id: s.history for s in scouts}
            snapshots.append((world.round, obs, histories))
    return world, scouts, snapshots


def detector_scores(name, obs, histories):
    if name == "naive":
        return D.naive_mean(obs, histories)
    if name == "gem":
        return D.gem_score(obs, histories, include_sp=False)
    if name == "gem_sp":
        return D.gem_score(obs, histories, include_sp=True)
    if name == "ucb":
        return D.ucb_score(obs, histories, lam=1.5)
    if name == "velocity":
        return D.velocity_score(obs, histories)
    if name == "revealed":
        return D.revealed_pref(obs, histories)
    raise ValueError(name)


def regret_from_histories(scouts, duds):
    tot = sum(s.history.sum() for s in scouts)
    dud = sum(s.history[duds].sum() for s in scouts)
    return float(dud / tot) if tot > 0 else 0.0


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {path} ({len(rows)} rows)")


def bar_err(ax, labels, means, stds, title, ylabel, colors=None):
    x = np.arange(len(labels))
    ax.bar(x, means, yerr=stds, capsize=4, color=colors or "#4a7db5", edgecolor="black")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=15, ha="right")
    ax.set_title(title, fontsize=10)
    ax.set_ylabel(ylabel)


# ---------------------------------------------------------------- G1: detector shootout
def run_g1(seeds):
    detectors = ["naive", "gem", "gem_sp", "ucb", "velocity"]
    rows = []
    agg = {d: {"prec": [], "rec": [], "fgr": [], "ttd": []} for d in detectors}
    for seed in seeds:
        world, scouts, snaps = simulate(seed)
        gems, duds = world.true_gems(), world.duds()
        for d in detectors:
            rankings = [detector_scores(d, obs, h) for _, obs, h in snaps]
            final = rankings[-1]
            agg[d]["prec"].append(M.precision_at_k(final, gems, K))
            agg[d]["rec"].append(M.recall_at_k(final, gems, K))
            agg[d]["fgr"].append(M.false_gem_rate(final, duds, K))
            agg[d]["ttd"].append(M.time_to_detection(rankings, gems, K, max_rounds=snaps[-1][0]))
            rows.append({"experiment": "g1", "detector": d, "seed": seed,
                         "precision@10": agg[d]["prec"][-1], "recall@10": agg[d]["rec"][-1],
                         "false_gem_rate": agg[d]["fgr"][-1], "time_to_detection": agg[d]["ttd"][-1]})
    write_csv(os.path.join(RES, "g1_shootout.csv"), rows)
    labels = detectors
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    for ax, key, yl in zip(axes, ["prec", "fgr", "ttd"],
                           ["precision@10", "false-gem rate", "time-to-detection (rounds)"]):
        means = [np.mean(agg[d][key]) for d in labels]
        stds = [np.std(agg[d][key]) for d in labels]
        bar_err(ax, labels, means, stds,
                f"G1: {yl}\nH: GemScore beats naive; SP cuts false gems", yl)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g1_shootout.png"), dpi=150)
    plt.close(fig)
    return agg


# ---------------------------------------------------------------- G2: herd fraction sweep (+ sensitivity)
def run_g2(seeds, herd_fracs=(0.0, 0.2, 0.4, 0.6, 0.8), pareto_alpha=2.05,
           noise_scale=1.0, tag="main"):
    rows = []
    agg = {}  # (frac, det) -> prec list, cascade list
    for frac in herd_fracs:
        mix = {"herd": frac, "independent": 1.0 - frac}
        dets = ("naive", "gem")
        precs = {det: [] for det in dets}
        det_rows = {det: [] for det in dets}
        cascs = []
        for seed in seeds:
            world, _, snaps = simulate(seed, mix=mix, pareto_alpha=pareto_alpha,
                                       eval_noise_scale=noise_scale)
            gems = world.true_gems()
            cascs.append(M.cascade_size(world))
            for det in dets:
                final = detector_scores(det, *snaps[-1][1:])
                prec = M.precision_at_k(final, gems, K)
                precs[det].append(prec)
                det_rows[det].append({"experiment": "g2_" + tag, "herd_frac": frac, "detector": det,
                                      "seed": seed, "precision@10": prec, "cascade_size": cascs[-1],
                                      "pareto_alpha": pareto_alpha, "noise_scale": noise_scale})
        cascade_mean, cascade_std = np.mean(cascs), np.std(cascs)
        for det in dets:
            rows.extend(det_rows[det])
            agg[(frac, det)] = (np.mean(precs[det]), np.std(precs[det]), cascade_mean, cascade_std)
    write_csv(os.path.join(RES, f"g2_herd_{tag}.csv"), rows)
    if tag == "main":
        fig, axes = plt.subplots(1, 2, figsize=(11, 4))
        for det, style in (("naive", "o-"), ("gem", "s--")):
            pm = [agg[(f, det)][0] for f in herd_fracs]
            ps = [agg[(f, det)][1] for f in herd_fracs]
            axes[0].errorbar(herd_fracs, pm, yerr=ps, fmt=style, capsize=3, label=det)
            cm = [agg[(f, det)][2] for f in herd_fracs]
            cs = [agg[(f, det)][3] for f in herd_fracs]
            axes[1].errorbar(herd_fracs, cm, yerr=cs, fmt=style, capsize=3, label=det)
        axes[0].set_title("G2: precision@10 vs herd fraction\nH: naive collapses (MusicLab); GemScore degrades gracefully", fontsize=10)
        axes[0].set_xlabel("herd-follower fraction"); axes[0].set_ylabel("precision@10"); axes[0].legend()
        axes[1].set_title("G2: hype-cascade size on duds", fontsize=10)
        axes[1].set_xlabel("herd-follower fraction"); axes[1].set_ylabel("max dud attention"); axes[1].legend()
        fig.tight_layout()
        fig.savefig(os.path.join(FIG, "g2_herd.png"), dpi=150)
        plt.close(fig)
    return agg


def run_g2_sensitivity(seeds):
    # alpha in {1.5, 2.05, 3.0} x noise {0.5, 1.0, 2.0}, herd fracs {0, .4, .8}, gem detector
    alphas = (1.5, 2.05, 3.0)
    noises = (0.5, 1.0, 2.0)
    fracs = (0.0, 0.4, 0.8)
    rows = []
    curves = {}
    for a in alphas:
        for nz in noises:
            key = f"a={a},n={nz}"
            pm, ps = [], []
            for frac in fracs:
                precs = []
                mix = {"herd": frac, "independent": 1.0 - frac}
                for seed in seeds:
                    world, scouts, snaps = simulate(seed, mix=mix, pareto_alpha=a,
                                                    eval_noise_scale=nz, score_every=10)
                    final = detector_scores("gem", *snaps[-1][1:])
                    precs.append(M.precision_at_k(final, world.true_gems(), K))
                    rows.append({"experiment": "g2_sens", "herd_frac": frac, "seed": seed,
                                 "precision@10": precs[-1], "pareto_alpha": a, "noise_scale": nz})
                pm.append(np.mean(precs)); ps.append(np.std(precs))
            curves[key] = (pm, ps)
    write_csv(os.path.join(RES, "g2_sensitivity.csv"), rows)
    fig, ax = plt.subplots(figsize=(9, 5))
    for key, (pm, ps) in sorted(curves.items()):
        ax.errorbar(fracs, pm, yerr=ps, fmt="o-", capsize=3, label=key)
    ax.set_title("G2 sensitivity: GemScore precision@10 vs herd fraction\nacross tail-heaviness (Pareto alpha) and eval noise", fontsize=10)
    ax.set_xlabel("herd-follower fraction"); ax.set_ylabel("precision@10")
    ax.legend(title="alpha, noise", fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g2_sensitivity.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------- G3: independence protocol
def run_g3(seeds):
    rows = []
    out = {}
    for cond, lvfn in (("independent_first", lambda r: r >= 10), ("always_shared", lambda r: True)):
        precs, fgrs, ttds = [], [], []
        for seed in seeds:
            world, scouts, snaps = simulate(seed, mix={"herd": 0.4, "independent": 0.6},
                                            leaderboard_visible_fn=lvfn)
            gems, duds = world.true_gems(), world.duds()
            rankings = [detector_scores("gem", obs, h) for _, obs, h in snaps]
            final = rankings[-1]
            precs.append(M.precision_at_k(final, gems, K))
            fgrs.append(M.false_gem_rate(final, duds, K))
            ttds.append(M.time_to_detection(rankings, gems, K, max_rounds=snaps[-1][0]))
            rows.append({"experiment": "g3", "condition": cond, "seed": seed,
                         "precision@10": precs[-1], "false_gem_rate": fgrs[-1],
                         "time_to_detection": ttds[-1]})
        out[cond] = (precs, fgrs, ttds)
    write_csv(os.path.join(RES, "g3_protocol.csv"), rows)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    labels = ["independent_first", "always_shared"]
    for ax, idx, yl, ttl in zip(axes, [2, 1, 0],
                               ["time-to-detection (rounds)", "false-gem rate", "precision@10"],
                               ["detection speed", "false positives", "precision"]):
        means = [np.mean(out[c][idx]) for c in labels]
        stds = [np.std(out[c][idx]) for c in labels]
        bar_err(ax, labels, means, stds,
                f"G3: {ttl}\nH: independent-first wins (Lorenz/Becker)", yl)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g3_protocol.png"), dpi=150)
    plt.close(fig)
    return out


# ---------------------------------------------------------------- G4: obscurity premium (UCB lambda on/off, curator scouts)
def run_g4(seeds):
    rows = []
    out = {}
    for lam in (0.0, 1.5):
        ttds, regrets = [], []
        for seed in seeds:
            rng = np.random.default_rng(seed)
            world = World(rng)
            scouts = make_scout_population(rng, 32, world.n, DEFAULT_MIX)

            def add_curators(rng_, world_):
                cur = []
                for k in range(4):
                    s = Scout(rng_, 1000 + k, strategy="curator",
                              diligence=2, independence=0.9, expertise=0.8, sociability=0.3)
                    s.bind(world_.n)
                    s.picked = set()
                    cur.append(s)
                return cur
            curators = add_curators(rng, world)
            all_scouts = scouts + curators
            snapshots = []
            for r in range(60):
                for s in scouts:
                    for i in s.sample(world, rng, leaderboard_visible=True):
                        e, rep, pred = s.evaluate(world, i, rng)
                        s.act(world, i, e, rep, pred, rng)
                # curators: sample top-2 unexplored by UCB(lam)
                obs = world.observations()
                scores = D.ucb_score(obs, None, lam=lam)  # histories=None: skip independence cost
                for c in curators:
                    order = np.argsort(scores)[::-1]
                    picks = [i for i in order if i not in c.picked][:2]
                    for i in picks:
                        c.picked.add(i)
                        e, rep, pred = c.evaluate(world, i, rng)
                        c.act(world, i, e, rep, pred, rng)
                world.end_round()
                if (r + 1) % 5 == 0:
                    snapshots.append((world.round, world.observations(),
                                      {s.id: s.history for s in all_scouts}))
            gems = world.true_gems()
            # Judge with a FIXED detector (gem_score): does UCB-guided sampling
            # surface true gems earlier than pure-exploitation sampling?
            rankings = [detector_scores("gem", obs, h) for _, obs, h in snapshots]
            ttds.append(M.time_to_detection(rankings, gems, K, max_rounds=snapshots[-1][0]))
            regrets.append(regret_from_histories(all_scouts, world.duds()))
            rows.append({"experiment": "g4", "lambda": lam, "seed": seed,
                         "time_to_detection": ttds[-1], "regret": regrets[-1]})
        out[lam] = (ttds, regrets)
    write_csv(os.path.join(RES, "g4_ucb.csv"), rows)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    labels = ["lam=0 (exploit)", "lam=1.5 (UCB bonus)"]
    for ax, idx, yl, ttl in zip(axes, [0, 1],
                               ["time-to-detection (rounds)", "regret (dud sample frac)"],
                               ["detection speed", "dud cost"]):
        means = [np.mean(out[l][idx]) for l in (0.0, 1.5)]
        stds = [np.std(out[l][idx]) for l in (0.0, 1.5)]
        bar_err(ax, labels, means, stds,
                f"G4: {ttl}\nH: UCB bonus -> earlier detection at bounded cost", yl)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g4_ucb.png"), dpi=150)
    plt.close(fig)
    return out


# ---------------------------------------------------------------- G5: two-stage ignition
def run_g5(seeds):
    rows = []
    aucs = {"stored_early": [], "trigger_early": [], "interaction_early": [],
            "stored_late": [], "trigger_late": [], "interaction_late": []}
    for seed in seeds:
        rng = np.random.default_rng(seed)
        world = World(rng)
        scouts = make_scout_population(rng, 36, world.n, DEFAULT_MIX)
        # Phase 1: 40 rounds of organic discovery (stored intent accumulates)
        for r in range(40):
            for s in scouts:
                for i in s.sample(world, rng, leaderboard_visible=True):
                    e, rep, pred = s.evaluate(world, i, rng)
                    s.act(world, i, e, rep, pred, rng)
            world.end_round()
        attn40 = world.attention.copy()
        reuse40 = world.reuse.copy()
        # Candidates: low attention, top-20 by stored intent (reuse).
        med = np.median(world.attention)
        cands = [i for i in range(world.n) if world.attention[i] < med]
        cands = sorted(cands, key=lambda i: -reuse40[i])[:20]
        trig_idx = set(int(i) for i in rng.choice(cands, size=10, replace=False))
        # Strong tastemaker influx (ASSUMED magnitude).
        for i in trig_idx:
            world.broadcasts[i] += 40.0
            world.trigger_exposed[i] = True
        world.trigger_round = world.round
        # Phase 2: 40 more rounds
        for r in range(40):
            for s in scouts:
                for i in s.sample(world, rng, leaderboard_visible=True):
                    e, rep, pred = s.evaluate(world, i, rng)
                    s.act(world, i, e, rep, pred, rng)
            world.end_round()
        # Breakout, two horizons: initial spike (rounds 40-60) vs SUSTAINED
        # growth after the influx fades (rounds 60-80). Theory: the trigger
        # drives the spike; stored-intent x trigger drives the sustain.
        h = world.attn_history
        growth_early = h[60] - h[40]
        growth_late = h[80] - h[60]
        growth_early = growth_early[cands]
        growth_late = growth_late[cands]
        stored = reuse40[cands].astype(float)
        trig = np.array([1.0 if i in trig_idx else 0.0 for i in cands])
        inter = stored * trig
        res = {}
        for horizon, growth in (("early", growth_early), ("late", growth_late)):
            breakout = (growth >= np.median(growth)).astype(float)
            res[horizon] = (M.auc_score(breakout, stored),
                            M.auc_score(breakout, trig),
                            M.auc_score(breakout, inter))
        a_s_e, a_t_e, a_i_e = res["early"]
        a_s_l, a_t_l, a_i_l = res["late"]
        aucs["stored_early"].append(a_s_e); aucs["trigger_early"].append(a_t_e); aucs["interaction_early"].append(a_i_e)
        aucs["stored_late"].append(a_s_l); aucs["trigger_late"].append(a_t_l); aucs["interaction_late"].append(a_i_l)
        rows.append({"experiment": "g5", "seed": seed,
                     "auc_stored_early": a_s_e, "auc_trigger_early": a_t_e, "auc_interaction_early": a_i_e,
                     "auc_stored_late": a_s_l, "auc_trigger_late": a_t_l, "auc_interaction_late": a_i_l})
    write_csv(os.path.join(RES, "g5_ignition.csv"), rows)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), sharey=True)
    labels = ["stored\n(reuse)", "trigger\n(endorsement)", "stored x trigger"]
    for ax, horizon, ttl in zip(axes, ["early", "late"],
                               ["initial spike (rounds 40-60)", "sustained growth (rounds 60-80)"]):
        means = [np.mean(aucs[f"{k}_{horizon}"]) for k in ("stored", "trigger", "interaction")]
        stds = [np.std(aucs[f"{k}_{horizon}"]) for k in ("stored", "trigger", "interaction")]
        bar_err(ax, labels, means, stds, ttl, "AUC (0.5 = noise)")
        ax.axhline(0.5, color="red", linestyle="--", linewidth=1)
        ax.set_ylim(0.3, 0.9)
    fig.suptitle("G5: two-stage ignition\nH: trigger drives the spike; stored-intent x trigger drives the sustain",
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g5_ignition.png"), dpi=150)
    plt.close(fig)
    return aucs


# ---------------------------------------------------------------- G6: revealed preference vs stated evals
def run_g6(seeds):
    rows = []
    prec = {"revealed": [], "naive": []}
    corr = {"revealed": [], "naive": []}
    for seed in seeds:
        world, scouts, snaps = simulate(seed)
        obs, hist = snaps[-1][1], snaps[-1][2]
        gems = world.true_gems()
        q = world._star_mean  # metrics-only access to hidden Q
        for name in ("revealed", "naive"):
            scores = detector_scores(name, obs, hist)
            prec[name].append(M.precision_at_k(scores, gems, K))
            r = np.argsort(np.argsort(scores)).astype(float)
            qq = np.argsort(np.argsort(q)).astype(float)
            corr[name].append(float(np.corrcoef(r, qq)[0, 1]))
            rows.append({"experiment": "g6", "detector": name, "seed": seed,
                         "precision@10": prec[name][-1], "rank_corr_Q": corr[name][-1]})
    write_csv(os.path.join(RES, "g6_revealed.csv"), rows)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    labels = ["revealed (re-use)", "naive (stated)"]
    for ax, key, yl, ttl in zip(axes, ["prec", "corr"],
                               ["precision@10", "rank corr. with true Q"],
                               ["detection", "quality tracking"]):
        d = {"prec": prec, "corr": corr}[key]
        means = [np.mean(d["revealed"]), np.mean(d["naive"])]
        stds = [np.std(d["revealed"]), np.std(d["naive"])]
        bar_err(ax, labels, means, stds,
                f"G6: {ttl}\nH: re-use predicts Q better (invariant #4)", yl)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g6_revealed.png"), dpi=150)
    plt.close(fig)
    return prec, corr


# ---------------------------------------------------------------- G7: edge decay (adaptive vs fixed weights)
def run_g7(seeds, n_rounds=80, shift_at=40, window=10):
    rows = []
    wins = list(range(window, n_rounds + 1, window))
    prec_ad = {w: [] for w in wins}
    prec_fx = {w: [] for w in wins}
    for seed in seeds:
        rng = np.random.default_rng(seed)
        world = World(rng, hype_shift_round=shift_at, hype_strength=4.0)
        scouts = make_scout_population(rng, 36, world.n, DEFAULT_MIX)
        adapt = D.AdaptiveDetector()
        fixed_w = None
        for r in range(n_rounds):
            for s in scouts:
                for i in s.sample(world, rng, leaderboard_visible=True):
                    e, rep, pred = s.evaluate(world, i, rng)
                    s.act(world, i, e, rep, pred, rng)
            world.end_round()
            if (r + 1) % window == 0:
                obs = world.observations()
                hist = {s.id: s.history for s in scouts}
                gems = world.true_gems()
                F = adapt._feature_matrix(obs, hist)
                adapt._fit_features(obs, F)
                if fixed_w is None:
                    fixed_w = adapt.w.copy()
                    fixed_mu, fixed_sd = adapt._mu.copy(), adapt._sd.copy()
                s_ad = adapt._predict_features(F)
                s_fx = ((F - fixed_mu) / fixed_sd) @ fixed_w
                pa = M.precision_at_k(s_ad, gems, K)
                pf = M.precision_at_k(s_fx, gems, K)
                prec_ad[r + 1].append(pa)
                prec_fx[r + 1].append(pf)
                rows.append({"experiment": "g7", "window_end": r + 1, "seed": seed,
                             "precision_adaptive": pa, "precision_fixed": pf,
                             "hype_active": world.hype_active})
    write_csv(os.path.join(RES, "g7_decay.csv"), rows)
    fig, ax = plt.subplots(figsize=(9, 5))
    for key, data, style, label in (("ad", prec_ad, "o-", "adaptive (refit)"),
                                   ("fx", prec_fx, "s--", "fixed (window-0 weights)")):
        pm = [np.mean(data[w]) for w in wins]
        ps = [np.std(data[w]) for w in wins]
        ax.errorbar(wins, pm, yerr=ps, fmt=style, capsize=3, label=label)
    ax.axvline(shift_at, color="red", linestyle=":", label="metric shift (hype)")
    ax.set_title("G7: precision@10 per window\nH: adaptive holds; fixed decays (Moreyball lesson)", fontsize=10)
    ax.set_xlabel("round"); ax.set_ylabel("precision@10"); ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g7_decay.png"), dpi=150)
    plt.close(fig)
    return prec_ad, prec_fx


# ---------------------------------------------------------------- G8: Granovetter consensus dynamics
def run_g8(seeds_per_k=30, n_agents=100):
    ks = (1, 2, 3, 5, 8, 13)
    rows = []
    out = {}
    for k in ks:
        probs, sizes, times = [], [], []
        for sj in range(seeds_per_k):
            rng = np.random.default_rng(10000 + sj * 131 + k)
            # Thresholds ~ Normal(0.25, 0.12), clipped. ASSUMED distribution
            # chosen to exhibit critical-mass behavior (Granovetter's uniform
            # 0..99 demo always cascades; normal gives the S-curve).
            thresh = np.clip(rng.normal(0.25, 0.12, size=n_agents), 0, 1)
            declared = np.zeros(n_agents, dtype=bool)
            declared[:k] = True  # seeded early adopters (the threshold-1 slot)
            t = 0
            while t < 50:
                frac = declared.mean()
                new = (~declared) & (thresh <= frac)
                if not new.any():
                    break
                declared |= new
                t += 1
            sizes.append(int(declared.sum()))
            times.append(t + 1)
            rows.append({"experiment": "g8", "seed_k": k, "seed": sj,
                         "cascade_size": sizes[-1], "rounds": times[-1],
                         "cascaded": int(declared.sum() >= 50)})
        out[k] = (np.mean([s >= 50 for s in sizes]), np.mean(sizes), np.std(sizes),
                  np.mean(times))
    write_csv(os.path.join(RES, "g8_consensus.csv"), rows)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].plot(ks, [out[k][0] for k in ks], "o-", color="#4a7db5")
    axes[0].set_title("G8: cascade probability vs seeded adopters\nH: jump at critical mass (Granovetter 1978)", fontsize=10)
    axes[0].set_xlabel("seeded early adopters k"); axes[0].set_ylabel("P(cascade >= 50%)")
    axes[0].set_ylim(-0.05, 1.05)
    axes[1].errorbar(ks, [out[k][1] for k in ks], yerr=[out[k][2] for k in ks],
                     fmt="s-", capsize=3, color="#c86a3c")
    axes[1].set_title("G8: mean cascade size vs k", fontsize=10)
    axes[1].set_xlabel("seeded early adopters k"); axes[1].set_ylabel("final declarers")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "g8_consensus.png"), dpi=150)
    plt.close(fig)
    return out


# ---------------------------------------------------------------- main
def main():
    t0 = time.time()
    seeds = list(range(20))
    print("G1..."); run_g1(seeds)
    print("G2 main..."); run_g2(seeds)
    print("G2 sensitivity..."); run_g2_sensitivity(seeds)
    print("G3..."); run_g3(seeds)
    print("G4..."); run_g4(seeds)
    print("G5..."); run_g5(seeds)
    print("G6..."); run_g6(seeds)
    print("G7..."); run_g7(seeds)
    print("G8..."); run_g8()
    print(f"TOTAL {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
