"""Quant-Grade | Which version of an agent can you actually recover?
Independent teaching example. Uses local sample values only.
"""

before = {"core/reader": "a", "tests/reader": "b"}
after = {"core/reader": "c", "tests/reader": "b", "docs/guide": "d"}
changed = sorted(k for k in before.keys() & after.keys() if before[k] != after[k])
added = sorted(after.keys() - before.keys())
assert changed == ["core/reader"] and added == ["docs/guide"]
print("Changed", changed, "Added", added)
