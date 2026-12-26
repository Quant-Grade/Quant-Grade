"""Quant-Grade | A correction has two clocks
Independent teaching example. Uses local sample values only.
"""

events = [("a", 1, 2), ("b", 2, 3), ("c", 65, 1), ("c", 66, 1)]

def volume(cutoff):
    amounts = {}
    for trade, received, units in events:
        if received <= cutoff:
            if trade in amounts and amounts[trade] != units:
                raise ValueError("conflicting trade")
            amounts[trade] = units
    return sum(amounts.values())

assert [volume(t) for t in (60, 65, 66)] == [5, 6, 6]
print("At close 5 | after correction 6 | after repeat 6")
