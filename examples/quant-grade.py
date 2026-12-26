"""Quant-Grade | How a finding earns a place in the field guide
Independent teaching example. Uses local sample values only.
"""

def ready(draft, review):
    fields = ("project", "revision", "question")
    return all(draft.get(k) and draft[k] == review.get(k) for k in fields)

review = dict(project="harbor", revision=3, question="depth")
assert ready(review.copy(), review)
newer = dict(review, revision=4)
assert not ready(newer, review)
print("Revision 3 reviewed. Revision 4 needs its own review.")
