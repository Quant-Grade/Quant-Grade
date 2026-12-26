"""Quant-Grade | Review the call as it was written
Independent teaching example. Uses local sample values only.
"""

def review(events):
    trigger = events.index("confirmed")
    target = events.index("target")
    return "match" if trigger < target else "partial"

a = ["cross", "retest", "confirmed", "target"]
b = ["cross", "target", "retest", "confirmed"]
assert [review(a), review(b)] == ["match", "partial"]
print(review(a), review(b))
