"""Quant-Grade | How two workers share one handoff
Independent teaching example. Uses local sample values only.
"""

rounds = {7: ("a", "a"), 8: ("b", "changed"), 9: ("c", None)}
rejected = []
selected = None
for number in sorted(rounds, reverse=True):
    body, receipt = rounds[number]
    if body == receipt:
        selected = number
        break
    rejected.append(number)
assert selected == 7 and rejected == [9, 8]
print("Resume", selected, "| rejected", rejected)
