# Part A — Foundations: Wisdom of Crowds, When Crowds Fail, Threshold Models of Consensus

Research brief for the "hidden gem finder" project (detecting high-quality, low-visibility items; later applied to agent swarms). Theory survey only; no code. Prepared 2026-10-02.

**Confidence tags:** 🟢 = well-evidenced / peer-reviewed · 🟡 = formal model/theory, thin or mixed empirical test · 🔴 = pop-science retelling, verify against primary source

---

## 1. Condorcet's jury theorem (1785)

**Claim:** If a group decides a binary question with an objectively correct answer by majority vote, and every voter is *independently* correct with the *same* probability *p* **> 1/2**, then the probability that the majority is correct **rises monotonically with group size and → 1 as n → ∞** (the "infallibility" thesis). Larger groups are better truth-trackers (the "growing reliability" thesis). 🟢

**The flip side:** If each voter is *worse* than a coin flip (*p* < 1/2), the theorem runs in reverse — the majority's probability of being correct → **0** as n grows; the "optimal jury" is a single voter. With p = 0.45, a majority of 101 is right only ~16% of the time and a majority of 501 ~1% of the time. 🟢

**Required assumptions** (Bovens & Rabinowicz 2006; Fey 2003; List & Goodin 2001):
1. Binary question with an objectively correct answer.
2. **Competence:** each voter correct with probability *p* > 1/2 (homogeneous in the classic version).
3. **Independence:** votes are statistically independent of each other.
4. Sincere voting (no strategic misvoting).

**Modern extensions / critiques:**
- **Heterogeneous competence** — Grofman, Owen & Feld (1983) show versions of the theorem survive when voters differ in competence. 🟢
- **Correlated votes** — Ladha (1992, "The Condorcet Jury Theorem, Free Speech, and Correlated Votes") shows correlation between votes *weakens* the result but does not always destroy it; **independence violations are the most damaging failure mode in practice**. 🟢
- **Limits of the theorem** — Berend & Paroush (1998) and Romaniega Sancho (2022): without strong evidence of competence, the thesis does not hold almost surely; Dietrich-style critiques argue the infallibility thesis "does not even seem helpful as an approximation… and has led the debate astray" for real large-scale democracy. 🟢

**Sources:**
- Condorcet, N. (1785). *Essai sur l'application de l'analyse à la probabilité des décisions rendues à la pluralité des voix.* Paris: Imprimerie Royale. 🟢
- Jury-theorems survey (Dietrich et al.): https://philarchive.org/archive/DIEJT-4v1
- Overview with extensions: https://www.argumentree.com/blog/condorcet-jury-theorem/
- Ladha (1992) and Grofman, Owen & Feld (1983) referenced via the above.

**Hidden-gem relevance:** aggregation only beats individuals when judgments are *independent* and *competent* — so the project's quality estimates must be built from uncorrelated signals; any "agents watch other agents' scores" step needs correlation-discounting.

---

## 2. Galton's ox-weight experiment ("Vox Populi", Nature 1907)

**Claim:** At the 1906 Plymouth fat-stock show, a weight-judging competition for a slaughtered, dressed ox collected **787 usable entries** (after weeding out 13 defective/illegible cards). Galton ranked the guesses and took the **median (the "middlemost" estimate, i.e., the vox populi) = 1,207 lb**. The dressed weight of the ox was **1,198 lb** — so the vox populi was **9 lb (0.8%) too high**. Galton concluded the result was "more creditable to the trustworthiness of a democratic judgment than might have been expected." 🟢

