"""Quant-Grade | The smallest useful restart
Independent teaching example. Uses local sample values only.
"""

expected = ("guide", 3, "edition-c")
citations = [("guide", 2, "edition-b"), ("guide", 3, "edition-b"), expected]
accepted = [item == expected for item in citations]
assert accepted == [False, False, True]
print("Only citation 3 names the reviewed edition.")
