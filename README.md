# What a carbon ledger can still prove when the logs go missing

**An exact missing-data screen with synthetic inputs, not a field estimate.** If a clocked capture log fails during a storm or an operational upset, don't assign the missing readings the average of the good-weather readings. If an independent totalizer survives, it can still constrain the missing carbon mass, even when the outages are not random. The question is whether that surviving evidence identifies the sign of the ledger.

## Same exact recovered tonnage, opposite conclusions

In two missing intervals, physical limits allow 0–6 tCO₂ captured in each. An independent whole-window totalizer establishes that the two together captured exactly 8 tCO₂ after subtracting known intervals. The first interval's modeled retained fraction is 25%; the second's is 90%. The fixed charge for the simplified ledger is 4 tCO₂e.

| Allocation of the missing 8 tCO₂ | Retained tCO₂ | Simplified net tCO₂e |
|---|---:|---:|
| 6 in the first, 2 in the second | 3.3 | −0.7 |
| 4 in each (an imputation, not evidence) | 4.6 | +0.6 |
| 2 in the first, 6 in the second | 5.9 | +1.9 |

The exact gross total does **not** establish positive net. If only one lost reading can be recovered, ask specifically whether the first interval captured less than 64/13 ≈ 4.92 tCO₂. In this example, that is the exact positive-net threshold: with x tonnes in the first interval, the net is 3.2−0.65x. A defensible bound on that one interval can be sufficient; an exact reconstructed time series isn't necessary. These values and fractions are illustrative.

## Sharp bounds without a missingness model

For each missing interval i define a nonnegative gross mass x_i∈[l_i,h_i], with bounds derived from project-specific physical or independently justified constraints. An independent cumulative meter bounds L≤Σx_i≤H over the same inventory boundary. A known weight w_i converts captured mass into a contribution to the chosen ledger; in the example this is just a retained fraction. A fixed B covers known intervals and emissions. Then

    net = B + Σ w_i x_i.

The feasible total range is [max(L,Σl_i),min(H,Σh_i)]. If empty, the tank balance and interval constraints disagree; report inconsistency rather than imputing one away.

**For a fixed total:** Start with all x_i=l_i. Allocate the required extra mass in descending weight order for the upper net bound and ascending order for the lower. If a lower-weight interval gets some extra while a higher-weight interval still has headroom, moving mass between them increases the objective. This exchange argument proves the sorted allocation is optimal. The same argument applies to signed weights.

**For a total interval:** The upper objective's piecewise-linear marginal slopes are the sorted weights. Its unconstrained best total fills the positive-weight intervals to their upper bounds, leaves negative ones at their lower bounds, and can ignore zero weights. Clamp that total to the feasible meter range and allocate greedily. Negate the weights and repeat for the lower objective. The implementation returns both attaining allocations using exact rational arithmetic in O(n log n). Results between the endpoints are attainable because the constraints are convex and net is linear. No independence, exchangeability, or random-outage assumption appears.

If weights independently range in intervals in a jointly feasible rectangular uncertainty set, nonnegative x_i mean the lower bound uses all lower weights and the upper uses all upper weights. That's not a joint confidence guarantee. Correlated calibration, weights that depend on throughput, and overlapping cumulative readings require a coupled model rather than treating all endpoints as jointly attainable.

## Measurement decision

1. Use a totalizer with an independent failure mode. Check clock alignment, inventory changes, resets, unit conversions and covariance with the surviving interval readings. Propagate the cumulative meter and known-interval uncertainties into a valid [L,H] for the missing intervals.
2. Audit hard per-interval limits and modeled retention weights, especially in the conditions that caused the outage. If those conditions invalidate a limit, the bound is not certified. A measured gross flow does not identify atmospheric origin or durable retention.
3. Compare the interval with a predeclared threshold. If the lower net bound is strictly positive, that sign is certified for the stated ledger and assumptions. If the upper bound is nonpositive, a positive sign is impossible there. Otherwise leave it unresolved and recover the reading that distinguishes the competing allocations. Nonoverlapping independently bounded meter windows can be solved separately and summed; this implementation does not handle overlapping windows or a cross-window shared calibration error.

For contrast, [Reichstein et al. (2005)](https://doi.org/10.1111/j.1365-2486.2005.001002.x) studies estimating missing ecosystem fluxes. Here the output is a deterministic feasible range for a different problem, not an ecosystem gap-filling estimator or claim of priority.

## Reproduce

Python 3.10+, standard library only.

    python bounds.py
    python -m unittest -v

Six tests include brute-force enumeration of all feasible integer allocations in 300 seeded instances, with both negative and positive weights. Integer cases have integral greedy witnesses when their capacities and total endpoints are integral. Fractional meter bounds are also tested directly.
