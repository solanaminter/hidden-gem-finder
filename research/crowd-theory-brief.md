# Crowd Theory Brief: Wisdom of Crowds, Consensus Formation & Herding — for Hidden-Gem Detection

**Project:** hidden-gem-finder — algorithms that detect *high true quality + low current visibility* items (restaurants, businesses, anything), then ported to agent swarms.
**Date:** 2026-10-02. **Method:** three parallel literature surveys (parts in `research/parts/`), synthesized here.
**Evidence tags:** 🟢 well-evidenced / peer-reviewed · 🟡 formal model or thin empirical test · 🔴 pop-science retelling — verify before building on it.

**Operational definition of a hidden gem** (used throughout): an item with **high independent quality** (what it would score with zero social exposure — the MusicLab "independent world" rank), **low visibility** (long-tail position, low cumulative exposure), and typically **pre-consensus** (raters disagree or haven't converged yet).

---

## 1. Wisdom-of-crowds foundations

### 1.1 Condorcet's jury theorem (1785) 🟢
If a group decides a binary question with an objectively correct answer by majority vote, every voter is *independently* correct with the *same* probability p > 1/2, and voting is sincere — then the majority's probability of being correct **rises monotonically with group size and → 1 as n → ∞**. If p < 1/2 the theorem reverses: the majority → 0 correctness (with p = 0.45, a majority of 101 is right only ~16% of the time).
- **Extensions:** heterogeneous competence versions survive (Grofman, Owen & Feld 1983) 🟢; **correlated votes are the most damaging real-world failure** — Ladha (1992) shows correlation weakens but doesn't always destroy the result 🟢.
- **Gem relevance:** aggregation beats individuals only with *independent, competent* judgments. Any "agents watch other agents' scores" step needs correlation-discounting.
- Sources: Condorcet (1785) *Essai…*; jury-theorems survey https://philarchive.org/archive/DIEJT-4v1

### 1.2 Galton's ox (Vox Populi, *Nature* 1907) 🟢
787 usable entries at the 1906 Plymouth fat-stock show; **median guess 1,207 lb vs actual dressed weight 1,198 lb — 0.8% error**. Wallis's 2014 worksheet audit (*Statistical Science* 29(3):420–424) corrects to 1,208 vs 1,197 (11 lb) — the "~1% accurate" headline survives. Note: Surowiecki popularized a mean/median mixup; Galton used the median. 🔴 (for the retelling)
- Sources: Galton (1907) doi:10.1038/075414a0; Wallis (2014) summary https://hummedia.manchester.ac.uk/schools/soss/economics/conference/Ken%20Wallis.pdf

### 1.3 Surowiecki's four conditions (*The Wisdom of Crowds*, 2004) 🟡 (framework; grounded in 🟢 literatures)
Crowds are wise only with **(1) diversity of opinion** (private information, errors pointing different directions), **(2) independence**, **(3) decentralization** (local knowledge), **(4) aggregation** (a real mechanism — vote, market, average — not a loudest-voice discussion).
- Success: *Millionaire* studio audience ~91% vs phone-a-friend experts ~65% 🟢; Iowa Electronic Markets beating polls 🟢.
- Failure: stock bubbles (herding kills independence) 🟡; Columbia disaster (accurate info existed at edges, no aggregation mechanism) 🟡.
- Portable practice: **"collect first, discuss second"** — private written estimates before any discussion 🟡.

---

## 2. When crowds fail

### 2.1 Information cascades — Bikhchandani, Hirshleifer & Welch (1992, *JPE*) 🟢
Sequential decisions, each actor observes predecessors + gets a private signal. Once a few make the same choice, later actors **rationally discard their private signal** — the cascade starts. It is **fragile** (almost no private information accumulates after onset; a small public signal or visible dissent can shatter it) and **path-dependent** (direction set by early signal draws). Later unanimity *looks* like independent consensus but is **one data point copied many times**. Lab confirmation: Anderson & Holt (1997, *AER*); parallel model: Banerjee (1992, *QJE*).
- **Gem relevance:** popularity conflates quality with early-luck ordering. Model the *sequence* (who moved first, independently), not the final tally.
- Source: https://sites.uci.edu/dhirshle/abstracts/a-theory-of-fads-fashion-custom-and-cultural-change-in-informational-cascades/

### 2.2 Asch conformity (1951–56) 🟢
Naïve subject + 7 confederates, obvious line-matching task: **~32% conforming errors on critical trials**; ~75% conformed at least once. Saturation at **3 confederates** (~31.8%; more adds nothing). **The master switch is unanimity: one dissenter drops conformity from ~37% to ~5%** (correct dissenter) or ~9% (wrong dissenter). Harder tasks → more conformity; private written answers → less. Bond & Smith (1996) meta-analysis: effect declined in the US since the 1950s, higher in collectivist cultures.
- **Gem relevance:** observed choices systematically understate private quality judgments; a single visible independent dissenter unlocks honest signal. Design elicitation so independent judgment is *safe*.
- Sources: Asch (1951, 1956); Bond & Smith (1996) *Psych. Bulletin* 119(1):111–137.

### 2.3 Groupthink — Janis (1972) 🟡 (case theory; critiques documented 🟢)
Cohesive pressured groups trade realistic appraisal for unanimity. Eight symptoms: illusion of invulnerability, unquestioned morality, collective rationalization, outgroup stereotyping, self-censorship, illusion of unanimity (silence = agreement), direct pressure on dissenters, self-appointed mindguards. Cases: Bay of Pigs (1961), Challenger (1986).
- **Gem relevance (warning for the detector itself):** a tight agent swarm with status dynamics can suppress the lone-good-early-pick signal. Design explicitly against mindguards and silence-as-agreement.

### 2.4 MusicLab — Salganik, Dodds & Watts (2006, *Science*) 🟢
**14,341 participants, 48 unknown songs, 8 social-influence worlds + 1 independent world.** Social influence ↑ *both* inequality and unpredictability of success. Quality (independent-world rank) was only a partial predictor: *"the best songs rarely did poorly, and the worst rarely did well, but any other result was possible."* Canonical case: **"Lockdown" by 52metro — 26th of 48 independently, yet #1 in one social world and #40 in another.** Follow-up (Salganik & Watts 2008): manipulating initial download counts steered long-run outcomes — early luck can be manufactured.
- **This paper IS the hidden-gem hypothesis, experimentally confirmed:** high-quality items that drew unlucky worlds stayed invisible. The independent world = the operational definition of quality-without-social-contamination.
- Sources: *Science* 311(5762):854–856, doi:10.1126/science.1121066; PDF https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf

---

## 3. Threshold models of collective behavior

### 3.1 Granovetter (1978, *AJS*) 🟢
Each actor has a **threshold** — the number/proportion of others who must act first. From the threshold *distribution*, the model computes the equilibrium. **Riot demo:** 100 people, thresholds 0–99 → full 100-riot cascade. Swap the threshold-1 person for a threshold-2 → **the riot dies at 1 rioter**. Two "essentially identical" crowds, radically different equilibria — *"hazardous to infer individual dispositions from aggregate outcomes."* Popularity is fragile to tiny early-distribution changes; don't overfit to it.
- Source: *AJS* 83(6):1420–1443.

### 3.2 Rogers adopter categories (*Diffusion of Innovations*, 1962) 🟢
Innovators **2.5%** → early adopters **13.5%** → early majority 34% → late majority 34% → laggards 16%. The innovators/early adopters are the detectable agents whose picks precede cascades.

---

## 4. Separating signal from cascade

### 4.1 Lorenz et al. (2011, *PNAS*) 🟢
N=144, factual estimation, 3 social-information treatments: influence **narrowed diversity with no accuracy gain**; the **range-reduction effect** pushed truth to the periphery of a tightly-wrong consensus; the **confidence effect** raised confidence without raising accuracy. Cascades wear the *mask* of reliability. Counterpoint: Jayles et al. (2017, *PNAS*) — moderate, well-calibrated social info *can* help; structure and dosage matter.
- doi:10.1073/pnas.1008636108

### 4.2 Becker, Brackbill & Centola (2017, *PNAS*) 🟢
**Topology decides:** decentralized peer-revision networks *improved* accuracy (mean p<0.01, median p<0.001) despite 43% diversity loss; centralized networks got *worse* whenever the central node was wrong. "Where everyone is equally influential, people can help correct each other's mistakes." Related: Mason, Jones & Goldstone (2008) — sparse networks beat fully-connected on complex problems; Mason & Watts (2012, *PNAS*) — networked collectives beat independent groups on rugged-landscape search (68 vs 39 points).
- **Design variable, not fixed given:** egalitarian scout networks beat star topologies with a dominant "expert."
- doi:10.1073/pnas.1615978114

### 4.3 "Surprisingly popular" — Prelec, Seung & McCoy (2017, *Nature*) 🟢
Ask belief **and** prediction of others' beliefs; score = actual frequency − average predicted frequency; pick the argmax. The informed minority *knows* it's a minority — their predictions expose the cascade. Gains: **−21.3% errors vs majority vote, −24.2% vs confidence weighting, −48% on hard state-capital questions.** "It does not look at anyone's resume" — identifies the informed with no prior on expertise.
- doi:10.1038/nature21054

### 4.4 Bayesian Truth Serum — Prelec (2004, *Science*) 🟢
Reports (answer + predicted distribution); prediction score via proper scoring rule + information score log(actual/predicted frequency). **Truth-telling is a Bayes-Nash equilibrium with no ground truth** — pays for "surprisingly common" answers. SP is its decision-rule cousin.
- doi:10.1126/science.1102081

### 4.5 Prediction markets 🟢 (theory + track record); favorite–longshot bias 🟢
Hanson (1990/2003): staked prices converge to the best-informed consensus. Iowa Electronic Markets (1988–) beat polls; manipulation attempts reversed within ~24h (Wolfers & Zitzewitz 2004, *JEP*). **Caveat that matters for gems:** prices systematically **overestimate unlikely events** (favorite–longshot bias) — gems are low-probability events by definition, so raw market prices need an explicit longshot correction. 🟡 (the gem-specific implication is our inference)

### 4.6 Select crowds — Mannes, Soll & Larrick (2014, *JPSP*) 🟢
90 datasets: averaging the **top ~5 judges by past accuracy** beat the whole crowd (21/40 lab tasks, 34/50 economic forecasts) and beat chasing the single best. **Past accuracy is the reliable cue; self-reported confidence is weak/anti-reliable** (it tracks social convergence — Lorenz's confidence effect; SP beat confidence weighting by 24.2%).

### 4.7 Diversity Prediction Theorem — Page (2007) 🟢 (mathematical identity)
**(x̄ − θ)² = (1/n)Σ(xᵢ − θ)² − (1/n)Σ(xᵢ − x̄)²** — crowd² error = average individual² error − predictive diversity. Exact, always; scope: convex error measures. **Two levers:** lower ε (better scouts, de-biased elicitation) or raise δ (**model diversity, not noise** — pure noise raises ε by the same amount; social influence is dangerous precisely because it shrinks δ). Corollary: crowd error ≤ average individual error, but the crowd can still lose to ~85% of individuals.
- Sources: Page (2007) *The Difference*; proof restated in Navajas et al., *Psych. Science* 35(8).

---

## 5. Discovery algorithms

### 5.1 UCB1 — Auer, Cesa-Bianchi & Fischer (2002) 🟢
Play argmax **x̄ᵢ + √(2·ln t / nᵢ)**. Regret **O(log T)**, matching the Lai–Robbins lower bound up to constants. **The exploration bonus is an obscurity premium by theorem, not hand-tuning** — rarely-observed items get boosted automatically; exploration cost is logarithmically bounded.

### 5.2 Thompson sampling — Thompson (1933); Agrawal & Goyal (2012, 2017) 🟢
Posterior-sample per arm, play argmax ("probability matching"). Asymptotically optimal; **empirically often beats UCB** (Chapelle & Li 2011: rides the lower bound on ad/news data; Kaufmann et al. 2012: beats KL-UCB/Bayes-UCB, "easiest optimal policy to implement"). Wide posteriors on rarely-observed items = automatic "give new items a chance."
- **Gem mapping:** arms = venues, reward = quality signal, bonus = obscurity premium, O(log T) regret = bounded cost of sampling duds. Contextual variant: LinUCB (Li et al. 2010, *WWW*).

### 5.3 Serendipity, formally 🟢
**Serendipity = relevance + novelty + unexpectedness** (Kotkov, Wang & Veijalainen survey, *KBS* 2016). Canonical metric (Ge, Delgado-Battenfeld & Jannach, RecSys 2010): **unexpectedness vs. a popularity baseline (UNEXP = RS \ PM) × usefulness** — multiplicative, not additive. Empirical anchor: Kotkov et al. (SAC 2018), **475 users / 2,146 movies** — unexpectedness *without* relevance actively hurts satisfaction. **"Obscure but good" must be a product, never a sum.**

### 5.4 Novelty / long-tail metrics 🟢
Canonical: self-information **novelty(i) = −log₂ P(i) ≈ log₂(n/|Uᵢ|)** (Vargas & Castells 2011, RecSys); Zhou et al. (2010, *PNAS*) mean-surprisal route. Derived metrics **EPC/EIP/EFD** score only *relevant* long-tail items. Origin: Breese, Heckerman & Kadie (1998) inverse-user-frequency. Convergent pattern: **long-tail weight × quality gate**.

### 5.5 Cold start 🟢 (consensus practice)
Zero-interaction items can't be scored collaboratively. Admissible inputs: **(a)** content priors, **(b)** provenance signals (who created/promoted it), **(c)** a deliberately allocated exploration budget with uncertainty-aware scoring. A gem metric needs a **separate zero-observation mode** (content + provenance + exploration), never a zero score.

---

## 6. Consensus metrics

| Metric | Measures | Key fact |
|---|---|---|
| **r_wg** (James, Demaree & Wolf 1984) 🟢 | Within-group agreement vs null | `1 − S²x/σ²EU`; conventional cutoff **r_wg ≥ .70** = "settled" |
| **ICC** (Shrout & Fleiss 1979) 🟢 | Rater reliability (rank-order) | Fraction of variance from targets, not raters |
| **Time-to-consensus** 🟢 | Convergence rate | e.g., time for opinion spread to drop to 1/10th initial (*Sci. Reports* 2016); one stubborn agent delays it dramatically |
| **Esteban–Ray polarization** (1994, *Econometrica*) 🟢 | Identification + alienation | `P = k·ΣΣ πᵢ^{1+α}πⱼ\|yᵢ−yⱼ\|`, α∈[1,1.6]; two equal poles *raise* P while *lowering* Gini |
| **HHI** (Herfindahl 1950; Hirschman 1945) 🟢 | Attention concentration | Σsᵢ²; DOJ: >0.25 highly concentrated. A gem's *share gain while HHI is high* = strong signal |
| **Gini** (1912) 🟢 | Inequality of attention | Rising Gini = winner-take-all dynamics |
| **Kleinberg bursts** (2003) 🟢 | Rate-change onsets in streams | Infinite-state automaton; burst = transition to higher emission rate; hierarchical |
| **Beauty coefficient B** (Ke et al. 2015, *PNAS*) 🟢 | Delayed recognition | `B = Σ(lₜ − cₜ)/max(1,cₜ)` vs linear baseline; **power-law distributed** — sleeping beauties are the tail of a common mechanism, not freaks |
| **Early-adopter features** (Cheng et al. 2014, *WWW*) 🟢/🟡 | Cascade-size prediction | Diverse, deep early-diffusion trees predict virality; "good early adopters" (frequently copied) rank new items better than follower counts |

**Pre-consensus window** (synthesis 🟡): items with **high mean quality + high polarization (or r_wg < .70) + rising volume** are gems the crowd hasn't agreed on yet. HHI/Gini track the *attention* side (how visible); r_wg/ICC/polarization track the *opinion* side (how agreed).

---

## 7. Algorithmic primitives worth stealing

Eight formal mechanisms, each directly implementable as (part of) a gem-detection function, ordered by leverage:

### P1. Obscurity-premium scorer (UCB1) 🟢
`score(i) = qualitŷ(i) + λ·√(ln T / nᵢ)` — Auer, Cesa-Bianchi & Fischer (2002). The exploration bonus is an obscurity premium **with a theorem behind it**: O(log T) regret bounds the total cost of sampling duds. Every item is boosted in inverse proportion to its observation count, decaying automatically as evidence arrives. λ is the single knob.

### P2. Obscure-AND-good product (EIP/EPC-style) 🟢
`score(i) = qualitŷ(i) · log₂(U / Uᵢ)` — inverse-popularity self-information (Vargas & Castells 2011; Zhou et al. 2010, *PNAS*) multiplied by a quality gate. The multiplicative structure is load-bearing: Ge et al. (RecSys 2010) and Kotkov's 475-user study both show unexpectedness-without-relevance *hurts*. Never score pure obscurity.

### P3. Second-order elicitation (Surprisingly Popular / BTS) 🟢
Elicit from each judge **(a)** a quality judgment and **(b)** a prediction of the population's judgment. Rank by `actual − predicted` frequency (Prelec, Seung & McCoy 2017, *Nature*: −21.3% vs majority, −48% on hard questions); BTS (Prelec 2004, *Science*) makes truth-telling the equilibrium with no ground truth. **Turns the cascade into the diagnostic:** the informed minority knows it's a minority, so second-order reports expose exactly the items cascades are suppressing. Highest-leverage primitive in this brief.

### P4. Independence-first, then decentralized revision 🟢
**Round 1:** fully independent judgments, no social exposure (preserves δ and the opinion range — Lorenz et al. 2011). **Round 2:** 1–2 rounds of peer revision in an *egalitarian* network, never a star around one "expert" agent (Becker, Brackbill & Centola 2017: decentralized revision *improved* accuracy, mean p<0.01 / median p<0.001, despite 43% diversity loss; centralized amplified leader error). **A large round-1→round-2 shift on an item flags a cascade event** rather than a quality signal.

### P5. Cascade-decontaminated aggregation (correlated-vote discounting) 🟢/🟡
Model the decision *sequence*, not the tally: downweight judgments made after visible social exposure (Ladha 1992: correlation is the most damaging Condorcet failure; BHW 1992: post-onset judgments add ~zero information). Surface items maximizing **`independent-quality-score − f(observed popularity)`** — the "Lockdown detector": 26th independently, #1/#40 across social worlds (MusicLab). The 🟡 is on the exact discount function, which is our design choice.

### P6. Diversity budgeting via the Page identity 🟢
Track **ε** (avg individual² error, via gold items) and **δ** (prediction variance) separately per scout pool; crowd² error = ε − δ. Two funded interventions: **lower ε** — select scouts by past accuracy (top-k, k≈5: Mannes, Soll & Larrick 2014 beat whole-crowd on 21/40 lab + 34/50 econ tasks), de-bias with P3; **raise δ** — heterogeneous scout models (different corpora, rubrics, model families), independent first judgments (P4). **Never "raise δ" with noise** — the identity only rewards model diversity that leaves ε intact. Downweight self-reported confidence (tracks convergence, not accuracy).

### P7. Pre-consensus window detector 🟢 (components) / 🟡 (assembly)
Flag items with **high mean quality + low agreement (r_wg < .70) or high Esteban–Ray polarization + rising volume** — the window where a gem exists but the crowd hasn't agreed. Attention side: **Kleinberg (2003) burst automaton** per item over views/saves/mentions (burst onset at still-low cumulative exposure = "rising before the tip"); **Ke et al. (2015) beauty coefficient B** over long windows for delayed-recognition items bursts miss (power-law B: sleeping beauties are common). Opinion side: r_wg/ICC/polarization. Combine: `pre-consensus(i) = qualitŷ(i) · polarization(i) · burst_level(i) / visibility(i)`.

### P8. Early-adopter provenance + critical-mass seeding 🟢/🟡
**Provenance:** weight an item's early ratings by raters' historical *early-then-right* precision — "good early adopters" whose picks get copied beat follower-count baselines (Cheng et al. 2014, *WWW*; link-propagation methods). **Seeding (the Granovetter inversion):** probe candidate gems with tiny *independent* seed audiences (the threshold-1 slot); items that ignite easily behave like the uniform-threshold crowd — **high latent quality just missing its instigator**. Turns equilibrium fragility (100-riot vs 1-riot from one threshold swap) into a measurement instrument.

---

## 8. Porting to agent swarms (design notes for the build phase)

- **Scouts = agents with heterogeneous models** (P6): different retrieval corpora, rubrics, model families; independent round-1 judgments (P4). Never let scouts train on the same popularity-ranked data.
- **Second-order elicitation is native to LLM agents** (P3): ask each agent for its pick *and* its prediction of the swarm's pick. Cheap, no ground truth needed.
- **Revision topology is a hyperparameter** (P4): egalitarian peer revision; ban the single-oracle pattern.
- **Selection by past accuracy, not confidence** (P6): gold items with known quality; top-k scout pools.
- **Exploration budget as a bandit** (P1/P2): the swarm's attention allocation across candidate items *is* a bandit problem; Thompson sampling gives the Bayesian version for free.
- **Staked markets optional** (prediction-market logic): agents stake reputation on quality predictions; apply the longshot correction for low-visibility items. 🟡

---

## 9. Reference index (primary sources)

- Condorcet (1785) *Essai…* · Galton (1907) *Nature* 75:414 · Wallis (2014) *Stat. Science* 29(3) · Surowiecki (2004) *The Wisdom of Crowds*
- Bikhchandani, Hirshleifer & Welch (1992) *JPE* 100(5) · Banerjee (1992) *QJE* 107 · Anderson & Holt (1997) *AER* 87
- Asch (1951, 1956) · Bond & Smith (1996) *Psych. Bulletin* 119(1) · Janis (1972) *Victims of Groupthink*
- Salganik, Dodds & Watts (2006) *Science* 311(5762) · Salganik & Watts (2008) *Soc. Psych. Quarterly* 71
- Granovetter (1978) *AJS* 83(6) · Rogers (1962) *Diffusion of Innovations*
- Lorenz et al. (2011) *PNAS* 108(22) · Jayles et al. (2017) *PNAS* 114(47) · Becker, Brackbill & Centola (2017) *PNAS* 114 · Mason, Jones & Goldstone (2008) · Mason & Watts (2012) *PNAS*
- Prelec (2004) *Science* 306 · Prelec, Seung & McCoy (2017) *Nature* · Mannes, Soll & Larrick (2014) *JPSP* 107(2) · Page (2007) *The Difference*
- Hanson (1990, 2003) · Wolfers & Zitzewitz (2004) *JEP* 18(2) · Snowberg, Wolfers & Zitzewitz (prediction markets chapter)
- Auer, Cesa-Bianchi & Fischer (2002) *ML* 47 · Thompson (1933) *Biometrika* 25 · Agrawal & Goyal (2012/2013, 2017) · Chapelle & Li (2011) *NeurIPS* · Kaufmann, Korda & Munos (2012) *ALT* · Li et al. (2010) *WWW* (LinUCB)
- Kotkov, Wang & Veijalainen (2016) *KBS* · Ge, Delgado-Battenfeld & Jannach (2010) *RecSys* · Kotkov et al. (2018) *SAC* (475 users) · Vargas & Castells (2011) *RecSys* · Zhou et al. (2010) *PNAS* 107(10) · Breese, Heckerman & Kadie (1998) *UAI*
- James, Demaree & Wolf (1984) *J. Applied Psych.* 69(1) (r_wg) · Shrout & Fleiss (1979) *Psych. Bulletin* 86(2) (ICC) · Esteban & Ray (1994) *Econometrica* 62(4)
- Kleinberg (2003) *DMKD* 7(4) · Ke et al. (2015) *PNAS* 112(24) · Cheng et al. (2014) *WWW*
