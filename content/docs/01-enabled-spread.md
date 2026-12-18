---
title: "Chapter 1: What would show that a resident change enabled spread?"
weight: 10
description: "Use matched introductions and early net change to distinguish an enabling diet shift from one that merely helps."
---

*How would we know whether a rare specialist needed a change in its competitors' diets to spread?*

Introduce the same specialist into two otherwise comparable populations, one with the change and one without. If its numbers grow on average only in the altered population, we have a candidate enabling effect. If they grow on average in both, the change was unnecessary for growth from that starting state. To explain the effect by competition for food, we also need to establish what the newcomer could obtain in each case.

## 1.1 What we count {#sec-1-1}

We want to know whether existing organisms can change which other ways of living are possible. This is a small part of the question of open-ended evolution. Rather than wait for a new trait to arise, we introduce an organism that already has it. Can its type increase in number while still rare?

Call the organisms already present the residents, and the introduced organisms the focal founders. By spread we mean positive mean early net change in the number of living focal founders and their living descendants retaining the focal trait, per introduced founder. We count members in the population under study, not independent arrivals of the same type.

Let $k>0$ be the number of founders and $F(t)$ the living focal count at census time $t$. Start the clock just after introduction so that $F(0)=k$. At a specified early census time $T$, the net change per founder is

$$
g = \frac{F(T)-k}{k}.
$$

This is a count change per introduced bird over the whole interval, not a rate per day. For a group introduction, count each qualifying bird once in that group, even if descended from several of its founders. Define the group and focal trait before introduction. We hold founder count and composition matched; if we compare several group sizes or kinds of founder, specify their common sampling law or compare like groups separately. A lost founder contributes no living founder at the end. Its living descendants can still contribute. A complete loss gives $g=-1$. In a local study, a bird that leaves the study population and remains away at the census is a local loss, which does not imply death. A bird whose fate is unknown is not a confirmed loss.

A rising share need not mean spread. If two focal birds among 100 become one among 20, the share rises from 2% to 5% but the focal count falls.

For repeated introductions we use the mean of $g$ over all attempts, with the same starting founder count and matched introduction conditions. Individual birds within one group need not have independent fates; the attempt, not each subsequent breeder, is the unit of comparison. The quantity of interest is the expected change under those conditions, not the result of the most successful attempt. A deterministic outcome is also its own mean.

Choose the early interval and a criterion for rarity of the focal type before observing the outcomes. If other individuals of the same type arrive, they may affect its rarity even though they do not enter the tracked founders’ count. A short common interval should keep the focal type rare, where possible. Include complete losses and rapid increases rather than discarding either. If some attempts leave the rare regime, report that departure and the full common-interval result. We cannot then interpret the whole comparison as growth while rare. A shorter common interval chosen in advance for another comparison could address that problem.

## 1.2 Why count every attempt? {#sec-1-2}

The mean net change does not tell us how likely a gain is.

Consider two invented one-step outcome distributions, each starting with one focal founder and 100 residents held fixed through the end census. For this example, rare means at most 10% of the living birds at each census. Even six focal birds would be only six in 106, so none of the possible outcomes leaves the rare regime.

In the first distribution the five equally likely final counts are 6, 0, 0, 0 and 0. The mean change per founder is $(5-4)/5=+0.2$ birds. There is only a one-in-five chance of increasing.

In the second distribution the five equally likely final counts are 2, 2, 0, 0 and 0. The mean change is $(2-3)/5=-0.2$ birds. The chance of an increase has doubled to two in five even though the mean has become negative.

These are stipulated probability distributions, not five observed replays or outcomes of the feeding rules below. In the first, the occasional large gain outweighs the frequent losses. In the second, gains are more frequent but too small to outweigh the losses. Neither the fraction of successful introductions nor the size of the largest gain answers our question by itself.

## 1.3 Compare two starting populations {#sec-1-3}

Suppose we have 100 digital birds, all generalists that eat both small and large seeds. Save this population. In a copy, replace 50 generalists with 50 small-seed specialists. Then introduce one identical large-seed specialist into each population.

