"""Quant-Grade | Reconstruct the decision before computing the outcome
Independent teaching example. Uses local sample values only.
"""

def first(rows):
    for expected, (minute, low, high) in enumerate(rows, start=1):
        if minute != expected:
            return "gap"
        if low <= 95 and high >= 105:
            return "tie"
        if low <= 95 or high >= 105:
            return "lower" if low <= 95 else "upper"
    return "neither"

assert first([(1, 94, 102), (2, 99, 107)]) == "lower"
assert first([(1, 94, 107)]) == "tie"
assert first([(2, 99, 107)]) == "gap"
print("Earlier crossing, unresolved tie and missing minute checked.")
