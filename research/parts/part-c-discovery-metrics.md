# Part C — Discovery Algorithms, Serendipity/Novelty Metrics, Consensus Formation, and Early-Signal Detection

**Purpose:** theoretical foundation for a "hidden gem finder": detecting high-quality, low-visibility items (later applied to agent swarms).
Theory only — no code. Evidence tags: 🟢 well-evidenced/peer-reviewed · 🟡 model/theory, thin empirical test · 🔴 pop-science, verify.
Research compiled 2026-10-02.

---

## 1. Multi-armed bandits as discovery algorithms

### 1.1 UCB1 — optimism in the face of uncertainty

- **Claim:** Auer, Cesa-Bianchi & Fischer (2002) introduced UCB1, which at each round *t* plays the arm maximizing
  ```
  j(t) = argmax_i [ x̄_i(t) + sqrt( 2 · ln t / n_i(t) ) ]
  ```
  where `x̄_i(t)` is arm *i*'s empirical mean reward and `n_i(t)` its pull count. The second term is the **exploration bonus**: it grows when an arm has been sampled little and shrinks as evidence accumulates (via Hoeffding's inequality, the failure probability of the confidence interval is O(t⁻²)). Each arm is played once first. 🟢
- **Numbers:** UCB1's expected cumulative regret is bounded by
  ```
  E[R_T] ≤ 8 · Σ_{i: μ_i < μ*} ( ln T / Δ_i ) + (1 + π²/3) · Σ_i Δ_i
  ```
  where Δ_i = μ* − μ_i is the suboptimality gap — i.e., **O(log T) regret**, which matches the Lai & Robbins (1985) Ω(log T) lower bound up to a constant factor: asymptotically optimal up to the constant. 🟢
- **Source:** Auer, P., Cesa-Bianchi, N. & Fischer, P. (2002). "Finite-time Analysis of the Multiarmed Bandit Problem." *Machine Learning* 47(2/3):235–256. — <https://en.wikipedia.org/wiki/Upper_Confidence_Bound> (lecture notes with the bound: <https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/15_sequential-notes.pdf>)

### 1.2 Thompson sampling — Bayesian posterior sampling

