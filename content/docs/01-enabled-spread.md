---
title: "Chapter 1: What would show that a resident change enabled spread?"
weight: 10
description: "Use matched introductions and early net change to distinguish an enabling diet shift from one that merely helps."
---

*How would we know whether a rare specialist needed a change in its competitors' diets to spread?*

Introduce the same specialist into two comparable populations, one with the change and one without. If its numbers grow on average only after the change, the change may have enabled spread. If the specialist grows in both, it did not need the change to spread under those conditions. To explain the difference by food competition, we also need to establish how much food the newcomer can obtain and what that allows it to do.

Why does this matter? In an adaptive radiation, descendants of a common ancestor diversify into species that make a living in different ways. We are interested in whether those ways of living can change one another's opportunities. On the Galápagos island of Daphne Major, visiting large ground finches had long eaten hard seeds that some resident medium ground finches could also eat. In 1982–83 some visitors stayed and bred. Did a change in the residents' use of food help make that possible, or could the visitors already have spread? [Chapter 2](02-daphne-major.md) investigates the evidence.

For a programmer interested in open-ended evolution, in which new traits and ways of living keep arising, this is an intriguing possibility. A new way of making a living might change which other types can increase in number. The mere appearance of a heritable trait does not tell us whether it can spread: its bearers could disappear without leaving descendants. If a change in competitors turns average loss into average gain, we have identified one way the population could change the prospects of a new type. We have not yet explained the appearance of the trait, speciation or continuing innovation.

Let's isolate that idea in a tiny model inspired by the finches' shared food. We will keep the same food supply and number of resident birds in two copies of a digital population but change which seeds half of the residents eat. We introduce one large-seed specialist in each. Under the rules we choose, one copy ends with no birds of the introduced type and the other with two. These are invented results, not estimates for Daphne Major. We want to know what makes the difference, and whether we need to represent that difference in a program. First we need a count that would also work when the outcome is not certain.

## 1.1 What would count as spread? {#sec-1-1}

Save a population of digital birds. Introduce a single bird that uses large seeds and let the program advance one step.

Suppose the bird survives and has one offspring that feeds in the same way. We now have two birds of its type where we had one. If instead it dies without offspring, we have none. These are gains and losses of living birds, not changes in the number of births alone.

Call the birds already present the residents and the introduced birds the focal founders. Before we run the test, identify the founders and the trait we want to track. After the same short interval in each attempt, count living founders and their living descendants that retain the focal trait. An independent arrival of that type does not count toward the growth of the introduced group. If we introduce several founders together, count each qualifying descendant once, even if it has several of those founders among its ancestors.

Let $k>0$ be the number of introduced founders, and let $F(t)$ be our living focal count at census time $t$. We start counting just after introduction, with $F(0)=k$, and end at a specified time $T$. The net change per founder is

$$
g = \frac{F(T)-k}{k}.
$$

Subtract the starting count from the ending count and divide by the starting count. This is the gain or loss in birds per introduced bird over the whole interval, not a daily rate. In our one-bird example the two outcomes give +1 and −1. Complete loss always gives −1.

We are counting birds within the study population. If a bird leaves and is still away at the end census, that is a local loss, not necessarily a death. Its living local descendants may still contribute to the count. In a field study, not seeing a bird again does not establish that it has left or died.

Nor should we mistake a larger share for more birds. If two focal birds among 100 become one among 20, their share rises from 2% to 5%. They have nevertheless lost half their number.

By **spread** we mean a positive mean net change per founder over the specified early interval while the focal type is rare. If the outcome varies between attempts, average the net changes over all attempts. Match the size and composition of the introduced groups, or specify a common sampling law for them. The group introduction is the attempt; its members may have correlated fates. A deterministic outcome, like those in the feeding example below, is its own mean.

Why specify an early interval? We want to learn how a rare type does among the residents, before its own abundance substantially changes the comparison. For our digital examples, define rare as at most 10% of the living population at each census. This is an illustrative limit, not a general ecological threshold. Other arrivals of the same type count toward its share even though they do not count toward the growth of the tracked founders.

Choose the rarity criterion and the common interval before observing any results. Keep all introductions, including complete losses and unexpectedly large gains. If an attempt leaves the rare regime, report that fact along with the full common-interval result; we cannot interpret the whole comparison as growth while rare. We can choose a shorter common interval in advance for a new test, not trim the successful attempts after the fact.

## 1.2 Would you rather win more often? {#sec-1-2}

Suppose you want to compare the growth prospects of two introductions. In one setting the newcomer usually disappears, but occasionally has several young. In another it reproduces more often but leaves fewer young when successful.

Counting successes would favor the second setting. Is that the answer to our question?

