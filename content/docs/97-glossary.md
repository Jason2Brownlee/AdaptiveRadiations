---
title: "Glossary and notation"
weight: 970
description: "Definitions and notation used in the comparisons of rare-type growth."
---

**Adaptive radiation.** The diversification of descendants of common ancestors into species with different ecological ways of life. A shared diet or a change in local abundance does not establish speciation.

**Ancestry.** Relationship through descent, distinct from similarity in diet or competition for the same food.

**Competitive weight.** A nonnegative weight at a site in the site-contest model. Dividing a parent’s weight there by the total weight of all competing parents gives its win probability. Equal integrated weight across conditions does not imply equal weight at realized sites.

**Demand.** The amount of food requested, expressed in common food units when summing across resources. It need not equal what is eaten.

**Enabling change.** A change that makes the difference between nonpositive and positive mean early net change in a specified matched comparison, with evidence linking the proposed cause to that difference. Matching a consequence of an earlier change can restrict the comparison to a narrower effect. [§1.4](01-enabled-spread.md#sec-1-4) distinguishes a candidate enabling effect from other outcomes.

**Effort (enzyme capacity).** The allocation of a cell’s enzyme budget to nutrient uptake. Summing this capacity across the cells using a nutrient gives its aggregate effort, not their actual uptake or demand.

**Fast resource balance.** The approximation that concentrations adjust much faster than populations. In a lossless well-mixed nutrient model with feasible uptake, supply equals aggregate uptake at each resource. See [§3.3](03-predicting-growth.md#sec-3-3).

**Focal founder.** An individual of the type introduced at the beginning of the focal count interval, which may follow the resident intervention. The focal count includes living founders and their living descendants retaining the trait in the population under study, not independent arrivals.

**Food unit.** In the digital bird example, a divisible seed equivalent of the same food value across the two food categories.

**Intake.** Food actually eaten, as distinct from a request for food, food remaining or a capacity to obtain food.

**Local breeding.** Production of young on the island or in the population under study. A breeding record need not account for all living members of that population.

**Local loss.** The absence from the local focal count of an individual known to have died, departed or otherwise ceased to qualify. Departure while still alive is not death; uncertain fate is not confirmed loss.

**Local recruitment.** Here, locally born young subsequently joining the breeding population. This is distinct from independent immigration and from a census of living focal birds.

**Net per-capita growth rate.** The instantaneous continuous change in abundance divided by abundance, with units of inverse time. Its sign alone need not determine finite count change; see [§3.4](03-predicting-growth.md#sec-3-4).

**Open-ended evolution.** Here, the motivating prospect of continued emergence of new ways of making a living. We test only whether one resident change can enable an already specified type to spread; we supply neither a criterion nor evidence for sustained novelty.

**Rare.** A type present at a small share of the living population, according to a criterion specified before the comparison. At most 10% at each defined census is the criterion for the invented bird examples, not a general biological threshold.

**Remainder.** Food left after consumption. It can be calculated before feeding when the stocks, requests and acquisition rules are known, but measured only after feeding.

**Resident.** An organism already in the population before the focal founders are introduced.

**Resource opportunity.** Here, a specified existing resource or interaction that may permit a particular focal type to increase under stated conditions. A change in that access is not a new resource, a general ecological niche definition or evidence of persistence.

**Resource overlap.** The ability of different types to use the same resource. It permits competition for limited supplies but does not by itself establish a shortage or its demographic effect.

**Specialist.** A type whose use or performance is concentrated on some resources or conditions. In the digital birds and the obligate nutrient example the focal type uses only one category by stipulation; the finches’ observed diets are not exclusive.

**Species and type.** Biological species names identify the studied finches; their shared ancestry is separate from evidence of a diet shift. Computational types label stipulated feeding or reproductive strategies, not species defined by descent or reproductive isolation.

**Speciation.** Formation of distinct species. A dietary difference, establishment in a new locality or an early increase in numbers is not sufficient evidence of speciation.

**Spread.** Positive mean early net change in living focal numbers per introduced founder over the specified common interval while rare. Include every attempt; do not confuse growth in absolute numbers with a larger population share, a chance of increase or persistence. See [§1.1](01-enabled-spread.md#sec-1-1).

## Notation

- $k$: number of introduced focal founders.
- $F(t)$: living focal count in the study population at census time $t$.
- $T$: specified common end census time, measured from introduction.
- $g=(F(T)-k)/k$: net count change per introduced founder over that interval.

### Bird feeding and site contests

- $N_G$: number of generalist residents in the fixed-request bird example.
- $Q_l$: total resident requests for large-seed food in food units.
- $R_l$: large-seed food remaining after residents feed, in food units.
- $A_l$: focal intake of large-seed food, in food units.
- $x_a$: condition at site $a$; $w_j(x_a)$: parent $j$'s competitive weight there.
- $p_f(x_a)$: focal parent's win probability at an eligible site; $\mathcal A$: set of eligible offspring sites.

### Continuous nutrient competition

- $n_j$: abundance of cell type $j$; $E$: common per-cell enzyme budget.
- $s_i$: supply rate of nutrient $i$; $c_i$: its concentration; $r_i(c_i)$: uptake rate per unit effort.
- $\alpha_{ji}$: per-cell enzyme allocation of type $j$ to nutrient $i$.
- $D_i=\sum_j n_j\alpha_{ji}$: aggregate effort on nutrient $i$, including the focal type; $U_i$: resident effort on that nutrient.
- $\delta$: mortality rate; $h_j$: net per-capita growth rate of type $j$ (inverse time).