**Numbers verified against the primary source and an archival audit:**
- **787 entries, median 1207, actual 1198, error 9 lb / 0.8%** — as Galton reported in "Vox Populi," *Nature*, 7 March 1907. 🟢
- **Correction (Wallis 2014):** Kenneth F. Wallis re-examined Galton's worksheets (*Statistical Science* 29(3):420–424, 2014) and found small errors in all three figures: among 787 observations the true median (394th ranked entry) is **1,208 lb**, and the organizer's letter gives the dressed weight as 10 cwt, 2 qr, 21 lb = **1,197 lb** — so the true error is **11 lb**, not 9. The headline ("crowd within ~1%") is unaffected. 🟢
- **Common misretelling:** Surowiecki popularized the story and (per Levy & Peart 2002) reported the *mean* while Galton reported the *median*; Galton himself used the mean in an earlier *Nature* letter ("One Value, One Vote"), which is the source of the confusion. The mean was actually closer to the truth than the median in this case. 🔴 (for the retelling; the underlying numbers remain as above)

**Sources:**
- Galton, F. (1907). "Vox Populi." *Nature*, 75, 414. doi:10.1038/075414a0 🟢
- Wallis, K. F. (2014). "Revisiting Francis Galton's Forecasting Competition." *Statistical Science*, 29(3), 420–424. Summary PDF: https://hummedia.manchester.ac.uk/schools/soss/economics/conference/Ken%20Wallis.pdf
- Mean-vs-median retelling note: https://www.econlib.org/archives/2007/10/surowieckis_mis.html
- Dataset mirror: https://rdrr.io/github/jrnold/datums/man/VoxPopuli.html

---

## 3. Surowiecki's four conditions (*The Wisdom of Crowds*, 2004)

**Claim:** Crowds are wise **only under conditions**; remove one condition and the crowd degrades into a mob, a committee, or an echo. The four requirements (Wikipedia's table of ch. 2–5): 🟡 (pop-science synthesis; framework itself not peer-reviewed, but grounded in the literatures below)

1. **Diversity of opinion** — each person should have *private information*, even if it is just an eccentric interpretation of the known facts. *Why:* errors must point in different directions so they cancel in aggregation.
2. **Independence** — people's opinions are not determined by the opinions of those around them.
3. **Decentralization** — people can specialize and draw on local knowledge.
4. **Aggregation** — some mechanism exists for turning private judgments into a collective decision (vote, market, average, median) — not a discussion where the loudest voice wins.

**Concrete examples — success:**
- *Who Wants to Be a Millionaire*: the studio **audience** (diverse, independent, decentralized) answers correctly **~91%** of the time; "phone a friend" experts manage only ~**65%**. 🟢
- **Iowa Electronic Markets** prediction markets consistently outperform polls and expert forecasts at calling elections (Berg et al.). 🟢
- Galton's ox competition itself (median within ~1%). 🟢

**Concrete examples — failure:**
- **NASA / Columbia:** at the management meetings that doomed Columbia, accurate engineering information existed at the edges, but the status-driven, time-boxed, dissent-skeptical meeting structure never aggregated it into the decision — "a crowd was present; no mechanism was." 🟡
- **Stock-market bubbles** (mobs, not crowds): herding destroys independence and decentralization, so shared bias *amplifies* instead of canceling. 🟡
- **The US intelligence community pre-Iraq War:** Surowiecki's canonical case of a system with no genuine aggregation mechanism despite having many analysts. 🟡

**Portable practice from the book:** "collect first, discuss second" — gather private, written estimates *before* any group discussion, since unstructured discussion polarizes groups and makes them more confident but less accurate. 🟡

**Sources:**
- Surowiecki, J. (2004). *The Wisdom of Crowds: Why the Many Are Smarter Than the Few and How Collective Wisdom Shapes Business, Economies, Societies and Nations.* Doubleday. 🟡
- Condition table: http://en.wikipedia.org/wiki/The_Wisdom_of_Crowds
- Annotated summary: https://github.com/terrylinhaochen/answerwithbooks/blob/HEAD/src/content/books/the-wisdom-of-crowds.md

---

## 4. Information cascades / herding — Bikhchandani, Hirshleifer & Welch (1992)

**Claim:** An **informational cascade** occurs when it is *optimal* for an individual, having observed the actions of those ahead of them, to follow the behavior of the predecessors **regardless of their own private information**. Localized conformity of behavior *and* the fragility of mass behaviors can both be explained this way. 🟢

**Model setup** ("A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades," *Journal of Political Economy* 100(5):992–1026):
- People decide **sequentially**, each once, from a limited action space, with incomplete information.
- Each person observes the decisions of those before them *and* receives their own private signal.
- Once a few people make the same choice, later decision-makers rationally conclude "all these people can't be wrong" and **discard their private signal** — the cascade has started.
- The cascade is **fragile**: because almost no private information is being accumulated after it starts, a small public signal, a visible dissent, or a slightly different sequence of early movers can shatter or redirect it. 🟢

**Why cascades can lock onto the wrong choice:** the cascade's direction depends disproportionately on the *early* draws of private signals — it is path-dependent and idiosyncratic. Later unanimity *looks* like consensus of independent judgments but is in fact **one data point** (the early movers) copied many times. Cascades explain fads, fashion, customs, and cultural change — and market bubbles — as fully rational behavior with no need for irrationality. 🟢

**Empirical support:** Anderson & Holt (1997, *American Economic Review* 87:847–862) demonstrated cascades in the lab; Banerjee (1992, *QJE* 107:797–818) derived a parallel herd-behavior model independently. JEP 1998 survey (BHW): https://pdf.stafforini.com/bikhchandani-1998-learning-behavior-others.pdf 🟢

**Sources:**
- Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992). "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades." *J. Political Economy*, 100(5), 992–1026. JSTOR stable URL: http://www.jstor.org/stable/2138632 ; abstract + PDF: https://sites.uci.edu/dhirshle/abstracts/a-theory-of-fads-fashion-custom-and-cultural-change-in-informational-cascades/
- Banerjee, A. V. (1992). "A Simple Model of Herd Behavior." *Quarterly Journal of Economics*, 107, 797–818. 🟢

