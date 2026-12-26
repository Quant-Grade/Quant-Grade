"""Quant-Grade | Finding a fix is only the first half of reuse
Independent teaching example. Uses local sample values only.
"""

from fractions import Fraction

rankings = [["identifier", "shared"], ["paraphrase", "shared"]]
scores = {}
for ranking in rankings:
    for rank, name in enumerate(ranking, 1):
        scores[name] = scores.get(name, 0) + Fraction(1, 60 + rank)
winner = max(scores, key=scores.get)
assert winner == "shared"
print("Review the source for", winner)
