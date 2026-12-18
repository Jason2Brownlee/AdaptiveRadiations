# Running example — requests for existing food

[Brief](brief.json) · [Chapter 1, matched introductions](../../content/docs/01-enabled-spread.md#sec-1-3) · [Chapter 1, mean outcomes](../../content/docs/01-enabled-spread.md#sec-1-2) · [Introduction, feeding](../../content/docs/00-introduction.md#radiation) · [Claims](claims.md)

## Choice and scope

Keep the invented digital birds. Their ordinary competition for existing food is sufficient to show why the allocation of requests can matter at matched count and total requests (C02, C04). No ancestry label enters the calculation. The imagined evolutionary sequence in the opening is motivation, not an execution, a prediction of trait origin or a reconstruction of Daphne Major. The replacement and introduction are interventions selected by the programmer; evolved replacement proportions are not outputs of this model. The natural history remains evidence-backed and its two growth signs remain unknown.

## One exact feeding and census step

Use a food unit equivalent in value to one seed; quantities are divisible, not counts of physical kernels. Small and large refer to food categories, not different energy values. No carryover from earlier steps: zero initial stock plus the common input (8 small, 5 large food units) gives prefeeding stock B=(8,5). No further inputs within the step. Habitat and all other conditions are fixed.

- 100 residents, held fixed through the focal end census (resident demographic update outside the step). Original: 100 generalists (G); comparison: replace 50 G one for one with 50 small-seed specialists (S). One identical large-seed specialist (L) introduced after replacement: k=1, initial focal share 1/101. No independent arrivals, mutation or focal departure within this step.
- Each G requests (1/25,1/25) units (small, large) and each S requests (2/25,0). These arbitrary per-resident rates are a stipulated lookup rule; no individual feeding or resident survival requirement is modeled. Resident identities, request allocation and focal count are states; the request mapping, stock input, order and demographic response are programmed. Residents first draw up to their pooled request from each stock, without substitution. Their realized aggregate intake is min(stock, request) componentwise. The remainder is max(stock − request, 0).
- L requests three large units and no small units, eats up to that remainder, and yields two living focal birds (founder plus one trait-retaining offspring) if it eats three; zero otherwise (founder dies); census immediately after this update. The focal trait is stipulated, no speciation criterion. This all-or-nothing response is not a biological estimate.

Notation: N=resident count excluding introduced founders; k>0=introduced founders; F(t)=living focal founders plus living descendants retaining the trait at census t, excluding independent arrivals; t=0 just after introduction, t=1 end of the single step; g=(F(1)−k)/k, units birds per introduced bird per stated interval (not a daily rate). For repeated introductions use mean g or its expectation. Use B_s,B_l for available stocks in food units, Q_s,Q_l for aggregate resident requests before feeding, Q=Q_s+Q_l, I_s,I_l for actual resident intake, R_s,R_l for post-resident remainder and A_l for focal acquisition. Do not use Q to mean realized intake or enzyme capacity. All pairs are ordered (small, large).

For resident-first feeding, I_j=min(B_j,Q_j), R_j=B_j−I_j, A_l=min(3,R_l). Since B_l=5, F(1)=2 iff Q_l≤2; else F(1)=0. Thus g=+1 iff Q_l≤2; else g=−1. Equality at this request threshold gives positive growth, not zero growth; the zero-growth boundary of a continuous model is a different condition.

| Case | G | S | Q_s | Q_l | Q | R_s | R_l | A_l | F(1) | g |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original | 100 | 0 | 4 | 4 | 8 | 4 | 1 | 1 | 0 | −1 |
| Diet shift | 50 | 50 | 6 | 2 | 8 | 2 | 3 | 3 | 2 | +1 |
| Half demand | 100 | 0 | 2 | 2 | 4 | 6 | 3 | 3 | 2 | +1 |
| Smaller shift | 75 | 25 | 5 | 3 | 8 | 3 | 2 | 2 | 0 | −1 |

The half-demand control halves both components of each G's request; it changes the request rule rather than the population composition. All four rows have resident intake equal to requests because the stocks suffice for them individually. In general intake can hide unmet requests. The smaller shift illustrates more focal access without growth. Under a separate founder-first rule the founder takes three of five large units before residents feed in all four cases, hence F(1)=2 and g=+1 throughout. This is a changed mechanism, not the matched primary comparison. The original pair falsifies a universally correct sign prediction from N and Q alone; Q_l suffices here given the fixed known rules and stocks. A deterministic row is its own mean, not a sampled estimate. No full population simulation is implied.

## Rarity, mean and uncertainty

For these illustrations only, rare means focal share at most 10% at each defined census. Keep 100 residents at the two censuses. The primary step has possible F=0 or 2, so the largest share is 2/102. Zero is a valid outcome (0/100), not a removed trial. The discrete step defines no intermediate demographic census.

C05 is a **separate stipulated stochastic demographic illustration**, not an output of the all-or-nothing feeding rule. Same 100 residents, k=1 and one common census step. Five equally probable outcomes F(1)=(6,0,0,0,0) give mean g=1/5 and P(g>0)=1/5. F(1)=(2,2,0,0,0) gives mean g=−1/5 and P(g>0)=2/5. Maximum share across all these outcomes is 6/106 < 10%; even the fastest gain is retained. These are fully specified probability laws, not five measured trials. They distinguish expected change from probability of increase. Do not apply the feeding table's update rule to them.

Outside these examples, predeclare a common early interval and meaningful rarity condition; use all attempts from matched introductions, including complete loss. Choose a window short enough to keep the reachable focal population rare when that can be established. Do not retrospectively exclude successful attempts, censor at loss, or shorten individual replays when they cross a share threshold. If some leave the rare regime, report that fact and the full common-interval outcome; it is not a pure rare-growth comparison. A prospectively revised shorter common window is a separate comparison. A fixed 10% threshold is illustrative, not transferable to other studies or to nature.

At a matched starting state, write mean changes as ḡ_original and ḡ_shift. Nonpositive to positive is candidate enabling; both positive means no necessity there; positive to nonpositive is reverse; neither positive is no enabled spread. Exact zero belongs with nonpositive. With uncertain estimates, only classify signs when justified (e.g., a valid uncertainty interval wholly above zero or upper bound at most zero); otherwise leave the needed sign unresolved. A lack of evidence for growth is not evidence of no growth. Attribution requires access and demographic evidence, not merely two signs. Neither necessity at another date nor persistence follows.

## Information and visual vocabulary

Before feeding the full programmed example has N, composition, B, the request lookup, Q_s,Q_l and known rules. A comparator supplied only N,Q sees identical values in the original and diet-shift states; the resource allocation is hidden from that comparator, not unknowable to the program. At the richer access level the computed remainder is a prediction; realized intake and post-feeding remainder become observations only after feeding, and F(1) after the update. In nature, proportions of observed feeding, seed stock, actual removal, focal intake, breeding cues and living counts are different observations; do not equate any of them with programmed requests. Unknown counterfactuals are not zero.

Reserve the following editorial diagrams for the chapter visual passes; no SVG yet. Exact values derive from the table and the C05 laws above. Final captions must name what marks mean and distinguish exact stipulation from evidence. Use stable IDs independent of display numbers.

| ID / planned filename | Owner | Content and provenance |
|---|---|---|
| f01_introductions.svg | Ch. 1 | Exact matched comparison, 100 G versus 50 G + 50 S, plus one L each; group icons labeled by counts, not 100 marks. Same stock/input labels, fixed positions and identical scale. |
| f02_mean_outcomes.svg | Ch. 1 | Exact stipulated C05 outcome frequencies; discrete endpoint counts or paired frequencies with identical labeled count axis and probability scale. Include F=0, distinguish mean from chance. |
| f03_daphne_timeline.svg | Ch. 2 | Historical timeline, with Chapter 2 [Table 2.1](../../content/docs/02-daphne-major.md#table-2-1) as its categorical observation/unknown trace; Appendix A and C03/C06–C28 supply dates and limits. Separate dates, observed links and missing release/growth comparisons; not a digital-bird panel. |
| f04_feeding_trace.svg | Ch. 3 | Exact paired table/feeding schematic, original vs diet shift, prefeeding stock and requests → realized intake/remainder → focal intake → count. Show units and both totals; use smaller shift and half-demand as labeled table rows if clearer. Founder-first is a separately labeled changed rule. |

Use slate squares for G, rust diamonds for S, labeled teal outline for focal L. Same shapes in both panels and a legend; a group symbol with a number is not a count of marks. Distinguish small and large food by explicitly labeled rows, never by area or caloric implication. Use arrows labeled with their direction and operation (e.g. stock to intake), not distances or geometric overlap to imply resource quantities. Mark unknown/unavailable with gray dashed outline and explicit text, not a numeric zero. Separate ancestry (ancestor → descendant) from use (consumer → resource, labeled) and causal hypothesis (dashed, labeled). Positions/spacing are layout, not kinship, time or capacity; a metric axis must state units and scale. Natural timeline is categorical unless actual date spacing is declared. Use observed, inferred, unknown and stipulated labels in addition to visual styles. All four proposed illustrations are editorial, not generated experimental results; if a figure is later generated, register generator ownership in the model guide rather than editing output directly.
