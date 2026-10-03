# Part B — Separating True Quality from Social-Influence Cascades

**Research brief for the hidden-gem finder** (academic theory, no code).
Question: how do you recover *true quality* when observed signals (likes, ratings,
upvotes, downloads) are contaminated by social-influence cascades? Plus the
Diversity Prediction Theorem as the design equation for gem-scout teams.

Tag key: 🟢 well-evidenced / peer-reviewed · 🟡 theory or thin empirical test ·
🔴 pop-science or unverified — treat as lead, not fact.

---

## 1. Social influence undermines crowd wisdom — Lorenz et al. (2011)

**Claim.** Even mild social influence destroys the wisdom-of-crowds effect in three
distinct ways, because it collapses opinion diversity without improving accuracy.

- N = 144 subjects in 12 groups of 12, 6 factual estimation questions, 5 estimation
  rounds, three treatments: no information, aggregated (mean) information, full
  distribution of others' estimates. 🟢
- 🟢 **Social influence effect:** seeing others' estimates narrowed diversity
  (convergence of opinions) with *no improvement* in the group's collective error.
- 🟢 **Range reduction effect:** the position of the truth moved to peripheral
  regions of the opinion range — the crowd became tightly centered on a *wrong*
  value, so the group looked reliable to outside observers while being wrong.
- 🟢 **Confidence effect:** individuals' reported confidence rose after convergence
  despite accuracy not improving — consensus masquerades as correctness.
- Qualification: the undermining is smaller for *easier* questions (treatment ×
  easiness interaction in the SI). 🟢
- Broader caution: the authors cite the 2008 financial crisis as a real-world
  instance of the same mechanism — correlated judgments of "informed elites." 🟡 (illustrative, not tested)

