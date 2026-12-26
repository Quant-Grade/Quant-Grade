"""Quant-Grade | An interval tells you less than a path
Independent teaching example. Uses local sample values only.
"""

def candle(path):
    return path[0], max(path), min(path), path[-1]

a = [100, 105, 95, 101]
b = [100, 95, 105, 101]
assert candle(a) == candle(b)
assert (a.index(105) < a.index(95)) != (b.index(105) < b.index(95))
print(candle(a), "cannot determine the first boundary")
