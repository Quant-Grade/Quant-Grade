"""Quant-Grade | An account for each experiment
Independent teaching example. Uses local sample values only.
"""

def eligible(now, outcome_end, received):
    return now >= max(outcome_end, received)

times = [26, 27, 28, 29]
states = [eligible(t, 27, 29) for t in times]
assert states == [False, False, False, True]
print("First eligible model update at minute", times[states.index(True)])
