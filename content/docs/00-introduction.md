---
title: "Introduction"
weight: 9
description: "Could a change in diet on one branch of an adaptive radiation have made it possible for a specialist on another to spread?"
---

*Could the second specialist have spread before the first evolved?*

The appeal of open-ended evolution is the prospect of writing a program in which new ways of making a living keep arising. Could the ways in which existing organisms live change which other ways of living are possible? We can start with one smaller question: can a change in how residents make a living turn a type that could not increase on average into one that can? That would be a change in the early growth prospects of an already specified type, not evidence that innovation keeps occurring.

Imagine a population of digital birds. Each day you scatter small and large seeds. The supply of each stays the same from one day to the next. The birds eat, reproduce and die. Their offspring inherit how well they handle each size of seed, with occasional changes.

Imagine that the first birds are generalists that eat both kinds of seed. A bird appears that cracks small seeds quickly but struggles with large ones. Its descendants become common. Many generations later, a different specialist appears and thrives on large seeds. We will test the proposed effect of the first change, not simulate that evolutionary history.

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

Can the program predict the sign of growth before a bird feeds? Two populations can have the same number of residents and ask for the same total amount of food, yet leave different quantities for a newcomer. In [§3.1](03-predicting-growth.md#sec-3-1) we work through a case in which the original residents prevent growth and a shift in their requests permits it. Whether the shift matters depends on the feeding and demographic rules we supply.

## Why did the visitors stay? {#daphne}

Large ground finches visited Daphne Major for years before the rains of 1982–83. They could already eat some of the same hard seeds as the residents. Why did some stay and breed then?

[Chapter 2](02-daphne-major.md) asks whether a change in the resident diet made the difference or whether the visitors could have spread without it. The records let us separate what the birds did from what we would need to know about the alternative.

## What must the programmer know? {#site-competition}

If the rules let each bird feed in a known order, a single measure of requests for its food may decide whether it will grow. If competitors share reproductive sites, we may instead need to know their chances at the sites on offer. [Chapter 3](03-predicting-growth.md) compares these calculations.

### What if the competitors change? {#resource-effort}

A threshold that decides whether a population is growing now may not decide whether it grows over a whole interval. We can sometimes settle that prediction with a bound, without tracking every change in the population. See [§3.4](03-predicting-growth.md#sec-3-4).

## How far can two seed sizes take us? {#next-niche}

We supplied both seed sizes and the rules that let birds differ in how they feed. Introducing the newcomer skips the problem of how its trait arose. An early increase tells us little about whether its descendants will persist. Two diets alone give us no way to decide whether two species have formed.

Even if the first specialist makes room for the second, the story could end there.