- **Claim:** Thompson sampling (W. R. Thompson, 1933) maintains a posterior distribution over each arm's mean reward, samples one value per arm per round, and plays the argmax — "probability matching": an arm is played with probability equal to the posterior probability that it is optimal. For Bernoulli rewards with Beta(1,1) priors this is a one-liner: draw `p_i ~ Beta(S_i+1, F_i+1)`, play `argmax p_i`, update. 🟢
- **Numbers:** The first finite-time analysis, Agrawal & Goyal (2012, COLT; JMLR 2013), showed regret ≤ (1+ε) Σ Δ_j ln n / d(μ_j, μ*) + C(ε) — **asymptotically optimal** (matches the Lai–Robbins lower bound). Agrawal & Goyal (2017, JACM 64(5)) extended this to a problem-independent O(√(KT log T)) bound with Beta priors and an improved O(√(KT log K)) bound with Gaussian priors — and proved a matching Ω(√(KT log K)) lower bound for Gaussian-prior TS. 🟢
- **When it beats UCB:** empirically, TS often achieves *lower* finite-horizon regret than UCB variants. Chapelle & Li (2011, NeurIPS) showed TS's regret sits essentially on the Lai–Robbins lower bound and is competitive with or better than UCB-family methods on display advertising and news recommendation; Kaufmann, Korda & Munos (2012) found TS outperforming KL-UCB and Bayes-UCB on Bernoulli benchmarks and called it the "easiest optimal policy to implement." Caveat: TS is randomized (harder to debug/explain per-pull) and theory is prior-sensitive — it "beats UCB" is an empirical regularity, not a universal theorem. 🟢
- **Sources:**
  - Thompson, W. R. (1933). "On the likelihood that one unknown probability exceeds another in view of the evidence of two samples." *Biometrika* 25(3/4):285–294.
  - Agrawal, S. & Goyal, N. (2012/2013). "Analysis of Thompson Sampling for the Multiarmed Bandit Problem." *JMLR* 23. — <https://a.ifif.workers.dev:443/http/proceedings.mlr.press/v23/agrawal12/agrawal12.pdf>
  - Agrawal, S. & Goyal, N. (2017). "Near-optimal regret bounds for Thompson sampling." *JACM* 64(5):30. (via <https://arxiv.org/pdf/2003.01803> — minimax-optimal TS survey paper citing this)
  - Chapelle, O. & Li, L. (2011). "An empirical evaluation of Thompson sampling." *NeurIPS 2011*.
  - Kaufmann, E., Korda, N. & Munos, R. (2012). "Thompson sampling: An asymptotically optimal finite time analysis." *ALT 2012*. — <https://arxiv.org/pdf/1205.4217>

### 1.3 Contextual bandits (brief)

- **Claim:** LinUCB generalizes UCB to arms carrying feature vectors: it fits a per-arm linear ridge regression of expected reward on context and plays the arm with the largest `θ̂_aᵀ x_{t,a} + α · sqrt(x_{t,a}ᵀ A_a⁻¹ x_{t,a})`. Applied at Yahoo! to personalized news recommendation. 🟢
- **Source:** Li, L., Chu, W., Langford, J. & Schapire, R. E. (2010). "A Contextual-Bandit Approach to Personalized News Article Recommendation." *WWW 2010*. — <https://arxiv.org/pdf/1003.0146.pdf> (via <https://github.com/andy-wagner/linucb>)

### 1.4 The hidden-gem mapping (applied synthesis)

| Bandit concept | Hidden-gem interpretation |
|---|---|
| Arm | Candidate item/venue |
| Reward | Quality signal (rating, dwell, expert score) |
| Empirical mean x̄_i | Current best quality estimate for the item |
| Exploration bonus sqrt(2 ln t / n_i) | **Obscurity premium**: items with few observations get boosted by construction |
| O(log T) regret | Bounded cost of exploration: total wasted exposures on duds grows only logarithmically in traffic |

- **Implication:** any UCB-style scorer has an *obscurity premium baked in by theorem*, not by hand-tuning. Thompson sampling gives the same effect in Bayesian form: the posterior for a rarely-observed item is wide, so it is sampled often until evidence concentrates — a natural "give new items a chance" prior. 🟡 (mapping is sound synthesis, not itself an empirical result)

---

## 2. Serendipity in recommender systems

### 2.1 Formal definitions

- **Claim:** The consensus decomposition in the literature (Kotkov, Wang & Veijalainen's survey, Knowledge-Based Systems 2016) is **serendipity = relevance + novelty + unexpectedness**: a serendipitous recommendation is *relevant* (beneficial to the user), *novel* (user is unfamiliar with it), and *unexpected* (dissimilar to what the user would find on their own). There is no single agreed definition — a 2024 overview distinguishes "generalized," "RecSys," and "user" serendipity — but the three-component version dominates. 🟢
- **How it is measured:** the canonical computable metric is Ge, Delgado-Battenfeld & Jannach, "Beyond accuracy: evaluating recommender systems by coverage and serendipity" (RecSys 2010): unexpectedness is defined *against a primitive baseline recommender PM* (e.g., "recommend popular items") — `UNEXP = RS \ PM` — and then **multiplied by usefulness**, so serendipity = unexpected AND useful hits. Formally they frame it as "the two essential aspects of serendipity: unexpectedness and usefulness." 🟢
- **Operational variants used as scoring functions:**
  - SOG (Kotkov, Wang & Veijalainen 2017): `S_uiB = Σ_φ α_φ · φ(uiB)`, with `Φ = {relevance, diversity, history dissimilarity, unpopularity}`. 🟡
  - SNPR: `Serendipity(i,u) = λ·R(i,u) + (1−λ)·U(i,u)` (relevance + unexpectedness via multi-level dissimilarity). 🟡
  - PURS: `Utility_u,i = r_u,i + f(unexp_u,i)·unexp_factor_u,i` (unexpectedness from embedding distance to user-interest clusters). 🟡
  - DESR: F-score-inspired `AD = acc·dif / (acc + dif)`. 🟡
- **Empirical anchor:** Kotkov, Konstan, Zhao & Veijalainen (SAC 2018) surveyed **475 MovieLens users about 2146 movies** and compared eight operational definitions of serendipity against real user feedback: most forms of serendipity broaden user preferences, but *one variation of unexpectedness hurts user satisfaction* — unexpectedness without relevance is actively harmful, validating the multiplicative (AND) structure. 🟢
- **Sources:**
  - Kotkov, D., Wang, S. & Veijalainen, J. (2016). "A Survey of Serendipity in Recommender Systems." *Knowledge-Based Systems*. — <https://www.sciencedirect.com/science/article/abs/pii/S0950705116302763>
  - Ge, M., Delgado-Battenfeld, C. & Jannach, D. (2010). "Beyond Accuracy: Evaluating Recommender Systems by Coverage and Serendipity." *RecSys 2010*. — <https://web-ainf.aau.at/pub/jannach/files/Conference_RecSys2010.pdf>
  - Kotkov, D., Konstan, J. A., Zhao, Q. & Veijalainen, J. (2018). "Investigating Serendipity in Recommender Systems Based on Real User Feedback." *SAC 2018*. — <http://denis.kotkov.me/publications/Investigating%20Serendipity%20in%20Recommender%20Systems%20Based%20on%20Real%20User%20Feedback.pdf>
  - Kotkov, D., Wang, S. & Veijalainen, J. (2017). "A Serendipity-Oriented Greedy Algorithm for Recommendations." *WEBIST 2017*. — <http://denis.kotkov.me/publications/A%20Serendipity-Oriented%20Greedy%20Algorithm%20for%20Recommendations.pdf>
  - de Gemmis, M., Lops, P., Musto, C., Narducci, F. & Semeraro, G. (2015). "An investigation on the serendipity problem in recommender systems." *Information Processing & Management* 51:695–717. — <https://sci-hub.cat/storage/zero/4296/b37153779f48c2def5e4199e6938bfd6/degemmis2015.pdf>

### 2.2 Novelty vs. serendipity vs. diversity

| Concept | Definition | Compares… | Needs relevance? |
|---|---|---|---|
| **Novelty** | Item is unfamiliar to the user / differs from past experiences; often proxied by low global popularity | Item vs. user's history | No |
| **Diversity** | Items in a list differ from each other (average pairwise dissimilarity, e.g., Ziegler et al. 2005 topic diversification / MMR) | Items vs. each other (intra-list) | No |
| **Serendipity** | Relevant + novel + unexpected: a delightful surprise | Recommendations vs. user's preferences and what they'd find alone | **Yes — required** |

- **Claim:** Two key differences: (1) diversity is a property of the *list* (item–item comparison), while serendipity is a property of the *recommendation in relation to the user* (item–user-preference comparison); (2) diversity does not require relevance, serendipity does. A just-released album by a favorite artist is novel but not serendipitous; a random item is unexpected but not serendipitous if useless. 🟢
- **Source:** definitions reviewed in <https://link.springer.com/article/10.1186/s40649-017-0045-3> (discoverability/navigability of recommenders, Comp. Social Networks) and <https://link.springer.com/article/10.1007/s41060-023-00418-4> (ontology-based serendipity/diversity paper).

---

## 3. Novelty and long-tail metrics

- **Claim (Vargas & Castells 2011):** The standard formalization of novelty is *self-information*: the novelty of an item is the log of its **inverse popularity** — `novelty(i) = −log₂ P(i observed)`, estimated from user-choice data as `log₂(n/|U_i|)` where `|U_i|` is the number of users who interacted with *i*. High novelty = long-tail items few users touched; popular head items score near zero. Taking the log "emphasizes the effect of highly novel items" (a few very novel items beat many moderately novel ones). 🟢
- **Metrics derived:** Expected Popularity Complement (EPC) — expected number of *seen relevant* recommended items not previously seen; Expected Inverse Popularity (EIP); Expected Free Discovery (EFD). All measure the system's ability to recommend *relevant* long-tail items, folding rank, relevance, and novelty into one expectation. 🟢
- **Claim (Zhou et al. 2010, PNAS):** an independent information-theoretic route — item "surprisal" `I_α = log₂(u/k_α)` (chance a random user collected item α is k_α/u), averaged over top-*L* lists as mean surprisal `I(L)`. Their hybrid algorithm resolved the apparent accuracy–diversity dilemma on real data. 🟢
- **Related origin:** Inverse User Frequency (IUF) was introduced by Breese, Heckerman & Kadie (UAI 1998) to *penalize popular items' predicted ratings* and promote unpopular ones — the same inverse-popularity idea reused two decades later. 🟢
- **"Obscure but good" scoring pattern:** the literature converges on a product/threshold structure — long-tail novelty weight × quality/relevance gate (EPC requires *relevant* long-tail items; serendipity requires relevance). Obscurity alone is never the objective; the score is always "obscure AND good." 🟢 (synthesis of the above)
- **"Unknown unknowns" framing:** in information-seeking research, discovery (vs. search) systems are explicitly framed as surfacing "unknown unknowns" — items the user could not have queried for. E.g., Co-STORM (arXiv 2408.15232) evaluated agents on serendipitous discovery of unknown unknowns (70% of users preferred it over search engines for serendipitous discovery, 20-user study); proactive-IR work (InsightToast) targets "identifying unknown unknowns and serendipitously surfacing content that would otherwise have gone amiss." The phrase is well-established in IR/HCI but has no single canonical formalization — treat it as a design framing, not a metric. 🟡
- **Sources:**
  - Vargas, P. & Castells, P. (2011). "Rank and Relevance in Novelty and Diversity Metrics for Recommender Systems." *RecSys 2011*. — <https://castells.github.io/papers/recsys2011.pdf>
  - Zhou, T., Kuscsik, Z., Liu, J.-G., Medo, M., Wakeling, J. R. & Zhang, Y.-C. (2010). "Solving the apparent diversity-accuracy dilemma of recommender systems." *PNAS* 107(10):4511–4515. — <https://www.pnas.org/doi/10.1073/pnas.1000488107>
  - Breese, J. S., Heckerman, D. & Kadie, C. (1998). "Empirical Analysis of Predictive Algorithms for Collaborative Filtering." *UAI 1998*.
  - Shao, H. et al. (2024). "Into the Unknown Unknowns: Engaged Human Learning through Participation in Language Model Agent Conversations." arXiv. — <http://arxiv.org/pdf/2408.15232v1>

---

## 4. Cold-start problem

- **Claim:** Pure collaborative filtering fails completely at the boundary — a user or item with zero interactions has no embedding and no neighbors. Standard approaches (textbook-level consensus):
  1. **New users:** onboarding quiz/interview (Rashid et al., IUI 2002 — learning new-user preferences via a structured interview), demographic/contextual priors, popularity fallback.
  2. **New items:** content-based features (description, tags, category, image embeddings) routed to matching user profiles; hybrid models blending content confidence with a placeholder collaborative signal that takes over as ratings accrue; a fixed **exploration budget** (reserve a % of impressions for new items — i.e., a bandit in production clothing).
  3. **Bandit-based onboarding:** cast cold start as a contextual bandit — Nguyen, Mary & Preux use the LinUCB machinery with past users' ratings as context, needing no side information on the new user/item, and report significant gains over random/popular baselines on MovieLens, Netflix, and Yahoo!Music. 🟡 (arXiv-stage evidence: <https://arxiv.org/pdf/1405.7544v1>)
- **Implication for evaluating a brand-new item with zero ratings:** you cannot score it from collaborative evidence at all — the only admissible inputs are (a) **content priors** (quality of the item's description, similarity to known-good items' content vectors), (b) **provenance signals** (who created/promoted it — see §6's early-adopter filter), and (c) **a deliberately allocated exploration budget** with uncertainty-aware scoring (UCB bonus / Thompson sampling) so its first ratings arrive fast. Any gem-detection metric must therefore have a separate "zero-observation mode" that falls back to content + provenance + exploration rather than returning zero. 🟢 (consensus practice)
- **Sources:**
  - Rashid, A. M. et al. (2002). "Getting to Know You: Learning New User Preferences in Recommender Systems." *IUI 2002*.
  - Nguyen, H. T., Mary, J. & Preux, P. "Cold-start Problems in Recommendation Systems via Contextual-bandit Algorithms." — <https://arxiv.org/pdf/1405.7544v1>
  - Survey treatment: <https://medium.com/@subinthapa2092/recommendation-systems-from-theory-to-production-496d015990de> (§12 cold start)

---

## 5. Consensus-formation metrics

| Metric | What it measures | Key detail / formula | Paper using it |
|---|---|---|---|
| **r_wg** (within-group agreement) | Proportional reduction in error variance vs. a null distribution — how interchangeable multiple raters' judgments of one target are | `r_wg = 1 − (S²_x / σ²_EU)`; for an *A*-point scale the uniform-null variance is `σ²_EU = (A²−1)/12`. Conventional aggregation cutoff **r_wg ≥ 0.70** (LeBreton & Senter 2008). Single-item; multi-item form r_wg(J) via Spearman–Brown. Sensitive to null-distribution choice — a misspecified null (e.g., assuming uniform when responses are skewed) yields misleading values. | James, L. R., Demaree, R. G. & Wolf, G. (1984). "Estimating within-group interrater reliability with and without response bias." *J. Applied Psychology* 69(1):85–98. 🟢 |
| **ICC** (intraclass correlation) | Fraction of total variance attributable to targets rather than raters — rater *reliability* (rank-order consistency), not absolute agreement | Shrout & Fleiss (1979): six forms; ICC(1,1) = between-target / total variance; ICC(2) adds rater effects. Reported alongside r_wg as the agreement/reliability pair (e.g., van der Haar et al. team-model studies). | Shrout, P. E. & Fleiss, J. L. (1979). "Intraclass correlations: uses in assessing rater reliability." *Psychological Bulletin* 86(2):420–428; McGraw & Wong (1996) extension. 🟢 — usage example: <https://www.researchgate.net/figure/Mean-Within-Group-Agreement-rWG-and-Intra-Class-Correlation-Coefficients-ICC_tbl1_271013961> |
| **Time-to-consensus** | How long a population of agents takes to converge — the convergence *rate* of a deliberation | In heterogeneous-opinion models (Scientific Reports 2016): "time to consensus was defined as the time it takes for the absolute differences between individual opinions to drop to a certain proportion (e.g., 1/10th) of its initial value." One stubborn agent can delay consensus dramatically. | e.g., "Convergence to consensus in heterogeneous groups and the emergence of informal leadership." *Scientific Reports* 2016. — <https://www.nature.com/articles/srep29704> 🟢 |
| **Esteban–Ray polarization index** | *Identification + alienation*: within-group clustering and between-group distance — high when mass concentrates in a few internally-homogeneous, mutually-distant poles | `P = k · Σ_i Σ_j π_i^{1+α} · π_j · |y_i − y_j|`, α ∈ [1, 1.6] ("polarization sensitivity"; α=0 collapses to Gini). Distinct from inequality: a uniform distribution collapsing into two equal poles *raises* polarization while *lowering* Gini. | Esteban, J.-M. & Ray, D. (1994). "On the measurement of polarization." *Econometrica* 62(4):819–851. — <https://hal.science/hal-00516184/document> 🟢 |
| **Herfindahl–Hirschman Index (HHI)** | Concentration: sum of squared shares `Σ s_i²` ∈ [0,1] | Applied to attention: share of ratings/views/check-ins per item — high HHI = attention concentrated on a few blockbusters; a gem's *share gain while HHI is high* is a strong obscurity-premium signal. DOJ thresholds: <0.15 unconcentrated, 0.15–0.25 moderate, >0.25 highly concentrated. | Herfindahl (1950); Hirschman (1945). Standard antitrust metric — application to attention is a straightforward transfer. 🟢 |
| **Gini of the rating distribution** | Inequality of attention/ratings across items | Gini ∈ [0,1]; rising Gini on views/ratings = winner-take-all dynamics. Unlike HHI it is rank/order-based; unlike polarization it ignores clustering. | Standard (Gini 1912). 🟢 |

- **Practical note for gem detection:** r_wg ≥ .70 across *many* raters flags "settled" items (consensus reached); items with **high mean rating + high variance / polarization + rising volume** are the interesting pre-consensus regime — a gem *before* the crowd agrees. HHI/Gini track the attention side (how visible), r_wg/ICC/polarization track the opinion side (how agreed). 🟡 (synthesis)

---

## 6. Early-signal detection: catching items before they tip

### 6.1 Burst detection (Kleinberg 2003)

- **Claim:** Kleinberg models an event stream (word occurrences, check-ins, ratings) with an **infinite-state automaton** where each state emits events at a geometrically increasing rate; a **burst is a state transition to a higher emission rate**, found by optimal state-sequence inference with transition costs that prevent overfitting to short spikes. The method detects both the onset and the *intensity level* of a burst, and nests bursts hierarchically. 🟢
- **Numbers:** Journal version: Kleinberg, J. (2003). "Bursty and hierarchical structure in streams." *Data Mining and Knowledge Discovery* 7(4):373–397 (conference version KDD 2002). Reference implementation ships in R as the `bursts` package (`kleinberg()`). — <https://rdrr.io/cran/bursts/man/kleinberg.html>, paper page <https://www.cs.cornell.edu/home/kleinber/kdd02.html>. 🟢
- **Gem implication:** run per-item burst detection on the *attention stream* (views, saves, mentions); an item in burst state with still-low cumulative exposure is a "rising before the tip" candidate. 🟡

### 6.2 Sleeping beauties (Ke et al. 2015)

- **Claim:** Some papers (and by analogy, some items) sleep for years then awaken to intense recognition — e.g., the EPR paper. Ke et al. introduced a **parameter-free "beauty coefficient"** `B` that quantifies delayed recognition from the citation curve alone: with `c_t` citations in year *t* and `t_m` the peak year, draw the reference line `l_t` from (0, c_0) to (t_m, c_{t_m}); `B = Σ_{t≤t_m} (l_t − c_t) / max(1, c_t)` — the area between the linear-growth baseline and the actual curve. Large *B* = abrupt late peak; *B*≈0 = linear growth; *B*<0 = early surge then decline. **The distribution of B across all papers follows a power law** — sleeping beauties are not freaks but the tail of a continuous, common mechanism. 🟢
- **Numbers:** PNAS 112(24):7426–7431 (2015). Practitioners classify top-0.1% *B* within a field as "abrupt awakenings" (e.g., patent studies: <https://www.mdpi.com/2076-3417/15/19/10395>). Garfield (1955) slept ~50 years; beauty coefficients in the hundreds for strong cases. 🟢
- **Gem implication:** a per-item *B*-analog over its rating/visit timeline flags "under-recognized for long, now waking" — the delayed-recognition twin of burst detection (which only sees the burst itself). 🟡

### 6.3 Early-adopter identification

- **Claim:** Early adopters' *structural* features predict cascade size. Cheng, Adamic, Dow, Kleinberg & Leskovec (WWW 2014) showed temporal + structural features of the early cascade predict whether content goes viral; diverse, deep early-diffusion trees with low edge density are more likely to go viral. Separately, link-propagation methods identify "good early adopters" — users whose follows/links are frequently copied by others — and rank brand-new accounts by who adopted them early, beating follower-count baselines on Twitter data. 🟢/🟡
- **Gem implication:** weight an item's early ratings by the *provenance* of its first raters — a handful of ratings from historically-good early adopters is worth more than many from the general population. 🟡
- **Sources:**
  - Cheng, J., Adamic, L., Dow, P. A., Kleinberg, J. & Leskovec, J. (2014). "Can cascades be predicted?" *WWW 2014*.
  - Su et al.-style link-propagation early-adopter method — <http://arxiv.org/pdf/1512.02341v1> (ranking new Twitter accounts by early-adopter quality). 🟡
  - Early-adopter predictive features survey thread: <https://www.mdpi.com/2227-7390/11/14/3059/xml>

---

## 7. Candidate mechanisms (directly implementable as gem-detection functions)

1. **Obscurity-premium UCB scorer.** `score(i) = qualitŷ(i) + λ · sqrt(ln T / n_i)` — the UCB1 bonus term repurposed: every item carries a theoretically-grounded obscurity premium that decays automatically as evidence arrives. λ is the only knob; regret analysis bounds the exploration cost at O(log T). (Grounding: §1.1)
2. **Long-tail-quality product (EPC-style).** `score(i) = qualitŷ(i) · log(U / U_i)` — inverse-popularity (self-information) multiplied by a quality gate, so the score is high only for *obscure AND good* items; never pure obscurity. Rank-aware variant: discount by position (EPC). (Grounding: §3 — Vargas & Castells 2011; Zhou et al. 2010)
3. **Burst-onset detector.** Per-item Kleinberg automaton over the attention time series; flag items whose burst level rises while cumulative exposure is still in the long tail — "rising before the tip." Cheap proxy: sustained positive second derivative of the smoothed rate. (Grounding: §6.1)
4. **Sleeping-beauty / beauty-coefficient filter.** Compute *B* (area between linear-baseline and actual cumulative-attention curve) per item over a long window; flag top-percentile *B* with a recent uptick — catches delayed-recognition gems that burst detection misses because their history is flat. (Grounding: §6.2 — Ke et al. 2015)
5. **Pre-consensus disagreement filter.** Flag items with high mean quality *and* high polarization (Esteban–Ray-style split on the rating distribution) or low r_wg (raters disagree) *and* rising volume — the window where a gem exists but the crowd hasn't agreed yet. Combine with early-adopter weighting: upweight early ratings from historically good early adopters. (Grounding: §5, §6.3)

**Deliberately omitted:** the diversity prediction identity (covered by the sibling track, per task).
