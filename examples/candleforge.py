"""Quant-Grade | Download the holes, then prove they closed
Independent teaching example. Uses local sample values only.
"""

expected = set(range(10))
stored = {0, 1, 2, 5, 6, 7, 8, 9}
missing = sorted(expected - stored)
assert missing == [3, 4] and max(stored) == 9
stored.update(missing)
assert not expected - stored
print("Initial holes", missing, "| requested on repeat", len(expected - stored))