Consider two invented one-step probability distributions, each starting with one founder among 100 residents. In each distribution there are five equally likely outcomes:

- **First setting:** Final focal counts of 6, 0, 0, 0 and 0. One outcome gains five birds; four lose one each. The mean net change is $(5-4)/5=+0.2$ birds per founder. Only one in five outcomes gives a gain.
- **Second setting:** Final focal counts of 2, 2, 0, 0 and 0. Two outcomes gain one bird each; three lose one. The mean net change is $(2-3)/5=-0.2$ birds per founder. Two in five outcomes give a gain.

[Figure 1.1](#f02) puts the two distributions on the same count scale. Count the marks to the right of the starting count, then look at how far those gains extend.

###### Figure 1.1 — More frequent increases, but a lower mean {#f02}

![Four outcomes at zero and one at six in the first setting; three at zero and two at two in the second. Both start at one. Mean net changes are +0.2 and −0.2, while chances of increase are 1/5 and 2/5.](/figures/f02_mean_outcomes.svg)

*Stipulated probability laws, not sampled trials. Each mark represents one equally likely outcome, not one bird. Squares show losses; diamonds show increases. Horizontal position gives the final living focal count.*

The chance of an increase doubles, from 20% to 40%, yet the mean changes from positive to negative. In the first setting, the occasional large gain outweighs the frequent losses. In the second, smaller gains do not make up for the losses.

The 100 residents remain fixed through the end census. Even the outcome with six focal birds has a share of just 6/106, below 10%. Neither distribution leaves the specified rare regime.

These are stipulated probability laws, not five observed replays or results of our feeding rules. They show why we should not discard failures, count only successful breeders or substitute the probability of increase for the mean change. Each is a different statistic.

## 1.3 Change the residents, not the newcomer {#sec-1-3}

Let's give our newcomer a specific problem. It can use large seeds only, but the generalists already eat them.

Start with 100 generalists. Make a copy and replace 50 generalists with 50 small-seed specialists, one for one. Then introduce an identical large-seed specialist into each copy.

Both populations start with no food left over. Supply eight small-seed units and five large-seed units to each before feeding. Our food units are divisible seed equivalents of equal food value, so the two types of food can be compared in common units. No more food arrives during the step.

Program each generalist to request 0.04 units of each food. A small-seed specialist requests 0.08 units of small food and none of large food. Notice the consequence in [Table 1.1](#table-1-1): every resident requests the same total amount, but half of the residents in the altered copy now ask for small food alone.

###### Table 1.1 — The two matched introductions {#table-1-1}

| Starting quantity | Original | Altered |
| --- | ---: | ---: |
| Generalists | 100 | 50 |
| Small-seed specialists | 0 | 50 |
| Large-seed founders | 1 | 1 |
| Founder share | 1/101 | 1/101 |
| Supplied small food (units) | 8 | 8 |
| Supplied large food (units) | 5 | 5 |
| Total resident requests (units) | 8 | 8 |

*Invented populations. The resident composition differs; total resident demand and stock supplied before feeding are fixed.*

If we had added the 50 small-seed specialists rather than replacing generalists, we would have changed the resident count, the number of competitors and the newcomer's starting share. Replacing them avoids that confound. Matching total requests is a separate control: we want to see the effect of changing which food the residents ask for, not how much they ask for in total.

Demand means the amount requested, not the amount actually eaten. For example, if only five large-seed units are available, residents requesting six or nine units may both consume five. The same realized intake can conceal quite different demand.

### Follow the newcomer

Let the residents feed first, taking up to their combined requests from each stock. If a food runs out, they cannot substitute the other. The newcomer then takes up to three large-seed units from what is left. If it gets all three, it survives and produces one offspring of its type. If not, it dies without offspring. Hold the 100 residents fixed until the end census; no further arrivals, departures or trait changes occur.

Watch the newcomer in each copy.

- Among 100 generalists, four of the five large units have been eaten. The newcomer finds one unit, too little under our rule. It dies. The final focal count is zero: a net change of −1.
- Among 50 generalists and 50 small-seed specialists, only two large units have been eaten. The other half of the residents have redirected their requests toward small food. Three large units remain. The newcomer eats them, survives and leaves an offspring. The final focal count is two: a net change of +1.

Read the two outcomes as count traces: one founder becomes zero in the original copy and one becomes two in the altered copy. In both, the 100 residents stay fixed. [Figure 3.1](03-predicting-growth.md#f04) shows the two feeding steps side by side, from the information the programmer has at the start to the counts at the end.

The largest end share is 2/102, below the 10% rarity limit. The result is exact under the programmed rules. We have not simulated how the feeding types evolve or estimated any real bird's food requirements.

The useful thing about the two copies is that the food itself has not changed. The small-seed specialists have not made large seeds. Their feeding behavior has changed what the newcomer can obtain from the same supplied stock. Under our rules that changes its prospects from loss to growth.

### Could we get the same result without specialization?

Yes. Keep all 100 generalists but halve each component of their request. They now ask for four food units in total rather than eight and leave three large units for the founder. It grows without any replacement. This is a reduction in demand rather than a change in its distribution at equal total demand.

More food left for the newcomer is not always enough either. Replacing just 25 generalists leaves two large units; it still dies. And if we change the feeding order to let the founder feed first, it can get three units in both original and altered populations. In that case the resident diet shift is unnecessary.

These are separate controls. [§3.1](03-predicting-growth.md#sec-3-1) works out the complete feeding trace and shows how to predict the result before any bird eats. In our matched allocation-only comparison we fix the resident count, stock supplied before feeding, external inputs, total requests, starting founder share, other rules and observation window. Actual intake and the remaining food are outcomes that can differ.

## 1.4 Did the change enable growth or just help? {#sec-1-4}

Now imagine we run another program in which the new specialist sometimes dies and sometimes reproduces. We do not need both copies to produce the same outcome on every attempt. We want to know which side of zero their mean changes lie on.

[Table 1.2](#table-1-2) shows the four possibilities once those signs are established.

###### Table 1.2 — Interpretation of established mean changes {#table-1-2}

| Original | Altered | Interpretation under this comparison |
| --- | --- | --- |
| Zero or negative | Positive | Candidate enabling effect |
| Positive | Positive | Change unnecessary for spread |
| Positive | Zero or negative | Change prevents positive mean growth |
| Zero or negative | Zero or negative | Neither permits spread |

The first row is what we found in the matched digital birds. The last two rows do not support an enabling effect. The second row is particularly useful: even if the new specialist grows far faster after replacement, it could already spread without it under those conditions. We have not shown that the replacement was necessary.

This is a statement about means. Even when the original mean is negative, some individual introductions might increase. With uncertain estimates, we need evidence that the original mean is at most zero and the altered mean is above zero to establish the candidate reversal. For example, a defensible uncertainty interval wholly above zero establishes positive growth; one with an upper bound at most zero supports nonpositive growth. An interval extending to both sides of zero leaves the sign open. A difference between estimates alone cannot settle both signs, and failing to detect growth is not evidence of no growth. Leave any required sign unresolved when the evidence cannot establish it. If positive mean growth without the change is established, necessity for that comparison is defeated even if the altered mean is uncertain.

The reversal alone also does not establish why growth changed. To attribute it to food competition, we need evidence that the resident allocation changes the newcomer's acquisition and that this accounts for its demographic response. In the digital birds we supplied that link ourselves. In nature, we must investigate it.

### What if the specialist appears much later?

Imagine that we found the original population unable to support the newcomer early on. Much later, we find the altered population supports it. In the meantime, an external change in the food supply has given the population six small and seven large units instead of eight and five.

Ask what the original residents would do under those later conditions, without the diet shift. At the new supply of seven large units, 100 generalists remove four and leave three. With half replaced by small-seed specialists, the residents remove two and leave five. The founder can eat its required three in both cases. The mean changes are +1 and +1. With seven large units supplied, the residents can request up to four large units without preventing growth, rather than up to two when the stock was five.

The total supplied food is still 13 units, and the resident count and total requests are unchanged. Yet comparing the early original population (−1) with the later altered one (+1) gives the same apparent reversal as our first example. The relevant later comparison, under the later common food supply, shows that the shift was unnecessary then.

What else might make the original population viable? At the original food supply, use 50 residents in each copy, replacing 25 generalists in the altered copy. Or keep 100 residents in each and halve each per-bird request for both types. In either pair the original generalists request two large units, leaving three for the founder; the altered residents request one, leaving four. Growth is +1 in both copies. The largest end share across these pairs is 2/52, still below 10%.

[Table 1.3](#table-1-3) traces the introduced type from entry to the end census in each matched pair. Look for the one row in which changing the diets changes whether the newcomer grows.

###### Table 1.3 — One founder under different common starting conditions {#table-1-3}

| Common starting conditions | Original focal count | Altered focal count |
| --- | ---: | ---: |
| Primary example | 1 → 0 | 1 → 2 |
| Later supply (6 small, 7 large) | 1 → 2 | 1 → 2 |
| 50 residents | 1 → 2 | 1 → 2 |
| Half demand | 1 → 2 | 1 → 2 |

*Exact one-step count traces under the invented rules. The arrows go from introduction to the end census. In each row only half of the residents are replaced in the altered copy. Each row uses the primary example's inputs except for the common change named in that row. The resident count remains fixed through each step.*

These are separately matched starting states, not a simulated history. Within each pair the founder's starting share, supply, count, request rules and other conditions match. Comparing the original column of the first row with the altered column of any later row would suggest a reversal, even where the within-row test shows the shift is unnecessary. Merely waiting at the original unchanged state does not change the result. Late arrival can explain a delay when growth was already possible, but it cannot change a time-independent update at the same state.

In all cases our two food categories are already present. Neither improved access nor the late appearance of a specialist creates a new resource.

### When must we match the food stocks?

Suppose a scientist wants to put two identical newcomers onto ground with the same amount of seed. That sounds like a fair test. But what if the very effect we are testing is that the residents have already consumed different amounts of seed by the time the newcomers arrive?

Go back to the primary example, with identical copies of 100 generalists and eight small and five large food units. Replace 50 generalists in one copy. This time, let the residents feed *before* the newcomers arrive. Total resident requests are still eight units in both copies.

We now have two clocks: the intervention starts before resident feeding, but the count of focal birds starts at introduction. Follow the events in order.

1. **Before entry:** Residents consume four large units in the original copy and two in the altered copy. That leaves one and three units respectively.
2. **At entry:** Introduce one identical founder into each. Neither further resident feeding nor replenishment takes place before the end census.
3. **At the census:** The original founder eats one large unit and dies. The altered founder eats three, survives and produces one offspring. Net changes remain −1 and +1.

There are still 100 residents at both censuses. The founder share is initially 1/101 and at most 2/102 at the end.

Now suppose we intervene again at entry to make the large-food remainder equal to three in both copies. We have to add two units to the original copy and none to the altered copy. Both founders eat three units and both focal counts increase by one bird. The amount of small food left does not matter to the founder's rule.

[Figure 1.2](#f01) shows the two different places we could impose equality. Follow the large food from the matched baseline to entry, then compare what happens if we leave the resulting stock alone (A) or reset it (B).

###### Figure 1.2 — Equal starting stocks need not mean equal stocks at entry {#f01}

![Both copies start with 100 generalists and eight small and five large food units. After replacement and resident feeding, one versus three large units remain at entry. Leaving them unchanged gives net changes −1 and +1; resetting both to three gives +1 and +1.](/figures/f01_introductions.svg)

*Exact invented timing variant. Group symbols label counts of generalists (G), small-seed specialists (S) and large-seed founders (L), not ancestry or individual birds. Arrows trace events, not feeding links between birds. A and B are alternative tests at the same entry time. Both keep 100 residents, one founder per copy and the same end census. Only B adds food at entry, unequally across copies.*

We have erased the effect of the earlier resident feeding by forcing its consequence equal. This is not the same as giving both copies an equal externally supplied stock before feeding, as we did in the later-supply comparison.

To test the effect of an earlier change in behavior, match the initial stocks and resident populations before the change can act, and the external inputs and replenishment over the comparison. Specify the change in behavior itself, not just an observed diet share. Standardize the introduction (type, number, timing and any externally assigned condition) and count the focal birds after the same elapsed time from entry. But let the consequences of the resident change differ. These can include food remaining at entry, later resident abundance and total demand, actual visitor condition, intake, breeding cues and departures.

Fixing count and total requests is useful when we deliberately isolate redistribution, as in our primary test. If an earlier diet change also causes a fall in total demand, that fall may be part of its effect. Matching these later quantities can hide the effect we want to understand. A test that imposes the same entry stock answers a narrower question about what happens from that controlled state. Positive growth without the change in that test defeats necessity only under the imposed entry conditions. It does not generally tell us whether the earlier behavior change was necessary.

## What this means in practice {#practical-meaning}

If you want to test whether a resident change enables a rare type to spread, save the starting state and vary the proposed change in one copy. Introduce the same newcomer into both and count living focal birds at the same early census, including every attempt. For a test of resource allocation, hold the stock supplied before feeding, resident count and total requests fixed. Trace what the residents consume, what the newcomer can eat and whether it can survive and reproduce.

Look for a change from no positive mean growth to positive mean growth. A larger gain when both copies already grow does not show necessity. A change in allocation can enable growth under one set of conditions but not another, and uncertain evidence leaves the answer open. When examining a change earlier in history, match conditions before that change, not its consequences at introduction. In [Chapter 2](02-daphne-major.md) we ask whether observations from Daphne Major can tell us what the visitors could obtain and how they would have fared without a resident diet shift.

By introducing the specialist ourselves we have bypassed the origin of its trait. We have not shown that its descendants persist, that two species form or that new opportunities continue to arise. We have a way to test one small transition that might contribute to open-ended evolution.