[Table 1.1](#table-1-1) shows what we match. A food unit is a divisible seed equivalent of the same food value in either category. We begin with no food left over and supply eight small-seed units and five large-seed units in each population. No further food arrives during the step.

###### Table 1.1 — The two matched introductions {#table-1-1}

| Starting quantity | Original | Altered |
| --- | ---: | ---: |
| Generalists | 100 | 50 |
| Small-seed specialists | 0 | 50 |
| Large-seed founders | 1 | 1 |
| Founder share | 1/101 | 1/101 |
| Total resident requests (food units) | 8 | 8 |

*Invented populations. Only the resident composition differs: the generalists request 0.04 food units of each size per bird, and the small-seed specialists request 0.08 small-seed units only.*

Adding rather than replacing residents would change their count and the founder's starting share. A replacement alone need not match total demand, however. Demand here is food requested, not food actually eaten. If five large-seed units are available, requests for six and nine units can both produce an intake of five units.

Keep the acquisition and demographic rules unchanged as well. In this example the residents feed first, up to their requests from each food stock, with no substitution. The newcomer can then take up to three large-seed units. If it eats three, it survives and produces one offspring of its type; otherwise it dies without offspring. The residents remain fixed until after the end census. No other arrivals, departures or changes of trait occur.

Under these stipulated rules, the original residents leave one large-seed unit and the altered residents leave three. The final focal counts are zero and two, giving mean changes of −1 and +1 per founder. Both remain within the illustrative rarity criterion of at most 10% at each census. We obtain this result from the chosen rules, not from a measured evolutionary run.

The comparison tests redistribution at equal total demand, not simply a fall in demand. [§3.1](03-predicting-growth.md#sec-3-1) works out the feeding trace, a reduction in total demand, a smaller diet shift and an alternative feeding order. These controls distinguish improved access from growth and isolate why the primary comparison changes the sign.

## 1.4 Which signs settle the comparison? {#sec-1-4}

Compare the mean change in the original population with that in the altered population. [Table 1.2](#table-1-2) distinguishes a change in the direction of growth from a change in its magnitude.

###### Table 1.2 — Interpretation of established mean changes {#table-1-2}

| Original | Altered | Interpretation at this starting state |
| --- | --- | --- |
| Zero or negative | Positive | Candidate enabling effect |
| Positive | Positive | Change unnecessary for spread |
| Positive | Zero or negative | Change prevents positive mean growth |
| Zero or negative | Zero or negative | Neither permits spread |

In the second row, even a much larger positive mean in the altered copy does not show that the diet change enabled spread. The original copy meets the growth criterion without it. In the first row, individual introductions may still increase in the original population. The claim concerns the mean, not the impossibility of any individual success.

With variable outcomes, we need estimates of the two means and their uncertainty. A positive estimate with an uncertainty interval that includes zero does not establish a positive mean. To establish the candidate reversal, we need defensible evidence that the original mean is at most zero and the altered mean is above zero. A difference between the means alone cannot do this. Leave any required sign unresolved when the evidence cannot settle it. If we already establish positive mean growth without the change, necessity at that state is defeated even if the altered mean is uncertain.

The first row still leaves a question of mechanism. To attribute an enabling effect to changed access to food, establish that the allocation change alters what the newcomer can obtain and that this difference accounts for the demographic response. In the digital example that link follows from the feeding and survival rules. A real population may have different feeding orders, more food supplied from outside, or different breeding opportunities. We cannot assume those mechanisms away.

There is also a question of time. Suppose that by the day the specialists appear, we supply six small-seed units and seven large-seed units instead of eight and five. The total supply is still 13 units, the food categories are unchanged, and total resident requests are still eight units. At this later date, the original 100 generalists would leave three large-seed units, and the population with 50 replacements would leave five. The same founder eats three in either population, giving a net change of +1 in both. Comparing the original population on day one with the altered population later would still give −1 and +1, but the shift was unnecessary at the later date.

We can get the same result at the original supply by reducing the resident count to 50 generalists, with 25 replacements in the altered copy. The generalists alone now request only two large-seed units, leaving enough for the founder. Halving demand per resident at the original count also permits growth without a shift. These are different starting conditions, not counterexamples to the matched result with 100 residents and eight units requested. Merely delaying introduction, without changing any relevant state or rule, changes nothing in this one-step model.

At the later stock of seven large units, the founder can obtain three provided residents request at most four instead of two; the predictive threshold changes with the supplied stock. The largest end share across these density, demand and supply comparisons is 2/52, still below 10%. These are matched comparisons of separately specified states, not a trajectory of the population.

All these comparisons use a fixed set of food categories. A change in the accessibility of food already supplied is not the creation of another resource. The relevant comparison is the same rare type facing the conditions at the proposed transition, with and without the resident change. Without it, an observed increase after the change does not establish that growth required the change.

## What this means in practice {#practical-meaning}

When testing a possible new way of making a living, construct the two starting populations explicitly. Record the inputs and the requests before feeding, then the intake and living focal counts. The same total demand can hide a change in the food available to the newcomer. Whether it matters depends on what that food lets the newcomer do.

Look first for the nonpositive-to-positive change in mean net numbers. Growth in both copies defeats necessity there; insufficient evidence for the original mean leaves the proposed enabling effect open. In the natural case we also need records of actual food removal, acquisition and local demographic outcomes. [Chapter 2](02-daphne-major.md) shows why breeding records from Daphne Major are not enough to make that comparison.

We have bypassed the origin of the specialist by introducing it. An early gain does not establish persistence, the formation of a species or the emergence of further opportunities. It is one possible transition, not continuing innovation.
