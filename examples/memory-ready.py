"""Quant-Grade | How a correction survives a restart
Independent teaching example. Uses local sample values only.
"""

def recover(current, before, after):
    if current == after:
        return "reconcile receipt"
    if current == before:
        return "eligible to retry"
    return "hold for review"

cases = [(4, "draft"), (5, "corrected"), (5, "another edit")]
result = [recover(state, cases[0], cases[1]) for state in cases]
assert result == ["eligible to retry", "reconcile receipt", "hold for review"]
print(*result, sep=" | ")
