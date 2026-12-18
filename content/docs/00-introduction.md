---
title: "Introduction"
weight: 9
description: "Could a change in diet on one branch of an adaptive radiation have made it possible for a specialist on another to spread?"
---

*Could the second specialist have spread before the first evolved?*

The appeal of open-ended evolution is the prospect of writing a program in which new ways of making a living keep arising. Could the ways in which existing organisms live change which other ways of living are possible? We can start by asking whether that can happen even once.

Imagine a population of digital birds. Each day you scatter small and large seeds. The supply of each stays the same from one day to the next. The birds eat, reproduce and die. Their offspring inherit how well they handle each size of seed, with occasional changes.

The first birds are generalists. They eat both kinds of seed. Then a bird appears that cracks small seeds quickly but struggles with large ones. Its descendants become common. Many generations later, a different specialist appears. It thrives on large seeds.

You wrote the program. You know there have been large seeds on the ground since the first day.

How many could a newcomer have eaten while all those generalists were feeding?

## A simulation we can rewind {#rewind}

Go back to the first day and introduce a rare large-seed specialist among the generalists. If it can spread among them, perhaps the population was just waiting for that kind of bird to appear.

Now make a copy of the population and replace some generalists with an equal number of small-seed specialists. Introduce the same newcomer into both copies. Keep the supply of food and the total amount requested by the residents the same.

Does the newcomer increase in number on average only after the switch, or was growth possible without it? [Chapter 1](01-enabled-spread.md) establishes what we must compare. Even if more introductions fail than succeed, the occasional large gain can outweigh those losses.

The two introductions help us ask whether a diet shift can matter at all. To explain a transition much later in the population's history, we would need the comparison under the conditions at that later time.

## Where the biology comes in {#radiation}

We could run the same comparison with unrelated birds. If ordinary competition for food can explain the result, why study adaptive radiations?

In an adaptive radiation, descendants of a common ancestor give rise to many species that make a living in different ways. Pick two branches of that family tree. What evidence would show that a change in diet on one branch made it possible for a rare specialist on the other to spread?

The birds in our program are imaginary. With a real family tree, even a date for every split would leave us guessing. Did the two groups ever compete for the same supply of seeds? Did one group leave more large seeds for the other, or did the trees start producing more large seeds? Even if we knew how much food the second group found, we would still want to know how it would have fared without the change in diet.

Did the descendants simply take up opportunities that were there all along? Or did they change one another’s opportunities as they diverged? The program lets us spell out what would have to happen for the second explanation to work.

Suppose we want to predict growth before any bird feeds. Start with 100 generalists. Give them eight units of small-seed food and five units of large-seed food, with nothing left over from an earlier step. Each unit represents the same amount of food and can be divided. Each generalist requests 0.04 units of each size. A small-seed specialist requests 0.08 units of small-seed food and no large-seed food.

Introduce one large-seed specialist. The residents eat first, up to their requests, and the newcomer eats up to three units of large-seed food. If it eats three, the founder survives and produces one offspring of its type. Otherwise it dies without offspring. Count immediately after this step, before any resident demographic change. We have stipulated the residents’ requests, not a rule for their survival. The newcomer starts as one bird in 101 and even two focal birds in 102 are rare by the illustrative criterion of at most 10% of the living birds at each census.

The generalists request four units of each food, leaving one large-seed unit. The newcomer dies. Halve both resident requests and they leave three large-seed units. The newcomer now leaves two focal birds with just as many residents.

Instead, replace 50 generalists with 50 small-seed specialists. The residents request six small-seed units and two large-seed units: eight in total, as before. They leave three large-seed units instead of one. The same newcomer leaves two focal birds instead of none. A program given only resident count and total demand must give the same answer in both cases. One answer will be wrong.

Here we need only ask whether the residents request at most two large-seed units. We can calculate how much will remain from those requests. To measure the remainder directly, we would have to wait until the residents had eaten. Replace just 25 generalists instead of 50 and the residents request five small-seed units and three large-seed units. They leave two large-seed units. Access improves but the newcomer still falls short.

If we change the rules and let the newcomer feed first, it gets three large-seed units in both the original and the altered population. The diet shift is no longer needed for growth. This is a different feeding rule, not another outcome under the first rule.

We chose the feeding rule. To say that a diet shift enabled spread in a real population, we need evidence about what the specialist could have obtained without the shift at the time it occurred.

## Why did the visitors stay? {#daphne}

Large ground finches visited Daphne Major every dry season and already ate the hard seeds of *Tribulus*. Some resident medium ground finches could eat the same seeds. The two species belong to Darwin’s finch radiation.

Heavy rains began in November 1982. The first large ground finch egg of the study was recorded on December 15. The Grants propose that the visitors might have become ready to breed while still on the island, influenced by food and the activity of resident finches. The team missed the first rains.

