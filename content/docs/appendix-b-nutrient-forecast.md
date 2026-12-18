---
title: "Appendix B — When Initial Nutrient Totals Cannot Settle Growth"
weight: 920
description: "An exact counterexample to finite growth prediction from identical initial resource-specific capacities."
---

The fast-resource equations in [§3.3](03-predicting-growth.md#sec-3-3) allow a compact test of a finite forecast. The following invented states and deductions use Posfai et al. (2017, Eqs. 1–4, pp. 028103-1–028103-2). They are not a reported experiment or a simulation.

## B.1 Two states that look identical in aggregate {#sec-b-1}

Use four nutrients, normalized unit enzyme budgets, equal costs and values, mortality $\delta=1/2$ and constant supply rates $(1,3/4,1/4,98)$, all under the feasible lossless fast-balance assumption. There are 199 residents and one focal founder in each state. The founder allocates its entire budget to nutrient 1. In both states 196 residents use only nutrient 4. The other three residents allocate effort as shown in [Table B.1](#table-b-1).

###### Table B.1 — Matched initial capacity with different strategies {#table-b-1}

| Group | Abundance | Effort vector in A | Effort vector in B |
| --- | ---: | --- | --- |
| Focal | 1 | (1, 0, 0, 0) | (1, 0, 0, 0) |
| Background | 196 | (0, 0, 0, 1) | (0, 0, 0, 1) |
| Split | 2 | (1/2, 1/2, 0, 0) | (1/2, 0, 1/2, 0) |
| Sole user | 1 | (0, 0, 1, 0) | (0, 1, 0, 0) |

*Invented exact initial values. Effort vectors are per cell, in nutrient order. The founder's starting share is 1/200.*

Multiplying abundances by these allocations and summing gives $(D_1,D_2,D_3,D_4)=(2,1,1,196)$ in both states. Total capacity is 200 and total supply is 100. Initial uptake per unit effort is $(1/2,3/4,1/4,1/2)$ in both states, strictly within the feasible range of the normalized Monod function. Only the sharing of effort among strategies differs.

Summing the population equations gives $dN/dt=\sum_i s_i-\delta N$ for total abundance $N$ (each resource's allocations sum to $D_i$). Here $N=200$ is exactly at balance, so total abundance and total capacity remain 200 in both states while the reduced equations hold. This does not fix the individual totals $D_i$.

## B.2 Opposite changes from the same starting rate {#sec-b-2}

The focal rate in both states is $h_f=1/D_1-1/2=0$ initially. But the split type in A gets half of the per-effort uptake from nutrient 1 and half from nutrient 2, giving its net rate $(1/2)(1/2)+(1/2)(3/4)-1/2=1/8$. In B, nutrient 3 replaces nutrient 2, yielding $(1/2)(1/2)+(1/2)(1/4)-1/2=-1/8$.

At the start, only the focal and split types contribute effort to nutrient 1. The focal abundance derivative is zero. Each split cell contributes half its effort there, and there are two of them, so $D_1'(0)$ is $1/8$ in A and $-1/8$ in B. Differentiating the focal rate gives

$$
h_f'(0)=-\frac{D_1'(0)}{D_1(0)^2}.
$$

This is $-1/32$ in A and $+1/32$ in B, in inverse time squared. The rates are smooth near these positive, feasible initial states. Since the initial focal rate is zero and the derivatives are nonzero with opposite signs, there is a sufficiently short common interval $0<t\leq T$ in which the focal rate is negative in A and positive in B. The integrals have the corresponding strict signs, hence so do the finite net changes in [§3.4](03-predicting-growth.md#sec-3-4). The argument is local; it supplies existence of a common positive interval, not a prediction at an arbitrary later time.

Feasibility persists for sufficiently short time by continuity. Choose rarity as at most 1% of total abundance throughout this illustrative interval. Both focal shares start at 0.5%, and continuity permits the same interval to satisfy that criterion in both states. There are no other arrivals or trait switches, and fractional abundance is the deterministic model variable. No stochastic cell trajectories or specific numerical end time have been inferred.

Even all four aggregate totals at introduction cannot distinguish these forecasts. Knowing which populations hold the effort can matter for future competition. Conversely, a bound that fixes the sign of the integrated focal rate would be enough without resolving the underlying strategy trajectories.