**Hidden-gem relevance:** popularity is cascade-contaminated — an item's download count conflates quality with early-luck ordering. Quality detection must therefore model the *sequence* (who moved first, independently) rather than the final tally.

---

## 5. Asch conformity experiments (1951–1956)

**Claim:** When a unanimous group confidently states a clearly wrong answer, ordinary people deny the evidence of their own eyes to go along with the group — but only about **one-third** of the time, and the unanimity of the group is the load-bearing element. 🟢

**Setup & headline numbers** (Asch 1951 at Swarthmore; published longer form 1956):
- Naïve male student participant sits with **7 confederates** (actors) in a "vision test": match a target line to one of three comparison lines; the correct answer is obvious. Confederates give the correct answer on 2 warm-up trials, then unanimously give the same **wrong** answer on 12 of 18 trials (the "critical trials").
- Subjects answering alone get it right ~**99%** of the time (control n=37).
- Under group pressure: ~**32% of responses on critical trials** were conforming errors (≈ one-third); **~74–75%** of participants conformed at least once; ~25% never conformed. 🟢

**Conditions that raise / lower conformity** (Asch's variations, 1955): 🟢
- **Group size:** 1 confederate → ~3% conformity; 2 confederates → ~13.6%; 3 confederates → ~31.8%; adding more (up to 15) barely increases it — **three is the saturation point**. Smaller groups raise, but only to a point.
- **Unanimity — the master switch:** one confederate dissenter giving the **correct** answer → conformity drops from ~37% to ~**5%**; a dissenter giving a *different wrong* answer → ~**9%**. Breaking unanimity is by far the strongest lever for lowering conformity.
- **Task difficulty:** smaller line-length differences (harder/more ambiguous task) → *more* conformity (informational social influence).
- **Anonymity / written responses:** allowing private (written) rather than public (spoken) answers substantially reduces conformity (normative pressure needs an audience).
- **Meta-analytic update:** Bond & Smith (1996, *Psychological Bulletin*) found conformity effect sizes **declined in the US since the 1950s** and are higher in collectivist cultures — the one-third rate is not universal law. 🟢

**Critiques:** artificial task, all-male 1950s student sample, deception ethics; remembered as more universal than the data support (the forgotten half of Asch's message is *independence* — a quarter of subjects never yielded, and one dissenter liberates most people). 🟢

**Sources:**
- Asch, S. E. (1951). "Effects of group pressure upon the modification and distortion of judgment." In H. Guetzkow (Ed.), *Groups, Leadership and Men*. Pittsburgh: Carnegie Press. 🟢
- Asch, S. E. (1956). "Studies of independence and conformity: I. A minority of one against a unanimous majority." *Psychological Monographs*, 70(9). 🟢
- Bond, R., & Smith, P. B. (1996). "Culture and conformity: A meta-analysis of studies using Asch's (1952, 1956) line judgment task." *Psychological Bulletin*, 119(1), 111–137. 🟢
- Variation figures summary: https://www.brainscape.com/flashcards/social-influence-asch-s-conformity-resea-13352605/packs/21380454

**Hidden-gem relevance:** this is the strongest evidence that *observed* choices understate private quality judgments — and that a *single visible independent dissenter* unlocks honest signal. A detection system should create conditions where independent judgment is safe, not aggregate public votes raw.

---

## 6. Groupthink (Janis 1972)

**Claim:** Highly cohesive groups under pressure make systematically defective decisions because **striving for unanimity overrides realistic appraisal of alternatives** — "a mode of thinking that people engage in when they are deeply involved in a cohesive in-group when the members' strivings for unanimity override their motivation to realistically appraise alternative courses of action" (Janis 1972, p. 9). 🟡 (case-study theory; empirical support debated — see critiques)

**The eight symptoms** (in three categories):
- *Type I — Overestimation of the group:* (1) **Illusion of invulnerability** → excessive optimism and risk-taking; (2) Unquestioned **belief in the group's inherent morality** → ignoring ethical consequences.
- *Type II — Closed-mindedness:* (3) Collective **rationalization** of warnings that challenge assumptions; (4) **Stereotyping** of outgroups/opponents as weak, evil, biased, or stupid.
- *Type III — Pressures toward uniformity:* (5) **Self-censorship** of deviant ideas; (6) **Illusion of unanimity** (silence = agreement); (7) **Direct pressure** on dissenters, couched as "disloyalty"; (8) Self-appointed **mindguards** shielding the group from dissenting information.

**Antecedent conditions:** high group cohesiveness + structural faults (insulation, directive/impartial-less leadership, lack of norms for methodical procedure) + high-stress situational context. 🟡

**Case structure:**
- *Primary case:* the **Bay of Pigs invasion (April 1961)** — Kennedy's advisory group; *Victims of Groupthink: A Psychological Study of Foreign-Policy Decisions and Fiascoes* (1972) developed the theory from this and the Vietnam escalation cases.
- *Canonical later case:* the **Challenger disaster (Jan 1986)** — NASA managers' "go" decision despite Thiokol engineers' O-ring warnings at low temperature: illusion of invulnerability ("true of every other flight we have had"), moral-rule shift ("prove it is *unsafe* instead of the other way around"), collective rationalization of the secondary O-ring. Applied in the 2nd edition (1982) era and later chapters. 🟡
- *Critiques:* subsequent reviews found the evidence base thin and definitions fuzzy — Park (1990) and others argued many "symptoms" are post-hoc and the theory is hard to falsify; the productive core survives as *group polarization* and *suppression of dissent* research. 🟢 (the critique is well documented)

**Sources:**
- Janis, I. L. (1972). *Victims of Groupthink: A Psychological Study of Foreign-Policy Decisions and Fiascoes.* Boston: Houghton Mifflin. 🟡
- Symptom taxonomy reference: https://www.psychologynoteshq.com/groupthink/
- Challenger application with commission quotes: http://netk.net.au//Psychology/Psychology17.pdf
- Critiques overview (Park 1990 et al.): http://en.wikipedia.org/wiki/Groupthink

**Hidden-gem relevance:** a warning for the *detector itself* — a tight, cohesive agent swarm with status dynamics can suppress the very dissent signals (the lone good early pick) that hidden-gem detection depends on. Design explicitly against mindguards and silence-as-agreement.

---

## 7. Salganik, Dodds & Watts — MusicLab (2006, *Science*)

**Claim:** Social influence **increases both the inequality and the unpredictability of success**; quality matters but is only a partial determinant of which items become hits. 🟢

**Design** (Salganik, Dodds & Watts, "Experimental Study of Inequality and Unpredictability in an Artificial Cultural Market," *Science* 311(5762):854–856, 2006; DOI 10.1126/science.1121066):
- **14,341 participants** recruited via a teen-interest website; **48 songs** by unknown bands (from purevolume.com).
- **8 "social influence" worlds** (~700 participants each) — subjects saw download counts (and, in experiment 2, song ordering) from *their own world only* — plus **1 independent world** (~1,400 participants) with no social information.
- Participants could listen to any songs, rate them 1–5 stars, and download those they liked.

**Findings:**
- Increasing the strength of social information **↑ inequality** (more winner-take-all outcomes) and **↑ unpredictability** (the same songs did wildly differently across the 8 worlds). 🟢
- Quality — measured as market share/rank in the **independent** world — was only a partial predictor: *"The best songs rarely did poorly, and the worst rarely did well, but any other result was possible."* 🟢
- Canonical example: **"Lockdown" by 52metro** ranked **26th of 48** in the independent world, yet came in **#1 in one social-influence world and #40 in another** — same song, same quality, radically different outcomes depending on the world's early history. 🟢
- Self-fulfilling-prophecy follow-up (Salganik & Watts 2008, *Social Psychology Quarterly* 71:338–355): manipulating initial download counts steered long-run outcomes, confirming early luck can be manufactured. 🟢

**Sources:**
- Salganik, M. J., Dodds, P. S., & Watts, D. J. (2006). *Science*, 311(5762), 854–856. PDF: https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf ; Wharton PDF: https://marketing.wharton.upenn.edu/wp-content/uploads/2018/09/09.18.2018-Watts-Duncan-PAPER-1-s_d_w_Science.pdf
- Supporting methods: http://pdodds.w3.uvm.edu/research/papers/years/2006/salganik2006a_supp.pdf
- Lay summary: https://www.livescience.com/7016-science-hit-songs.html
- Follow-up: Salganik, M. J. & Watts, D. J. (2008). "Leading the herd astray." *Social Psychology Quarterly*, 71, 338–355. 🟢

**Hidden-gem relevance:** the paper's core message *is* the hidden-gem hypothesis — there exist items of genuinely high quality (mid-to-high in the independent ranking) that drew unlucky worlds and stayed invisible. The independent world gives an operational definition of **quality-without-social-contamination**: the target metric for a hidden-gem finder.

---

## 8. Granovetter threshold models (1978) + Rogers adopter categories

**Claim:** For any binary decision where costs/benefits depend on how many others choose it, each actor has a **threshold** — the number or proportion of others who must act first before that actor does (the point where net benefits exceed net costs). From the *frequency distribution* of thresholds, the model computes the ultimate **equilibrium** number who act. Tiny differences in the distribution can produce drastically different outcomes. 🟢

**The riot-model demonstration** (Granovetter, "Threshold Models of Collective Behavior," *American Journal of Sociology* 83(6):1420–1443, May 1978):
- Imagine **100 people** milling in a square; thresholds uniformly distributed **0, 1, 2, …, 99**. The threshold-0 "instigator" breaks a window → threshold-1 joins → threshold-2 joins → … **equilibrium = 100** (full cascade / bandwagon). 🟢
- Now perturb: **remove the threshold-1 individual and replace them with a threshold-2**. By any conventional description the two crowds are "essentially identical" — but now the instigator riots, nobody with threshold 1 exists, and **the riot dies with exactly 1 rioter**. Equilibrium = 1. 🟢
- The lesson: *"it is hazardous to infer individual dispositions from aggregate outcomes"* — a "crowd of radicals" vs. "a demented troublemaker while solid citizens looked on" are identical compositions; the difference is entirely in the aggregation process, specifically a **gap in the threshold distribution**. 🟢
- Applications named: riots, **diffusion of innovations**, rumors and diseases, strikes, voting, migration, leaving social occasions, bystander intervention. 🟢

**Critical mass:** later extensions (Oliver & Marwell, Marwell & Oliver 1993) focus on how a small committed subset can start cascades — the threshold model's core mechanism is now standard in cascade/diffusion modeling. 🟢

**Rogers adopter categories** (Everett Rogers, *Diffusion of Innovations*, 1st ed. 1962; categories under the standard normal curve): 🟢
| Category | Share | Description |
|---|---|---|
| Innovators | **2.5%** | Venturesome risk-takers (beyond 2 SD) |
| Early adopters | **13.5%** | Respected opinion leaders (1–2 SD) |
| Early majority | **34%** | Deliberate, just before average (−1 SD to mean) |
| Late majority | **34%** | Skeptical, adopt after majority has |
| Laggards | **16%** | Traditionalists, adopt only when necessary |

Numbers verified against Rogers' formulation (2.5/13.5/34/34/16 summing to 100%). 🟢

**Sources:**
- Granovetter, M. (1978). "Threshold Models of Collective Behavior." *AJS*, 83(6), 1420–1443. PDF: https://cuhkqa.mirrorweb.com/qa/20240123042327mp_/http:/www.cse.cuhk.edu.hk/~cslui/CMSC5734/Granovetter-threshold_models.pdf
- Rogers, E. M. (1962). *Diffusion of Innovations.* New York: Free Press of Glencoe. Adopter-curve PDF: https://ftp.kcregap.org/Resources/AT0flI/1OK021/DiffusionOfInnovationsEverettMRogers.pdf

**Hidden-gem relevance:** the equilibrium-sensitivity result is a warning *and* a tool — popularity outcomes are fragile to tiny early-distribution changes (don't overfit to them), while the threshold-0/1 "instigators" and Rogers innovators are the detectable agents whose early picks precede cascades.

---

## Candidate mechanisms: detecting quality-before-consensus

1. **Independent-first quality estimation (the "independent world" baseline).** Operationalize MusicLab's independent world: score items from judgments collected *before* any social exposure (private agent ratings, pre-registered, no visible counters). Surowiecki's "collect first, discuss second" + Asch's unanimity finding say public signals are systematically contaminated; the clean quality signal lives in the independent layer.
2. **Early-minority / instigator tracking.** Watch the threshold-0 and threshold-1 actors (Granovetter's instigators; Rogers' innovators 2.5%): which items do *repeat* early adopters pick that the crowd hasn't followed yet? A pick by an agent with a proven early-then-right record, sitting at low visibility, is a candidate hidden gem. Cross-check against their historical precision to avoid hype-seekers.
3. **Dissenter-persistence filter (cascade-fragility probe).** From BHW: cascades are fragile and contain almost no accumulated private information after onset. Items that keep earning *new, independent* positive judgments after a cascade has passed them by — the "best songs rarely did poorly" half of MusicLab's nuance — are quality signals that survived a bad draw. Rank by quality-per-unit-visibility, not raw visibility.
4. **Correlated-vote discounting in aggregation.** Apply the Ladha (1992) insight to the detector's scoring: downweight judgments that followed a visible cascade (sequential, post-social-exposure picks) and upweight independent ones. Concretely: model the decision sequence, estimate how much of an item's score is cascade-copied vs. independent, and surface items whose *independent* score is high relative to their *observed* popularity. (Analogous to Kao & Berdahl's bias/social-information correction for crowd estimates, *J. Roy. Soc. Interface* 2018.)
5. **Critical-mass seeding tests.** Invert the riot demo: instead of predicting which items cascade naturally, *probe* candidate hidden gems with small, independent seed audiences (the threshold-1 slot) and observe whether they ignite. Items that tip easily with tiny seeds behave like the uniform-distribution crowd — high latent quality, just missing their instigator. This turns the fragility of equilibria into a measurement instrument.
