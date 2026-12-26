"""Quant-Grade | A reusable answer to a recurring bug
Independent teaching example. Uses local sample values only.
"""

def complete(found, ran, failed, exit_code):
    return found > 0 and ran == found and failed == 0 and exit_code == 0

outcomes = [complete(n, k, 0, 0) for n, k in [(0, 0), (4, 3), (4, 4)]]
assert outcomes == [False, False, True]
print("Empty, partial, complete", outcomes)
