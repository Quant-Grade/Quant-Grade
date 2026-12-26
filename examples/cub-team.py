"""Quant-Grade | Who signs off on which version?
Independent teaching example. Uses local sample values only.
"""

def accepted(text, submitted, reviewed, current):
    return text == submitted and reviewed == current

assert accepted("shift A", "shift A", 7, 7)
assert not accepted("shift B", "shift A", 7, 7)
assert not accepted("shift A", "shift A", 6, 7)
print("One matching review. Two stale approvals held.")