**Boundary of wisdom vs. madness.** Independence (or at least uncorrelated errors)
is what lets averaging cancel noise. Once influence correlates errors, the crowd
can converge confidently on error — the "madness of crowds" regime. Note the
counterpoint: Jayles et al. (2017, PNAS, 114(47):12620–12625, "How social
information can improve estimation accuracy in human groups") found that *moderate,
well-calibrated* social information can improve individual accuracy — so influence
is not monotone-bad; what matters is structure and dosage. 🟢

**Citation.** Lorenz, J., Rauhut, H., Schweitzer, F., & Helbing, D. (2011). How
social influence can undermine the wisdom of crowd effect. *PNAS*, 108(22),
9020–9025. DOI: [10.1073/pnas.1008636108](https://doi.org/10.1073/pnas.1008636108)

---

## 2. Network structure decides whether influence helps or hurts — Becker, Brackbill & Centola (2017)

**Claim.** It is not influence per se but the *topology of the influence network*
that determines whether groups get wiser. Decentralized (egalitarian) networks
improve accuracy; centralized networks amplify the central node's error.

- Experimental design: groups made numerical estimates (e.g., calories in a plate
  of food) across 3 rounds, revising after seeing neighbors' estimates; participants
  paid for accuracy. 🟢
- 🟢 **Decentralized networks:** diversity fell (SD narrowed 43% between rounds 1
  and 3, n = 13 trials, p < 0.001, Wilcoxon) — replicating Lorenz's diversity
  collapse — yet *both mean and median became significantly more accurate*
  (mean p < 0.01, median p < 0.001, n = 13). Diversity loss ≠ accuracy loss here.
- 🟢 **Centralized networks:** when the central node's initial estimate pointed
  *away* from truth, mean and median got *less* accurate (n = 13, p < 0.01 for
  both); when it pointed *toward* truth, they improved (n = 12, p < 0.01 both).
  Opinion leaders are statistically more likely to hurt than help — "where everyone
  is equally influential, people can help to correct each other's mistakes"
  (Centola, via IFLScience/Phys coverage of the paper).
- 🟢 General condition identified: influence improves accuracy when it is
  decentralized, because mutual revision pulls errors toward each other while
  (on average) canceling noise — independence is sufficient but not necessary.

**Related: Mason, Jones & Goldstone.** 🟢 Mason, W. A., Jones, A., & Goldstone,
R. L. (2008). Propagation of innovations in networked groups. *Journal of
Experimental Psychology: General*, 137, 422–433. Earlier work by the same group
(2006) found the complementary topology result: sparsely connected networks
outperform fully connected ones on *complex* problems (they don't converge
prematurely on wrong answers), while all-connect networks win on *simple*
problems where fast information flow helps. 🟡 (2006 claim via secondary chapter;
2008 paper is the primary, peer-reviewed source.) Related: Mason & Watts (2012,
PNAS, "Collaborative learning in networks"): networked collectives searching a
rugged landscape outperformed equally sized independent groups — 68 vs 39 points
when a peak was found, 40.5 vs 32 even when it wasn't. 🟢
([PNAS](https://www.pnas.org/doi/full/10.1073/pnas.1110069108))

**Citation (Becker et al.).** Becker, J., Brackbill, D., & Centola, D. (2017).
Network dynamics of social influence in the wisdom of crowds. *PNAS*, 114,
E5070–E5076. DOI: [10.1073/pnas.1615978114](https://www.pnas.org/doi/full/10.1073/pnas.1615978114)

**Gem-finder implication.** The topology of your scout network is a design
variable, not a fixed given: egalitarian peer-revision among agents beats a
star topology where one "expert" agent's verdict dominates.

---

## 3. The "surprisingly popular" algorithm — Prelec, Seung & McCoy (2017)

**Claim.** Ask people what they believe *and* what they think others will say.
Pick the answer that is more popular than people predict. This single-question
aggregation beats majority vote and beats confidence weighting.

- Algorithm (SP score for answer j): actual frequency minus average predicted
  frequency: x̄_j − (1/n)Σᵢ y_ij. Choose the argmax. The insight: people who
  *expect to be in the minority* deserve extra weight — knowledgeable respondents
  anticipate that others will get it wrong. 🟢 (the rule is stated explicitly in
  the secondary literature; the paper is the primary source)
- 🟢 **Empirical gains** (surveys on US state capitals, general knowledge, medical
  diagnoses, art auction estimates — multiple populations):
  - −21.3% errors vs. simple majority vote
  - −24.2% vs. basic confidence-weighted votes
  - −22.2% vs. answers with the highest average confidence
  - On 50 state-capital questions: **−48% incorrect decisions vs. majority vote**
- 🟢 Canonical example: "Is Philadelphia the capital of Pennsylvania?" Most answer
  yes and predict others will too. The minority who answer no *also* predict most
  will say yes — so "no" is *surprisingly* popular relative to predictions, and it
  is the correct answer.
- 🟢 Democratic-elitist property (Seung): the method can identify the informed
  without any prior about who is expert — "it does not look at anyone's resume."

**Citation.** Prelec, D., Seung, H. S., & McCoy, J. (2017). A solution to the
single-question crowd wisdom problem. *Nature* (published Jan 26, 2017). DOI:
[10.1038/nature21054](https://doi.org/10.1038/nature21054). MIT writeup:
[http://news.mit.edu/2017/algorithm-better-wisdom-crowds-0125](http://news.mit.edu/2017/algorithm-better-wisdom-crowds-0125)

---

## 4. Bayesian Truth Serum — Prelec (2004)

**Claim.** A scoring rule that makes truthful reporting a Bayes-Nash equilibrium
*without any ground truth* — the mechanism never needs to know the correct answer.

- Each respondent reports (i) their answer xᵢ and (ii) their prediction yᵢ of the
  distribution of others' answers. Two scores:
  - **Prediction score:** a strictly proper (logarithmic) scoring rule on the
    predicted distribution — truthfully reporting your beliefs maximizes it. 🟢
  - **Information score:** log(actual frequency of your answer / geometric mean
    predicted frequency of your answer) = log(x̄_j / ȳ_j). Answers that are
    **"surprisingly common"** — endorsed more than predicted — score highest. 🟢
- 🟢 **Main theorem (Prelec 2004):** under common-prior admissibility, large n,
  and risk neutrality, truthful reporting of both answer and prediction is a
  Bayes-Nash equilibrium.
- Why it works: your private signal is a sample of size one, so it shifts your
  beliefs about others' signals — informed respondents systematically
  under-predict the frequency of their own (correct) answer, which is what makes
  the truth "surprisingly common." 🟢 (intuition; full proof in the paper)
- Practical variants: robust BTS with Laplace smoothing and leave-one-out
  aggregates; incentive-compatible small-population versions (Witkowski &
  Parkes 2012); the Surprisingly Popular rule (item 3) is BTS's decision-rule
  cousin — pick argmax over "surprisingly common" scores. 🟢
- Field note: BTS has been deployed in real surveys (e.g., perceptual-deterrence
  criminology studies, Loughran et al. 2014) and, in 2026, adapted as an RL
  reward to reduce LLM sycophancy without ground-truth labels (arXiv 2608.25267). 🟢/🟡 (latter is a preprint)

**Citation.** Prelec, D. (2004). A Bayesian truth serum for subjective data.
*Science*, 306, 462–466. DOI: [10.1126/science.1102081](https://doi.org/10.1126/science.1102081)

**Gem-finder implication.** BTS/SP is the flagship mechanism for this project:
social cascades make the *popular* answer wrong, but the informed minority
*knows* it is a minority — second-order reports (predictions of others) expose
the cascade. Elicit predictions, not just ratings.

---

## 5. Prediction markets as an aggregation mechanism

**Claim.** Prices in prediction markets aggregate dispersed information into
calibrated probability estimates, typically beating polls and experts — but they
are miscalibrated at the tails (favorite–longshot bias) and this bias matters
disproportionately for *rare gems*.

- 🟢 **Theory/founder:** Robin Hanson — "Could gambling save science?" (1990);
  "Combinatorial information market design" (2003). Mechanism: traders stake
  money on outcomes; informed traders profit by moving prices toward truth,
  so prices converge to the best-informed consensus. 🟢
- 🟢 **Track record — Iowa Electronic Markets** (founded 1988, $500 position
  cap): "amassed a record of more accurate prediction than polls"
  (Snowberg, Wolfers & Zitzewitz, chapter on prediction markets;
  [PDF](https://authors.library.caltech.edu/records/449yf-vpv90/files/Snowberg_Wolfers_Zitzewitz.pdf)).
  IEM prices predicted vote shares in elections, box-office success, and the
  probability of Saddam Hussein's ouster by a given date. Wolfers & Zitzewitz
  (2004, *Journal of Economic Perspectives*): "prediction markets typically
  provide quite accurate forecasts and have typically outperformed alternative
  prediction tools"; information is incorporated rapidly (2004 Kerry example:
  early-exit-poll leak moved prices in lockstep with equity markets, then
  reversed when the polls proved wrong). 🟢
- 🟢 **Manipulation resistance:** known manipulation attempts (Buchanan 1996,
  Bush-2004 contract raids, Strumpf's randomized $500 trades) moved prices only
  transiently — impact reversed within ~24 hours (Wolfers & Zitzewitz,
  "Five Open Questions About Prediction Markets";
  [PDF](http://users.nber.org/~jwolfers/papers/FiveQuestions(book).pdf)).
  Free entry lets informed traders arbitrage manipulators away. 🟢
- 🔴→🟢 **Favorite–longshot bias (the caveat):** market prices systematically
  *overestimate the probability of unlikely events* — best documented in horse
  racing (worst below 5% prices) and in the Iowa markets (events priced
  0.2–0.3). This is behavioral (inability to distinguish small from tiny
  probabilities), not specific to markets. **For a hidden-gem finder this bias
  is load-bearing:** gems are by definition low-probability events, so raw
  market prices will overstate their chances; apply an explicit longshot
  correction before ranking. 🟢 (bias well documented; the gem-specific
  implication is our inference — tag 🟡)
- 🟡 Small-liquidity note: play-money markets and corporate markets with as
  few as ~a dozen traders still forecast well (Wolfers, interview); the right
  metric is forecast accuracy relative to alternatives, not volume.

**Citations.** Wolfers, J., & Zitzewitz, E. (2004). Prediction markets. *Journal
of Economic Perspectives*, 18(2), 107–126. DOI:
[10.1257/0895330041371321](https://doi.org/10.1257/0895330041371321) · Hanson,
R. (2003). Combinatorial information market design. *Information Systems
Frontiers*, 5(1), 107–119. · Snowberg, E., Wolfers, J., & Zitzewitz, E.,
"Information (in)efficiency in prediction markets" (chapter;
[PDF](https://authors.library.caltech.edu/records/449yf-vpv90/files/Snowberg_Wolfers_Zitzewitz.pdf)).

---

## 6. Wisdom of select crowds & confidence weighting — Mannes, Soll & Larrick (2014)

**Claim.** Don't average everyone, and don't chase the single "expert" — average
a small crowd of the top ~5 judges ranked by *past accuracy*. This is more
accurate than the whole crowd and more robust than chasing the best individual.

- 🟢 **Evidence base:** 90 archival datasets — 40 lab estimation experiments
  (15–413 participants) + 50 economic forecasts by professional economists
  (median n = 35). Compared: whole crowd vs. select crowd (top 5 by accuracy on
  previous tasks) vs. single best performer.
  - Lab data: select crowd best on **21** tasks, whole crowd on 14, best member on 5.
  - Economic forecasts: select crowd best on **34**, whole crowd on 15, best member on 1.
  - Conclusion: the select crowd is accurate *and robust* across environments;
    neither whole-crowd averaging nor expert-chasing is robust. Also
    psychologically appealing: people distrust averages and chase experts, but
    accept the "top-5" strategy (3 experiments). 🟢
- 🟡 **Confidence weighting — helps or hurts?** Two facts:
  1. From item 3: the Surprisingly Popular rule reduced errors **24.2% vs.
     basic confidence-weighted votes** — confidence weighting underperforms SP
     because confident respondents are often the confidently-wrong cascade
     majority (Lorenz's confidence effect: convergence raises confidence without
     raising accuracy).
  2. From Mannes et al.: people are drawn to confident "experts" and dislike
     averaging — a preference the authors show is misguided in most settings.
- Synthesis: **past accuracy is the reliable cue; self-reported confidence is a
  weak and sometimes anti-reliable cue** (it tracks social convergence, not
  information). Confidence weighting helps only when confidence is *calibrated*
  to actual accuracy — which in cascade-prone settings it isn't. 🟡 (the "helps
  vs hurts" condition is our synthesis; the two cited facts are 🟢)

**Citation.** Mannes, A. E., Soll, J. B., & Larrick, R. P. (2014). The wisdom of
select crowds. *Journal of Personality and Social Psychology*, 107(2), 276–299.
DOI: [10.1037/a0036677](https://doi.org/10.1037/a0036677). Earlier framing:
Larrick, Mannes, & Soll (2012), "The social psychology of the wisdom of crowds"
(chapter). Related: Soll & Larrick (2009), "Strategies for revising judgment,"
*JEP:LMC*, 35, 780–805.

---

## 7. The Diversity Prediction Theorem — Page (2007)

**Claim (stated exactly).** For individual predictions x₁…xₙ about a true value
θ, with crowd mean x̄ = (1/n)Σᵢxᵢ:

> **(x̄ − θ)² = (1/n)Σᵢ(xᵢ − θ)² − (1/n)Σᵢ(xᵢ − x̄)²**

i.e. **crowd squared-error = average individual squared-error − predictive
diversity** (the variance of the predictions around their mean).

- 🟢 It is a **mathematical identity** — exact for any finite set of predictions
  and any true value, by variance bookkeeping (the same algebra as the
  bias–variance decomposition in statistics/ML). Not an empirical finding, not
  "in expectation."
- 🟢 Scope condition: holds for convex error measures (squared error); **fails
  for concave error measures** (Lorenz SI; osf preprint "On the Quantification
  of Crowd Wisdom").
- 🟡 **The independence caveat.** δ and ε cannot be varied independently: adding
  pure noise raises diversity but raises average individual error by the same
  amount, leaving crowd error unchanged. "Diversity is good" is only true for
  diversity that comes from *different models of the problem*, not from
  randomness or error. Page's deeper argument ("many-model thinking"): what
  matters is diversity of *interpretations/models*, so that errors point in
  different directions and cancel.
- 🟢 Corollary: crowd error ≤ average individual error always (γ² = ε − δ ≤ ε)
  — but this does **not** imply the crowd beats most individuals; in one
  reported experiment the collective estimate was worse than ~85% of the
  individuals ("Wisdom of crowds: much ado about nothing," arXiv 2008.01485).

**Implication for gem-scout teams — the two levers:**
1. **Lower ε — raise individual accuracy:** select better scouts (past
   performance, item 6), give them better signals/tools, de-bias their
   judgments (BTS/SP elicitation, items 3–4).
2. **Raise δ — diversify errors, not just opinions:** recruit scouts with
   *different models* (different features, data sources, heuristics), keep their
   judgments independent before aggregation (Lorenz, item 1), and connect them
   in decentralized — not star — revision networks (Becker et al., item 2).

Beware the trap the theorem warns against: social influence *lowers* δ by
correlating errors, which mechanically *raises* crowd error unless it also
lowers ε enough to compensate (which, per Becker et al., only decentralized
influence reliably does).

**Citation.** Page, S. E. (2007). *The Difference: How the Power of Diversity
Creates Better Groups, Firms, Schools, and Societies*. Princeton University
Press. Identity restated with proof in: Navajas et al., *Psychological
Science*, 35(8), 872 (SI:
[PDF](https://pure.mpg.de/pubman/item/item_3596517_7/component/file_3612275/sj-pdf-1-pss-10.1177_09567976241252138.pdf))
and "On the Quantification of Crowd Wisdom"
([PDF](https://files.osf.io/v1/resources/6ydg4/providers/osfstorage/608b3e9119183d00a854ef8b?action=download&direct&version=1)).

---

## Candidate mechanisms for extracting true quality from contaminated social signals

1. **Second-order elicitation (SP/BTS).** For each item, ask every agent for a
   quality judgment *and* a prediction of the population's judgment. Upweight
   or select answers that are "surprisingly common" (actual frequency >
   predicted frequency). Rationale: cascades make the wrong answer popular, but
   the informed minority *knows* it's a minority — their predictions reveal the
   cascade (Prelec et al. 2017, −48% errors on hard questions vs. majority).
   This is the single highest-leverage mechanism for a gem finder: it turns the
   cascade itself into the diagnostic signal.

2. **Independence-first, then decentralized revision.** Collect independent
   judgments (round 1, no social info — preserves δ and the range, per Lorenz),
   then run 1–2 rounds of peer revision in an *egalitarian* network where every
   agent sees a symmetric subset of peers, never a single dominant "expert"
   agent (per Becker et al., decentralized revision improves accuracy even as
   diversity falls; centralized revision amplifies leader error). Aggregate both
   rounds; a large shift between rounds flags a cascade event.

3. **Select-crowd weighting by past accuracy, not confidence.** Maintain gold
   items with known quality; rank scout agents by accuracy on them and aggregate
   only the top-k (k≈5 in human studies; tune for agent swarms). Downweight or
   ignore self-reported confidence — confidence tracks social convergence, not
   accuracy (Lorenz's confidence effect; SP beat confidence weighting by 24.2%).
   (Mannes, Soll & Larrick 2014.)

4. **Staked markets with a longshot correction.** Let agents stake reputation or
   budget on quality predictions (Hanson/IEM logic: money concentrates the
   informed, manipulation decays within ~24h). Apply an explicit
   favorite–longshot de-biasing for low-visibility items, since markets
   overprice unlikely events — exactly the gem regime (Wolfers & Zitzewitz).

5. **Diversity budgeting via the theorem.** Track ε and δ separately for every
   scout pool: ε via gold-item accuracy, δ via prediction variance. Two
   interventions map to the two levers: (a) *lower ε* — better prompts, tools,
   calibration training, SP/BTS elicitation; (b) *raise δ* — deliberately
   heterogeneous scout roles (different retrieval corpora, different rubrics,
   different model families), independent first judgments, no shared
   pre-training on the same popularity-ranked data. Never "raise δ" with noise;
   the theorem only rewards model diversity that leaves ε intact.
