"""Quant-Grade | One transaction, several accounts of it
Independent teaching example. Uses local sample values only.
"""

stored = {100: "old", 101: "same"}
expected = {100: "replacement", 101: "same"}
missing = expected.keys() - stored.keys()
changed = [h for h in expected if stored.get(h) != expected[h]]
assert not missing and changed == [100]
print("No missing heights. Revisit block", changed[0])
