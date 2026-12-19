"""Exact digital-bird reference: one feeding step, not a population simulator."""

from fractions import Fraction

G = (Fraction(1, 25), Fraction(1, 25))
S = (Fraction(2, 25), Fraction(0))
FOUNDER = (Fraction(0), Fraction(3))


def quantity(value):
    """Accept exact nonnegative quantities, not rounded floating-point input."""
    if not isinstance(value, (int, str, Fraction)) or isinstance(value, bool):
        raise ValueError("food quantities must be exact integers or rationals")
    result = Fraction(value)
    if result < 0:
        raise ValueError("food quantities must be nonnegative")
    return result


def feed(stock, request):
    """No substitution, waste, or storage of acquired food by eaters."""
    removed = tuple(min(b, q) for b, q in zip(stock, request))
    remaining = tuple(b - x for b, x in zip(stock, removed))
    return removed, remaining


def step(generalists, specialists, stock=(8, 5), demand_scale=1,
         order="resident_first"):
    """One introduced L; resident counts do not change at the end census.

    All food pairs are (small, large), in divisible food units. Fraction
    arithmetic preserves the exact equality boundary. Removed food is consumed
    in this stipulated lossless feeding event, even if its eater later dies.
    """
    if any(type(n) is not int or n < 0 for n in (generalists, specialists)):
        raise ValueError("resident counts must be nonnegative integers")
    if len(stock) != 2:
        raise ValueError("stock must contain small and large quantities")
    stock = tuple(quantity(b) for b in stock)
    scale = quantity(demand_scale)
    request = tuple(scale * (generalists * g + specialists * s)
                    for g, s in zip(G, S))
    if order == "resident_first":
        before_resident = stock
        resident_removal, after_resident = feed(before_resident, request)
        before_focal = after_resident
        focal_removal, after_focal = feed(before_focal, FOUNDER)
        final_stock = after_focal
    elif order == "founder_first":
        before_focal = stock
        focal_removal, after_focal = feed(before_focal, FOUNDER)
        before_resident = after_focal
        resident_removal, after_resident = feed(before_resident, request)
        final_stock = after_resident
    else:
        raise ValueError("unrecognized feeding order")

    n = generalists + specialists
    end = 2 if focal_removal[1] == FOUNDER[1] else 0
    return {
        "generalists": generalists, "specialists": specialists,
        "residents_start": n, "residents_end": n,
        "demand_scale": scale, "order": order, "stock_supplied": stock,
        "resident_requested": request, "resident_total_requested": sum(request),
        "stock_before_resident": before_resident,
        "resident_removed": resident_removal,
        "resident_consumed": resident_removal,
        "stock_after_resident": after_resident,
        "focal_requested": FOUNDER,
        "stock_before_focal": before_focal,
        "focal_removed": focal_removal, "focal_consumed": focal_removal,
        "stock_after_focal": after_focal, "stock_final": final_stock,
        "focal_start": 1, "focal_end": end, "net_change_per_founder": end - 1,
        "focal_share_start": Fraction(1, n + 1),
        "focal_share_end": Fraction(end, n + end) if n + end else None,
    }
