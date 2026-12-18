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

Go back to the first day and put a few large-seed specialists among the generalists. Suppose we replay those first few days many times and find that, on average, their numbers grow. What took so long in the original population? Perhaps we were waiting for a bird that could live on large seeds alone.

Now suppose the average change is negative when we introduce the birds on day one and positive when we introduce them much later. Did the small-seed specialists make the difference? There might simply be fewer birds to feed.

We can ask a sharper question. Make two copies of the original population. In one copy, replace some generalists with an equal number of small-seed specialists. Leave everything else alone, including the seeds on the ground and the daily supply of each size. Add the same few large-seed specialists to both copies.

What do we mean by *spread*? A group can gain a larger share of a shrinking population even as it loses members. We want to know whether its numbers grow on average while it is rare.

Replay the same short interval in each copy. Count the surviving founders and their living descendants that share the trait. Subtract the number of founders, then divide by that same number. We say the type spreads if this change per founder is positive on average across all replays, including those with no survivors.

How often does the count increase? The mean alone can’t tell us.

Start with one founder in a population where even six birds of its type would be rare. Suppose five equally likely replays end with 6, 0, 0, 0 and 0 birds of that type. One gain of five outweighs four losses of one. The mean change is +0.2 birds per founder even though most introductions fail.

Now suppose the five equally likely replays end with 2, 2, 0, 0 and 0. Across the five replays we gain two birds and lose three. The mean change is −0.2 birds per founder, yet the chance of an increase has doubled from one in five to two in five.

If the mean is positive in both copies, the newcomers can spread among the generalists even if the swap helps them grow faster. For the swap to have enabled spread here, the mean would have to be zero or negative without it and positive with it.

Even with a zero or negative mean on day one, individual introductions may succeed. To ask whether the specialist needed the shift to spread later, we have to compare the same specialist with and without the shift under the conditions it faced then.

Perhaps the replacements simply want less of everything. In our program, demand is how much food the birds request. Intake is how much they eat. If only five large seeds are available, birds that request six and birds that request nine can both eat five. What happens if we keep total demand fixed and shift some of it to small seeds?

## Where the biology comes in {#radiation}

We could run the same comparison with unrelated birds. If ordinary competition for food can explain the result, why study adaptive radiations?

In an adaptive radiation, descendants of a common ancestor give rise to many species that make a living in different ways. Pick two branches of that family tree. What evidence would show that a change in diet on one branch made it possible for a rare specialist on the other to spread?

The birds in our program are imaginary. With a real family tree, even a date for every split would leave us guessing. Did the two groups ever compete for the same supply of seeds? Did one group leave more large seeds for the other, or did the trees start producing more large seeds? Even if we knew how much food the second group found, we would still want to know how it would have fared without the change in diet.

Did the descendants simply take up opportunities that were there all along? Or did they change one another’s opportunities as they diverged? The program lets us spell out what would have to happen for the second explanation to work.

Suppose we want to predict growth before any bird feeds. Give the same number of residents eight small seeds and five large ones, all worth the same amount of food. The residents eat first. One rare newcomer then eats up to three large seeds. In this one step, it leaves two living birds of its type if it eats three seeds and none otherwise.

If the residents request four small seeds and four large ones, they leave just one large seed. Halve both requests and they leave three. The newcomer’s type now increases with just as many mouths to feed.

Now try six small seeds and two large ones. The residents request eight seeds in all, just as they did in the first case. Yet they leave three large seeds instead of one. A program given only the resident count and total demand must give the same answer in both cases. One answer will be wrong.

Here we need only ask whether the residents request at most two large seeds. We can calculate how many will remain from those requests. To measure the remainder directly, we would have to wait until the residents had eaten. And if they request five small seeds and three large ones, they leave two large seeds. That improves on one, but the newcomer still falls short.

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
