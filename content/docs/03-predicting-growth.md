---
title: "Chapter 3: What must the programmer know before feeding?"
weight: 30
description: "Predict the focal growth sign from known competition rules, and identify when more information is needed."
---

*How little information do we need to decide whether the same rare specialist will grow in two populations?*

You have saved two copies of a population of digital birds. Both contain 100 residents and one newly introduced large-seed specialist. You know how much food you have scattered and how much food the residents will request in total. Can you tell which copy will support the newcomer without watching a single bird eat?

Sometimes one additional number is enough. But why predict growth rather than just run the simulation? We want to isolate the interaction through which a change in the residents can make a previously unsuccessful type viable while rare. The paired introductions give us a small test of that interaction, even if no such specialist has arisen by mutation yet.

The test is not itself an evolutionary simulation: we choose which residents to replace and which specialist to introduce. The number we need for the prediction depends on how the organisms acquire resources and leave descendants. If they share reproductive sites or compete while food arrives continuously, the calculation changes.

## 3.1 What can we decide before the birds feed? {#sec-3-1}

Return to the two introductions in [§1.3](01-enabled-spread.md#sec-1-3). With no leftover food, supply eight small and five large food units to each copy before feeding. These are divisible seed equivalents of equal food value. Hold the 100 residents fixed through one feeding step and the end census. There are no subsequent inputs, arrivals, departures or changes of trait during the step.

Each generalist requests 0.04 units of each kind. Each small-seed specialist requests 0.08 small units and no large units. Replace half of the generalists with small-seed specialists in one copy. Every resident still requests 0.08 units in total.

Imagine following the founder into the original copy. The residents eat first, taking four of the five large units. The founder can find only one. In the altered copy, half the residents have redirected their requests to small food. The residents eat only two large units, leaving three for the founder.

We programmed the founder to take up to three large units. If it gets all three, it survives and has one offspring of its type. If not, it dies without offspring. That is a stipulated demographic rule, not an estimate of a real bird's needs.

### Follow the update

Here is a reference function for testing a single feeding and focal count update. It does not update the residents, generate mutations or advance a population through generations. Inputs are two-element vectors of supplied stocks and pooled resident requests (nonnegative food units, ordered small then large). Residents cannot substitute foods; they take no more than their requests or the stock. The returned value is the change in focal count per introduced bird, with one founder at the start.

```python
def net_change(stock, requests):
    eaten = [min(b, q) for b, q in zip(stock, requests)]
    left = [b - x for b, x in zip(stock, eaten)]
    acquired = min(3, left[1])
    end_count = 2 if acquired == 3 else 0
    return end_count - 1
```

Use exact arithmetic for this example; an implementation with rounded floating-point requests needs to handle the boundary explicitly. Notice the order: the resident intake determines the food remaining; the newcomer takes from that remainder; its own intake determines the living count. The inputs have two components (Python indices zero and one). Nothing in the update asks which birds share an ancestor.

[Table 3.1](#table-3-1) traces the four cases at stock (8, 5). In the first two rows, count, total requests, supplied stock, founder share, other rules and census interval match. Notice how the large-food remainder changes.
###### Table 3.1 — Requests, access and count change {#table-3-1}

| Resident case | Requests | Total | Large left | Focal intake | End count | Net change |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Original: 100 generalists | (4, 4) | 8 | 1 | 1 | 0 | −1 |
| Replace 50 | (6, 2) | 8 | 3 | 3 | 2 | +1 |
| Halve both requests | (2, 2) | 4 | 3 | 3 | 2 | +1 |
| Replace 25 | (5, 3) | 8 | 2 | 2 | 0 | −1 |

*Exact calculations under invented rules. Requests are ordered (small, large). Requests, remainder and intake are food units; counts are birds; net change is birds per introduced bird over one step. The replacements are one-for-one with small-seed specialists. The half-demand control keeps all 100 generalists but halves each component of their request. In these four cases resident intake equals requests; this need not hold in general.*

The same total request of eight units gives a loss of one focal bird in the original copy and a gain of one in the altered copy. A predictor told only the resident count and total requests receives identical inputs for these different outcomes. It cannot get both signs right.

[Figure 3.1](#f04) separates the information available to the predictor from the outcomes of running the step. Compare the identical total requests with the different requests for large food.

###### Figure 3.1 — Predicting the feeding outcome before it happens {#f04}

![Both copies have 100 residents, one founder, and total requests of eight food units. Before feeding, large requests of four and two predict net changes of minus one and plus one. After resident-first feeding, the respective large remainders and focal intakes are one and three, yielding zero and two focal birds at the end census.](/figures/f04_feeding_trace.svg)

*Exact stipulated example, not observed bird behavior. G denotes a generalist (square), S a small-seed specialist (diamond), and L the large-seed founder (outline); each symbol labels a group or founder, not a quantity or ancestor. All food quantities are divisible food units. The known stock and resident-first rule leave enough food for growth precisely when large requests do not exceed two units. Net changes are living focal birds per introduced bird over one step; the rows below the dashed line are predictions of values observable only after the corresponding events, not measurements.*

The upper half is enough to forecast the sign under these rules; the lower half is not an additional source of information before feeding. The calculated remainder uses the known stock and requests, whereas the realized remainder must wait for resident feeding.

The other rows tell us why the distinction matters. Halving the original requests also leaves three large units for the founder. That enables growth by reducing demand rather than reallocating an equal demand. Replacing just 25 residents improves access, from one large unit to two, but the founder still dies. More food does not always change the sign.

### Can we skip the update?

Let $Q_l$ be the total large-food request. Because the residents eat first, the large-food remainder $R_l$ is the supplied five units minus what they take:

$$
R_l=5-\min(5,Q_l)=\max(5-Q_l,0).
$$

The founder gets three units exactly when $R_l$ is at least three. Equivalently, it grows if and only if $Q_l\leq 2$. At exactly two units of resident requests it gains one bird, not zero. If the only output we want is the sign of the count change, we can replace the whole calculation with that comparison.

There is an equally good shortcut. Under the original per-type request mapping, every generalist contributes 0.04 large units and every small-seed specialist contributes zero. If there are $N_G$ generalists, $Q_l=N_G/25$. The same decision can be made by testing $N_G\leq 50$. We do not need a separate resource-request variable if the program already keeps that count.

Either aggregate is available before feeding and costs one pass through the residents with one accumulator if we start with their records. If the aggregate is already maintained, the decision takes constant time, apart from maintaining it. The two-resource feeding trace additionally uses both request aggregates. Counting generalists will not necessarily work if individuals of the same type make different requests or if their request rule changes, as in the half-demand control. Nor can we reuse the same threshold if the stock changes: with seven large units we can permit four units of requests and still leave three (see [§1.4](01-enabled-spread.md#sec-1-4)).

Change the feeding rule instead. If the newcomer feeds first, it obtains three of the five large units in every row of Table 3.1. It grows in each copy, whatever the resident requests. Under this new rule, no information about resident diet is necessary for the one-step sign. The original threshold is not a general law of competition.

Each case begins at a focal share of 1/101 and ends with at most 2/102, within our illustrative rarity limit of 10% at each census. The changes (−1 or +1 birds per introduced bird over one step) are deterministic and hence are also their means. There is no sampling uncertainty in this invented update. In a program with unknown requests or uncertain acquisition rules, the sign could remain unresolved.

We have separated what the programmer supplies (stock, mapping from types to requests, feeding order and demographic rule), what is set at the start (resident composition and founder) and what follows (intake, remainder and living counts). We could compute a remainder before feeding; we cannot *observe* that remainder or actual intake until the relevant feeding event has occurred. A predictor given observed end-of-step values has different information from one making a forecast.

## 3.2 What if competitors share reproductive sites? {#sec-3-2}

In the bird example the resident gets its food before the founder gets a chance. Suppose instead we assign each reproductive site to one of the competing parents by a weighted lottery. No parent has first access. Will a measure of total competitive effort tell us how many sites the newcomer can win?

Mills et al. (2020, pp. 151–153, Eqs. 1–4) model a population in which parents compete to place offspring at sites of different environmental conditions. Every parent has the same integrated competitive weight (normalized to one) over the continuous range of possible conditions. Their weight curves are Gaussian-shaped on a periodic unit interval. A specialist concentrates its weight in a narrow band; a generalist spreads its weight widely. Equal area under these curves is not equal weight at every site, or even equal summed weight over the actual sites.

Follow one prospective offspring at a site with condition $x_a$. Each parent $j$ has weight $w_j(x_a)$ there. With global dispersal and positive total weight, the focal parent's probability of winning that eligible site (Eq. 1) is

$$
p_f(x_a)=\frac{w_f(x_a)}{\sum_j w_j(x_a)}.
$$

The focal weight is its share of all the competitive weight at that site, including its own. If the residents concentrate their weight elsewhere, this share may rise even though total integrated weight is unchanged. Conversely, a generalist losing weight at a particular condition need not benefit our newcomer much; other competitors may win instead.

In Fig. 4a (Mills et al., 2020, pp. 155–156), the same extreme specialist has a narrow peak against both generalists and a community assembled after 30,000 simulated generations, with some difference in peak height. In panel d the generalist gains chances at some conditions and loses them at others. The text and caption reverse the color assignments, so we cannot identify the curves by color. The sites sample conditions unevenly. The question for our founder is not how high its best peak is, but how many offspring it can expect across the sites actually offered.

### Count expected wins, not peaks

To make a matched test in this model, replace one resident with the same focal parent in each of two communities of 10,000 parents. Match that count, the focal strategy and starting share, the site sample, inheritance, immigration and other update rules, and the one-generation interval. This is a proposed calculation rather than the comparison reported in Fig. 4.

Suppose 20 new sites are assigned to independent immigrants. Call the remaining 9,980 eligible sites $\mathcal A$. At each such site the founder either wins one offspring retaining its trait or none (assuming faithful transmission). Summing the probabilities gives its expected offspring count, even if the wins are not independent. The old generation is replaced, so subtract the founder:

$$
\mathbb{E}[g]=\sum_{a\in\mathcal A}p_f(x_a)-1.
$$

More than one expected win means positive mean count growth, exactly one means zero. For example, if every parent has identical weight at each site, the probability is 1/10,000 at each. The expected gain is $9980/10000-1=-0.002$ individuals per founder (a count, not a rate); it is not zero. Independent immigrants are not the founder's descendants.

If immigrant sites have not yet been randomly assigned, we cannot use their eventual observed assignment as an input. With a uniformly random assignment of 20 sites, sum over all sites and multiply the expected wins by 9980/10000 before subtracting one. For $k$ focal founders, add the $k$ focal probabilities at each eligible site, subtract $k$ from the summed expected wins and divide by $k$. At most one parent wins each site, so the sum counts each offspring once.

For this one-generation forecast we need the focal weight and the total weight at each eligible site condition (or sufficient information to bound the sum relative to one), plus the founder loss rule. We need not keep every parent's identity once those aggregates are known. If we advance another generation, we must update competitors' weights as offspring and immigrants occupy sites. With overlapping generations we would also have to account for surviving founders, deaths and departures.

Choose an early census and rarity criterion in advance, for example one generation and at most 1% of the population at both censuses. The initial share is 1/10,000. Count other immigrants of the same type toward rarity but not toward the tracked descent count. An expected number of wins cannot guarantee that every outcome remains rare. Keep all outcomes, including zero wins, and report any exit from the rare regime. If such exits occur, the full mean is not purely a rare-growth result. The probability calculation is a conditional expectation given the stated inputs, not a set of simulated trials. Fig. 4 does not establish the two matched means or their signs.

## 3.3 What if food arrives continuously? {#sec-3-3}

Return to our food competition problem, but now imagine that new food arrives continuously and organisms grow while it arrives. How much food does the focal specialist obtain per unit of time?

Posfai et al. (2017, pp. 028103-1–028103-2, Eqs. 1–4) model cells in a well-mixed supply of nutrients. Each cell has a fixed enzyme budget to divide among resources. Think of enzymes as equipment for acquiring nutrients. A specialist puts its equipment into one resource; another type might split its equipment between two. This is a capacity to take up food, not a request for a stated amount or an amount already consumed.

Take the case of fixed strategies, equal enzyme costs and nutrient values, a common enzyme budget $E>0$ per cell and a common constant mortality rate $\delta>0$ (per unit time). Write $s_i$ for the input rate of nutrient $i$, $\alpha_{ji}$ for the effort allocated to it by one cell of type $j$, and $n_j$ for that type's abundance. Each cell's nonnegative efforts sum to $E$. The total effort on nutrient $i$ is

$$
D_i=\sum_j n_j\alpha_{ji}.
$$

Multiply each type's abundance by its per-cell effort on the resource and add them up.

Suppose nutrient concentrations adjust quickly enough that the supply of each nutrient balances its uptake, with no loss except uptake by the cells. In nutrient-equivalent growth units, each unit of effort on nutrient $i$ then takes up $s_i/D_i$ units per unit time. If twice as much equipment draws on the same incoming supply, the uptake per unit of equipment is halved. The uptake rate per cell of type $j$ on this nutrient is $\alpha_{ji}s_i/D_i$.

Introduce $k>0$ focal cells that devote their entire budget to nutrient $i$. If the residents' effort there is $U_i$, then initially $D_i=U_i+kE$; remember the founders' own equipment even when they are rare. With this balance, the focal net growth rate per cell is

$$
h_f=\frac{Es_i}{D_i}-\delta.
$$

Take the share of nutrient supply available to one focal cell and subtract the mortality rate. The sign of this instantaneous rate is positive exactly when $D_i<Es_i/\delta$ (equivalently $U_i<Es_i/\delta-kE$). Equality gives zero net rate, unlike equality at the bird request threshold. If the resident-effort bound is nonpositive, even zero resident effort cannot give positive growth. If the focal supply is zero, the rate is $-\delta$. A positive supplied nutrient and finite positive effort would give a positive rate at feasible balance if mortality were zero, but our threshold assumes positive mortality.

The division is only valid for a feasible fast resource balance: positive effort where we use the ratio, and an uptake rate attainable at a finite concentration. For the paper's normalized Monod uptake function, the ratio must be in $[0,1)$. Positive supply with no consumers admits no such lossless balance; a resource with neither supply nor effort may be omitted from uptake, not assigned a concentration by dividing zero by zero. Storage, degradation or slowly adjusting concentrations would require different equations or additional state. [§B.3](appendix-b-nutrient-forecast.md#sec-b-3) gives the balance derivation for a cell using any number of nutrients.

Compare the same rare specialist at equal resident abundance, founder count, budget, nutrient supplies and mortality. The total enzyme capacity across nutrients is identical. Even total abundance and total capacity can follow identical trajectories under these balances (see [§B.3](appendix-b-nutrient-forecast.md#sec-b-3)). But shifting effort away from the focal nutrient reduces its competition and can move the focal rate across zero if both states admit the balance. An obligate specialist (one that uses only one nutrient) needs just its nutrient's total effort for the instantaneous prediction; types using several nutrients need the relevant uptake contributions or a sufficient bound on their sum.

This is a prediction of the rate now, not of the change in living counts at a later census.

## 3.4 When do starting totals stop being enough? {#sec-3-4}

Suppose you know the focal rate is positive when cells are introduced. During the next interval, more competitors may grow on its nutrient, consuming part of the incoming supply. Even the focal descendants add to the total effort. Can you still predict the sign at the end?

For deterministic continuous growth, beginning at $n_f(0)=k>0$ with no further introduction or trait switching, the abundance changes according to $dn_f/dt=h_f(t)n_f$. The rate is the change per cell per unit time. For a common early interval $T>0$ with feasible fast balances throughout,

$$
g=\exp\left(\int_0^T h_f(t)\,dt\right)-1.
$$

The integral accumulates the net rate across the interval. If it is positive, the final abundance exceeds the starting abundance; if zero, the abundance is unchanged; if negative, the abundance has declined. A positive starting rate alone cannot decide that integral.

But we need not follow every cell. At fixed positive supply, if we know that the total effort $D_i(t)$ never exceeds a positive bound $B$ below $Es_i/\delta$, then the rate is at least $Es_i/B-\delta>0$ throughout. This proves positive growth over the interval. The integral or a sufficient bound on it is the information we need, not necessarily the entire trajectory.

Nor must all resource totals change whenever populations change. Take a focal cell that is the sole user of nutrient 1, with unit budget, supply and mortality both $1/2$ in the normalized model. It stays at abundance one: intake balances its losses. Let 199 residents use only nutrient 2, supplied at rate 90. The starting per-effort uptake rates, $1/2$ and $90/199$, are both feasible. The residents initially decline at $90-199/2$ cells per unit time, but none takes effort onto or off nutrient 1. Its total effort remains one. In this case the focal starting rate of zero continues to give the correct finite prediction while the balance holds.

### The same totals can hide different futures

[§§B.1–B.2](appendix-b-nutrient-forecast.md#sec-b-1) construct two starting states with identical total abundances, supplies, budgets and initial effort totals for every nutrient. In both, the focal specialist starts with zero net rate. Follow the competitors that divide their effort between the focal nutrient and a second nutrient.

- In state A, their second nutrient provides relatively high uptake per unit of effort. The competitors grow. They bring more effort to the focal nutrient, reducing the focal rate below zero.
- In state B, their second nutrient provides relatively low uptake per unit of effort. The competitors shrink. Their pressure on the focal nutrient falls, raising the focal rate above zero.

The two states give opposite finite count signs over a sufficiently short common interval, with feasible balances and the focal share at most 1%. The exact initial allocations and derivative calculation are in [Table B.1](appendix-b-nutrient-forecast.md#table-b-1) and [§B.2](appendix-b-nutrient-forecast.md#sec-b-2). The proof establishes such an interval, not an arbitrary later endpoint. The opening resource totals conceal which types hold the effort and how those types will change. Tracking type abundances and allocations can restore that information, or a bound might settle the decision more cheaply.

If starting states are random but each path is deterministic, average the changes after exponentiating each path's accumulated rate, not the rates before exponentiating. In a stochastic birth and death process, a founder may even leave no descendants; there may be no finite log-growth value for that outcome. Average the living count changes, including complete losses, as in [§1.1](01-enabled-spread.md#sec-1-1). Declare a common interval and rarity criterion before the comparison, retain all outcomes and report any exits from rarity.

Posfai et al. (2017, Fig. 3, p. 028103-3) compare different sets of metabolic strategies and the populations that coexist at equilibrium. Adding a strategy can change which other types coexist without adding a nutrient. That is not a matched rare introduction at fixed resident count, and eventual coexistence does not show that a rare type could grow early only after a resident change. Our thresholds and finite forecast are deductions from the published competition equations, not new runs of the authors' model.

## What this means in practice {#practical-meaning}

Suppose you are writing a program to test whether a resident change enabled a rare type to spread. Start with the simplest calculation licensed by the rules. [Table 3.2](#table-3-2) shows what extra information we need beyond the common inputs and what each calculation actually decides.

###### Table 3.2 — Information for the focal growth decision {#table-3-2}

| Rule | Information beyond common inputs | Decision |
| --- | --- | --- |
| Residents feed first | Focal-food requests or an equivalent known proxy | One-step count sign |
| Parents contest sites | Focal and aggregate weights at eligible site conditions; founder loss | Expected one-generation count sign |
| Continuous nutrient balance | Total effort on the focal nutrient, including the founder | Instantaneous specialist rate sign |
| Changing nutrient competition | Integrated net rate or a sufficient sign bound, using valid balances over the interval | Deterministic finite count sign |

*These are conditional calculations, not a ranking of biological accuracy. Food requests, site weights and enzyme capacity are different quantities; none is a measured intake or count. The site and nutrient models do not report the matched rare-founder test from Chapter 1.*

A single threshold on requests (or an equivalent type count) is enough in the first row. If we change the rules to site contests, we need weights at the sites actually encountered, or a bound on expected wins. If uptake is governed by fast nutrient balance, start with the relevant resource-specific effort. Trace how effort changes or prove a bound when we need the finite sign and the initial conditions alone do not decide it.

Remove the family-tree labels and keep each type's traits, site weights or enzyme allocations and the update rules. None of these predictions changes. In an open population we still need descent information to separate the founders' descendants from independent arrivals. Ancestry places the historical episode within an adaptive radiation; it need not be another variable in these competition rules.

Which calculation would we choose for Daphne Major? Evidence of resident depletion *before* visitors feed, plus a measured relation between acquisition and local counts, could justify a resource-specific availability calculation. Evidence that birds contest access directly would favor a calculation of their opportunities to acquire food at actual encounters instead of automatic resident priority. Changing crops and replenishment might require a time-dependent resource state. If visitors already obtained adequate adult food, the [settlement comparison in Table 2.2](02-daphne-major.md#table-2-2) suggests tracking readiness, departure and reproduction rather than refining feeding arithmetic.

We do not know the requests, time-resolved removals, visitor intake or the response rules needed to make those choices. Shared foods and observed diet shares alone cannot supply them. Nor does a correct conditional forecast tell us what would have happened without an earlier diet shift. If residents fed before the visitor arrived, the stock at arrival may already be an effect of their behavior. As [§1.4](01-enabled-spread.md#sec-1-4) shows, imposing equal arrival stock can erase that effect. To test that earlier change we must match the conditions before it acts and the external inputs thereafter, and separately link food access, acquisition and the demographic response to compare growth with and without the change.

If we wanted to build an evolutionary program, Table 3.1 would make a good first set of unit tests. We would then need to supply feeding and demographic rules for all individuals, inheritance, mutation and a repeated population update. At a saved state we could make matched copies, change the residents' resource use in one, introduce the same candidate type in both and track its early count. The test would tell us whether the change enables that candidate to spread under the specified conditions. We could repeat the comparison at other saved states without making the resident change or the appearance of the candidate an assumed outcome of evolution.

That is a way to investigate one possible ingredient of continuing innovation, not a demonstration of open-ended evolution. Even repeated spread among a fixed repertoire of feeding strategies could end in stable coexistence or a cycle. Nor does a successful test establish persistence, speciation or the cause of settlement on Daphne Major. The useful starting point is a competition rule whose consequences we can check, not another mechanism added in the hope that novelty will emerge.
