"""Quant-Grade | A useful briefing should know when to leave something out
Independent teaching example. Uses local sample values only.
"""

def include(note, reviewed, current, budget):
    if reviewed != current:
        return "review again"
    return "keep" if len(note.encode("utf-8")) <= budget else "too large"

assert include("ABC", 1, 1, 3) == "keep"
assert include("A→B", 1, 1, 3) == "too large"
assert include("ABC", 1, 2, 3) == "review again"
print("3 characters, 5 bytes. The revision check comes first.")
