# Exact digital-bird reference — bird_reference_01

This is an executable verification of the invented one-step reference in [example.md](../research/example.md) and [§3.1, Table 3.1](../../content/docs/03-predicting-growth.md#table-3-1). It is neither a stochastic study nor an evolutionary simulation. The prior [computation decision](../research/computation.md) remains valid: the arithmetic requires no experiment to settle the synthesis. This check provides runnable code and regression controls for a possible separate project.

## Contract and cases

The program takes two nonnegative resident counts, a supplied (small, large) stock pair, an exact nonnegative request multiplier (one unless specified), and feeding order. All quantities are divisible food units, in exact rational arithmetic. Each G requests (1/25, 1/25); each S requests (2/25, 0); one L requests (0, 3). Residents are fixed through the end census, without any individual demographic rule. With no substitution or waste, removed and consumed are numerically equal but recorded separately, including food consumed by a founder that subsequently dies. The first eater obtains the componentwise minimum of its request and stock; the second faces the residual. No other input, mutation, departure or immigration occurs. One founder becomes two (surviving founder and one offspring) if it consumes all three large units, otherwise zero. Net change is end count minus one; there is no repeated population update.

The primary stock is (8, 5). The literal expected rows (resident requests, resident-first remainder, focal large intake, focal end count, net change) are (4,4)/(4,1)/1/0/−1; (6,2)/(2,3)/3/2/+1; (2,2)/(6,3)/3/2/+1; (5,3)/(3,2)/2/0/−1. Check all four with independent literal expectations and all 101 mixtures with 100 residents using the alternative algebraic oracle Q_l=N_G/25, positive iff N_G≤50 at the original stock and mapping. At the boundary N_G=50 the founder gets exactly 3; at 51 it gets 74/25. Changed supply (6,7) has same total as the original; the first two compositions both grow, and the threshold is Q_l≤4, admitting all 101 mixtures. Check N_G=101 as an out-of-primary-domain threshold boundary, not as a matched comparison. Founder-first gives positive growth in all four primary compositions, with residents' actual intake capped by the reduced stock. In an additional shortage control (1,1), compare actual removal and consumption to requests in both orders; a founder that consumes only one still dies. Zero food and invalid inputs test failure behavior. An unchanged type count is not a valid proxy under halved per-type demand.

## Reproduce and inspect

From the project root:

```sh
python3 workflow/models/src/run.py
python3 -m unittest discover -s workflow/models/src -v
make reproduce
make compare
```

The first command prints a compact feeding trace for the named cases, and the test suite uses literal expected quantities and independently derived thresholds rather than another call to the implementation as oracle. The make targets produce/replay the run under the model guide. The raw record includes each case, resident and focal counts and shares, both request vectors, stocks before and after each feeding event, removed and consumed pairs, final stock and net focal count change. Counts are integers, rationals are strings (e.g., "74/25"), and an undefined end share in an empty population is null. All food mass is accounted for; residents' count being fixed is a premise, not a fitted result. JSON entries are ordered deterministically; the seed is recorded by convention but unused. No third-party dependencies or generated experimental plots.

Run ID and exact fixed inputs are in [config.json](config.json). The archive is [results/bird_reference_01/](results/bird_reference_01/): configuration, environment/fingerprints, source, raw 214-row trace (four primary, four changed order, two changed supply, 101 mixtures each at both supplies, two shortage) and summary. The additional boundary, zero-food and invalid-input cases are unit controls, not extra recorded rows. The stopping rule is that all independent controls pass and recorded source, config and data replay byte-exactly. There is no sampling uncertainty for this exact model.

Execution in the current extracted project: Python 3 standard library, eight test methods passed (`unittest discover -v`), `make record` succeeded, `make compare` succeeded on a fresh replay, and the compact standalone trace executed successfully. Environment and content hashes are in the archive. No repeated-model code or run was executed.

The prospective experiment in [repeated_competition.md](repeated_competition.md) is a different model, pending scope choice. Do not use this run ID, requests, asymmetric acquisition or focal demographic rule to implement it.
