---
title: "Chapter 3: What must the programmer know before feeding?"
weight: 30
description: "Predict the focal growth sign from known competition rules, and identify when more information is needed."
---

*How little information do we need to decide whether the same rare specialist will grow in two populations?*

If food is supplied in known quantities, the residents feed first and the newcomer's intake determines its count at the next census, a threshold on requests for its preferred food may suffice. We need more information when competitors share access differently or their numbers change during the interval. The calculation depends on the rules, not on whether the competitors belong to the same family tree.

## 3.1 What can we decide before the birds feed? {#sec-3-1}

Return to the matched introductions in [§1.3](01-enabled-spread.md#sec-1-3). We hold 100 residents fixed through a single feeding and focal demographic step. Start with zero food left over, supply eight small and five large food units, and introduce one large-seed specialist. The food units represent equal amounts of food and are divisible. There is no further supply, arrival, departure or change of trait within the step.

Each generalist requests 0.04 small and 0.04 large units; each small-seed specialist requests 0.08 small units and no large units. The programmer supplies the stock, the request mapping and the feeding and count update rules. The resident composition is a starting state we choose to vary. We know the residents' pooled requests before feeding.

Let $Q_l$ be the residents' total request for large-seed food in food units. Since the residents feed first, without substitution, their realized intake of that food is $\min(5,Q_l)$. The remainder is

$$
R_l=5-\min(5,Q_l)=\max(5-Q_l,0).
$$

The founder can take up to three large-seed units, so its intake is $A_l=\min(3,R_l)$. Only if it eats three does it survive and produce one offspring retaining its trait. Otherwise it dies without offspring. Thus the end count $F(1)$ is either two or zero. With one founder, the net change $g=F(1)-1$ is +1 exactly when $Q_l\leq 2$, and −1 otherwise. Equality at two requests gives positive growth here, not zero growth.

[Table 3.1](#table-3-1) traces the consequences of four starting states using the same feeding order. We can compute every remainder before the birds feed.

###### Table 3.1 — Requests, access and count change {#table-3-1}

| Resident case | Requests | Total | Large left | Focal intake | End count | Net change |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Original: 100 generalists | (4, 4) | 8 | 1 | 1 | 0 | −1 |
| Replace 50 | (6, 2) | 8 | 3 | 3 | 2 | +1 |
| Halve both requests | (2, 2) | 4 | 3 | 3 | 2 | +1 |
| Replace 25 | (5, 3) | 8 | 2 | 2 | 0 | −1 |

*Exact calculations under invented rules. Requests are ordered (small, large). Requests, remainder and intake are food units; counts are birds; net change is birds per introduced bird over one step. The replacements are one-for-one with small-seed specialists. The half-demand control keeps all 100 generalists but halves each component of their request. In these four cases resident intake equals requests; this need not hold in general.*

The original and 50-replacement populations have the same resident count and total requests, eight units. Yet the changes are −1 and +1. No predictor using only those two inputs can return the correct sign for both. Asking whether $Q_l\leq 2$ resolves the ambiguity under the fixed rules: one yes-or-no distinction suffices.

There is an equally simple alternative if we know how many generalists are present. If that count is $N_G$, then $Q_l=N_G/25$ under the stipulated request rule, and growth occurs exactly when $N_G\leq 50$. Either predictor uses one aggregate available before feeding. In a list of residents, counting generalists or accumulating their large-food requests takes one pass and one accumulator for this example. If the aggregate is maintained as the population changes, the threshold decision takes constant time; maintaining the aggregate is separate work. If the program already maintains that count, it need not store a separate total of requests or calculate the remainder. If requests vary within a feeding type, however, the count alone may no longer give the threshold classification. If the common stock changes, recalculate the threshold before using either predictor (see [§1.4](01-enabled-spread.md#sec-1-4)). The example shows that total count and total demand can be insufficient, not that every successful predictor has to represent food requests explicitly.

Halving both requests also permits growth, but changes total demand instead of its distribution. Replacing just 25 generalists increases the remainder from one to two, yet the founder still dies. Improved access is not necessarily enough. If instead we allow the founder to feed first, it obtains its three units in all four cases and the outcome is +1 throughout. That is a separate change of acquisition rule, not another result under resident priority. In that rule no resident diet information is needed for the one-step sign.

In all these cases one founder starts among 100 residents and at most two focal birds remain at the end. The share at either census is at most 2/102 (or zero after loss), within the example's declared rarity criterion of 10%. Each result is deterministic, hence its own mean; there is no sampling uncertainty or simulated evolutionary history. A computed remainder is a prediction available before feeding, whereas a measured remainder, measured intake and living end count require their respective events. Unknown requests or an uncertain acquisition rule could leave the sign unidentified.

## 3.2 What if competitors share reproductive sites? {#sec-3-2}

The request threshold rests on a particular acquisition rule. Mills et al. (2020, pp. 151–153, Eqs. 1–4) consider a different ordinary competition calculation. Parents compete to place offspring into sites with different conditions. A parent has a competitive weight as a function of site condition, with the same integral of weight over the full continuous range for every parent. A specialist concentrates that weight around its preferred condition. This is a normalized weight over possible conditions, not a finite stock of food. The authors use a Gaussian-shaped weight on a periodic unit interval: a narrow curve assigns more weight near its preferred condition and less elsewhere. Neither the normalization nor the width identifies the number of actual sites with favorable conditions.

Equal integrated weight does not imply equal weight at the supplied sites. Let $x_a$ be the condition at site $a$, and $w_j(x_a)$ be parent $j$'s weight there. With global dispersal and a positive total weight, Eq. 1 gives the probability that the focal parent wins an eligible site:

$$
p_f(x_a)=\frac{w_f(x_a)}{\sum_j w_j(x_a)}.
$$

The denominator includes the focal parent. Even at identical total integrated weight, changing resident strategies can change the denominator at a particular site. We must distinguish the curves over possible conditions from the actual site sample over which reproduction occurs.

In Fig. 4a and 4d (Mills et al., 2020, pp. 155–156), the authors compare hypothetical strategies against generalists and a community assembled after 30,000 simulated generations. The same extreme specialist in panel a has a narrow peak in both comparisons, with some difference in height. The generalist in panel d gains chances at some conditions and loses them at others. The text and caption reverse the color assignments, so we do not identify the curves by color. A loss for a generalist may benefit other competitors rather than this focal specialist. Neither a peak nor its height difference tells us the sign of total focal gain.

To use the model for our comparison, specify an insertion rule: replace one resident parent with the same focal founder in each of two communities of 10,000 parents. Match the parental count, the founder's strategy and starting share, the actual site conditions, the update and immigration rules, and a one-generation interval. This is a proposed matched calculation, not the authors' reported Fig. 4 test. With 20 sites assigned to independent immigrants, let $\mathcal A$ be the remaining 9,980 sites eligible for offspring. Assuming faithful trait transmission, the expected net count change per founder is

$$
\mathbb{E}[g]=\sum_{a\in\mathcal A}p_f(x_a)-1.
$$

This follows by adding the expectation of the indicator of each site win, whether or not wins are independent. Subtract one because the founder belongs to the replaced generation. Independent immigrants do not enter its descendant count. If all parents have identical weights at every site, each win probability is 1/10,000 and the expected net change is $9980/10000-1=-0.002$, not zero. The founder needs more than one expected win for a positive change. Before assigning immigrant sites uniformly at random, the corresponding unconditional sum over all sites uses a factor of $9980/10000$. Equality of expected wins to one is zero net growth. For a group of $k$ focal parents, sum the win probabilities across all $k$ of them at each eligible site, subtract $k$ from the sum over sites and divide by $k$. Each site has at most one winner, so this counts each offspring only once.

For a single generation, we need the focal weight and aggregate competing weight at the eligible site conditions, together with the founder loss rule, not every parent's identity once those weights are known. If the immigrant sites are not yet assigned, use the unconditional expectation under the specified allocation law instead of treating a subsequently observed assignment as a known input. The sum, or a bound that settles its comparison with one, suffices. If we continue, the competitors and their weights must be updated as descendants and immigrants occupy sites. In an overlapping-generation model we would also need surviving founders, departures and deaths, not just offspring wins.

A prospective use of this model could define rare as at most 1% of the population at both generation censuses, including independent immigrants of the same type in the type share but not in the descendant count. One founder starts at 1/10,000. The expected count calculation includes zero wins and all large gains; it does not guarantee that every realization remains rare. Report exits from the rare regime rather than deleting them. If outcomes leave the rare regime, the full mean is not purely a rare-growth result. A complete generation is the shortest census interval in this update rule. A known state and site sample permit a conditional expectation without sampling trials. Fig. 4 does not establish the two matched expected signs, or that all outcomes would be rare.

## 3.3 What if food arrives continuously? {#sec-3-3}

Posfai et al. (2017, pp. 028103-1–028103-2, Eqs. 1–4) describe competition between cells for a continuous supply of nutrients. Each cell divides a fixed enzyme budget among nutrients. The budget is a capacity for uptake rather than a request or an amount consumed. Nutrients mix uniformly and each contributes additively to growth. Consider equal enzyme costs and nutrient values, fixed strategies, a common enzyme budget $E>0$ per cell and a common constant mortality rate $\delta>0$ (inverse time).

For each nutrient $i$, let $s_i$ be its input rate, $\alpha_{ji}$ the effort per cell of type $j$ allocated to that nutrient, and $n_j$ the abundance of that type. The resource-specific total effort is

$$
D_i=\sum_j n_j\alpha_{ji}.
$$

Every type satisfies $\sum_i\alpha_{ji}=E$, with nonnegative allocations, abundances and supplies. In nutrient-equivalent growth units, the uptake rate per unit effort is $r_i(c_i)$ at concentration $c_i$. At a fast resource balance with no losses except uptake, Eq. 1 reduces to $s_i=D_i r_i(c_i)$. This yields $r_i(c_i)=s_i/D_i$; the actual uptake per cell of type $j$ on nutrient $i$ is $\alpha_{ji}s_i/D_i$. Supply is a flow, effort a capacity, and uptake a flow that depends on both. Thus Eqs. 2–4 give the net growth rate per cell

$$
h_j=\sum_i\alpha_{ji}\frac{s_i}{D_i}-\delta.
$$

The balance must be feasible: for every nutrient term used, $D_i>0$ and $s_i/D_i$ must be attainable by the uptake function at a finite concentration. For the paper's normalized Monod uptake function, the ratio must lie in $[0,1)$. Positive supply with zero effort has no lossless balance; zero divided by zero is not a prediction. If both supply and effort are zero, that unused nutrient can be omitted from the uptake calculation; we have not determined its concentration from the balance equation. Slow resource adjustment, storage or degradation would require additional state or a different calculation.

Introduce $k>0$ cells that allocate their entire budget to nutrient $i$. Write $U_i$ for resident effort on it. The initial total is $D_i=U_i+kE$, including the founders. With positive supply and mortality, the instantaneous focal rate is

$$
h_f=\frac{Es_i}{D_i}-\delta.
$$

It is positive exactly when $D_i<Es_i/\delta$, or equivalently $U_i<Es_i/\delta-kE$. Equality is zero net rate. If the latter bound is nonpositive, no nonnegative resident effort permits positive instantaneous growth. Omitting the founder's effort, even when rare, can change the result or make the balance infeasible. With zero focal supply the rate is $-\delta$.

At matched resident abundance, starting founder count, common budget, nutrient input rates and mortality, combined capacity across all nutrients is identical. In fact, summing the abundance equations over all types gives $dN/dt=\sum_i s_i-\delta N$, where $N=\sum_j n_j$ is total abundance. At feasible lossless balance every supplied nutrient is taken up. Total capacity is $EN$. Matched total initial abundance and total input through time therefore give equal total abundance and capacity trajectories, without requiring equal resource-specific effort trajectories. Yet reallocating capacity can move the focal resource's total across its threshold, if both states admit a fast balance. For this instantaneous sign one resource-specific total suffices. A type growing from several nutrients generally needs the relevant totals for each contribution to the sum. Unlike the bird threshold, this comparison decides a rate, not the count at an end census.

## 3.4 When do starting totals stop being enough? {#sec-3-4}

For the continuous deterministic equations with no further introduction or trait switching, $n_f(0)=k>0$ and $dn_f/dt=h_f n_f$. For a common interval $T>0$ over which the fast balance remains feasible, the net count change per founder is

$$
g=\exp\left(\int_0^T h_f(t)\,dt\right)-1.
$$

The sign of the accumulated net rate decides the sign of $g$; a sign at the start alone does not. In particular, $D_i(t)$ includes the changing focal abundance. At fixed positive focal supply a bound $0<D_i(t)\leq B<Es_i/\delta$ throughout the interval implies $\int_0^T h_f(t)\,dt\geq T(Es_i/B-\delta)>0$. A bound or other sufficient information can decide the sign without reconstructing every population trajectory.

Allocation need not change just because other populations change. For example, with unit budgets and mortality $1/2$, let the sole user of nutrient 1 be one focal cell at supply $1/2$. Let 199 other cells use only nutrient 2 at supply 90. The initial per-effort uptake rates $1/2$ and $90/199$ are feasible. The founder stays at abundance one while the other population initially declines at $90-199/2$. Thus $D_1$ remains one even as total abundance changes. Conversely, even the initial totals for *every* nutrient can fail to decide the finite sign. [Appendix B](appendix-b-nutrient-forecast.md) compares two starting states with identical total abundance, supply, budgets and initial effort per nutrient, but different strategies sharing effort across nutrients. The focal rate starts at zero in both states and then becomes negative in one and positive in the other. The difference persists over a sufficiently short common interval while the founder stays rare. The initial aggregation loses information about how the competing populations will change.

For random starting states with deterministic conditional paths, the overall mean is the mean of the exponentiated integrals minus one, not the exponential of the mean integral minus one. For stochastic births, deaths and possible extinction, count living founders and trait-bearing descendants at the common end census and average the net changes, including complete losses, as in [§1.1](01-enabled-spread.md#sec-1-1). A mean log-growth rate is not the criterion for mean count growth. Declare rarity and the common observation interval before the comparisons; if any outcomes leave the rare regime, retain them and qualify the interpretation.

The coexistence result reported by Posfai et al. (2017, Fig. 3, p. 028103-3) compares sets of metabolic strategies and their eventual equilibria. Adding a strategy can change which other types coexist without introducing a new nutrient. That result is not a matched introduction at fixed resident count, and coexistence is not evidence of early positive focal growth only after a resident change. The thresholds and forecast argument here are deductions from their equations, not new runs of their model.

## What this means in practice {#practical-meaning}

Start with the cheapest sufficient information, given the specified outcome and acquisition rule. [Table 3.2](#table-3-2) distinguishes what we need to know and what the calculation decides. In all three cases total population size or a common total allocation alone need not settle the focal outcome.

###### Table 3.2 — Information for the focal growth decision {#table-3-2}

| Rule | Information beyond common inputs | Decision |
| --- | --- | --- |
| Residents feed first | Focal-food requests or an equivalent known proxy | One-step count sign |
| Parents contest sites | Focal and aggregate weights at eligible site conditions; founder loss | Expected one-generation count sign |
| Continuous nutrient balance | Total effort on the focal nutrient, including the founder | Instantaneous specialist rate sign |
| Changing nutrient competition | Integrated net rate or a sufficient sign bound, using valid balances over the interval | Deterministic finite count sign |

*These are conditional calculations, not a ranking of biological accuracy. Food requests, site weights and enzyme capacity are different quantities; none is a measured intake or count. The site and nutrient models do not report the matched rare-founder test from Chapter 1.*

Strip out the ancestry labels and keep the feeding traits, site weights or enzyme allocations and the rules unchanged. Every calculation remains identical. We still need descent information to identify focal descendants and exclude independent arrivals in an open population. The history of related branches makes the natural case a question about adaptive radiation, but no extra rule for species formation is needed for these competition predictions.

On Daphne Major, shared use of a food and a change in its observed share in the resident diet give us neither the requests nor the allocation-to-intake and intake-to-count rules. We need to establish whether earlier resident removals actually limited the visitors' acquisition at comparable supply, whether that acquisition affected local survival, settlement and reproduction, and how the same kind of visitor would have fared without the change. [Chapter 2](02-daphne-major.md) identifies those missing observations. A conditional forecast under known rules is not that historical counterfactual.

If the simple request calculation suffices, use it; a type count with a fixed request mapping is just as good. If access depends on encounter or contest conditions, represent those conditions. If the sign depends on changes through time, track the relevant state or establish a sufficient bound. Before adding detail, ask whether two states indistinguishable to the simpler calculation could give different answers under the same rules.

The biological observations tell us which assumptions to challenge first, not which model to declare correct. Prior consumption would make a depletion calculation useful; direct contests would call for measured access or encounters rather than automatic resident priority. Changing crop and replenishment could require time-dependent resource state. If visitors already fed adequately, a [settlement comparison](02-daphne-major.md#table-2-2) would need readiness and departure rules rather than a more elaborate feeding calculation. In each case the acquisition and demographic rules must be supported independently of the outcome they are used to explain. A more detailed model does not recover unobserved inputs or the missing unaltered comparison. None of these choices explains how a new resource or trait arose, how species form, whether the focal lineage persists or whether opportunities for further innovation keep arising.
