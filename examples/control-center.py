"""Quant-Grade | What the operator sees when evidence is missing
Independent teaching example. Uses local sample values only.
"""

def view(reference, check, fixture):
    if not reference or check is None:
        return "unknown"
    if not check:
        return "blocked"
    return "fixture" if fixture else "observed"

cases = [(False, True, False), (True, False, False),
         (True, True, True), (True, True, False)]
labels = [view(*case) for case in cases]
assert labels == ["unknown", "blocked", "fixture", "observed"]
print(*labels, sep=" | ")