The resident diet changed, but the records do not establish how many large seeds residents left for the visitors before nesting. Five visitors bred and raised 17 fledglings that season. Later recruitment from one pair establishes local reproduction, not positive mean growth across all groups of visitors.

[Appendix A — What the Daphne Major Evidence Establishes](appendix-a-daphne-evidence.md) separates ancestry, food use, settlement and recruitment. The evidence leaves open whether a change in the resident diet enabled spread. Our digital birds assume an order of feeding and a relationship between food and reproduction that the field records do not establish.

## Who loses a chance to reproduce? {#site-competition}

Can a generalist lose its advantage even if a particular specialist gains nothing? Imagine that competition gets tougher at sites where the generalist can reproduce but the specialist hardly ever does. The generalist stands to lose more there.

Mills et al. (2020, pp. 151–152, Eqs. 1–2) give us a way to check. In their model, parents compete to put offspring on sites. At each site open to offspring, divide a parent’s competitive weight there by the sum of all parents’ weights there. That gives the chance that this parent supplies the offspring. Each parent has the same total weight across the full range of conditions. A specialist concentrates it in a narrow band. How many sites fall in that band matters.

The authors tried the same hypothetical extreme specialist against two sets of competitors, all generalists and the community after 30,000 simulated generations. Its chances stayed concentrated near the same preferred conditions, with some difference at the peak. For a generalist, chances fell at some sites and rose at others (Mills et al., 2020, Fig. 4a and 4d, pp. 155–156). We can’t tell who gained overall by comparing peaks.

For one founder whose offspring inherit its strategy, we can work out the expected change over one generation. Sum its chances over the 9,980 sites open to offspring. Immigrants take the other 20. Subtract one because the founder itself is gone. To follow another generation, we’d have to count which descendants won sites and who now competes with them. On Daphne, a parent could survive to breed again.

## How much competition does one resource face? {#resource-effort}

We may need even less information than a list of competitors and their diets. Posfai et al. (2017, pp. 028103-1–028103-2, Eqs. 1–4) model cells sharing a continuous supply of nutrients. Each cell has a fixed budget of enzymes to allocate among nutrients. The enzymes determine the cell's capacity to take up a nutrient, not how much of it the cell requests or actually consumes.

Suppose nutrients have equal costs and values, mix uniformly, adjust much faster than populations grow and suffer no loss except uptake. For nutrient $i$, let $s_i$ be the supply rate and $D_i$ the combined enzyme allocation to it across all cells, including the newcomer. The model gives a per-enzyme uptake rate of $s_i/D_i$ when the denominator is positive and the nutrient can reach that balance.

Now introduce a cell type that allocates its entire budget $E>0$ to nutrient $i$. From Eq. 4 we can derive its net growth rate per cell, with constant death rate $\delta>0$:

$$
h_i=\frac{Es_i}{D_i}-\delta.
$$

Its numbers increase at that instant exactly when $D_i<Es_i/\delta$. With $k$ introduced cells, subtract their own contribution $kE$ from this threshold to get the bound on resident allocation. If the resident allocations straddle that bound, the sign can change even at equal resident counts and equal total enzyme budgets. In this model a single resource-specific total suffices for that prediction. For a cell that draws growth from several nutrients, we generally need more.

Unlike the site contests in Mills et al. (2020), this model relates uptake to a continuous supply of each nutrient separately. Posfai et al. (2017, Fig. 3, p. 028103-3) show that adding a metabolic strategy can change whether other types coexist at equilibrium. Our threshold is a deduction from their growth equation, not a reported test of a rare founder at matched resident counts.

Other cell types can grow or decline while $D_i$ stays constant. For example, if the newcomer alone uses nutrient $i$ and its uptake exactly balances deaths at constant supply, its numbers and $D_i$ stay fixed.

In this deterministic model, the ratio of final to initial numbers is the exponential of the integral of $h_i$ over the interval. Even identical starting allocations to every nutrient can give opposite signs for that integral if the cells sharing nutrient $i$ grow in one copy and decline in the other. A bound can settle the sign. At constant supply, if we can show that $D_i$ stays below $Es_i/\delta$ throughout the interval, the newcomer grows. For repeated introductions with variable outcomes we still have to average the net changes, including complete losses.

To carry the threshold over to birds, we would need a rule that relates capacity to food requests, supply and actual intake, and intake to surviving birds and offspring. Stored food, delayed feeding, unequal energy requirements and departures could all change that rule.

## How far can two seed sizes take us? {#next-niche}

We supplied both seed sizes and the rules that let birds differ in how they feed. Introducing the newcomer skips the problem of how its trait arose. An early increase tells us little about whether its descendants will persist. Two diets alone give us no way to decide whether two species have formed.

Even if the first specialist makes room for the second, the story could end there.
