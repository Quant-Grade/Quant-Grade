"""Quant-Grade | A correct refusal can be a passing result
Independent teaching example. Uses local sample values only.
"""

rows = [("A", "reject", "reject"), ("A", "hold", "hold"),
        ("B", "accept", "accept")]
scheduled = {key for key, _, _ in rows}
matches = sum(want == got for _, want, got in rows)
assert len(scheduled) == 2 and matches == 3
print("2 scenarios | 3 decisions | 3 matched")
