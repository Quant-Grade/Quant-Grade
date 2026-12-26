"""Quant-Grade | How a scoreboard can mislead
Independent teaching example. Uses local sample values only.
"""

def display(ledger):
    if ledger is None:
        return "unavailable"
    scored = [v for status, v in ledger if status in {"stop", "target", "timeout"}]
    return f"net {sum(scored)}" if scored else "unscored"

samples = [None, [("rejected", None)], [("target", 4), ("stop", -4)]]
states = list(map(display, samples))
assert states == ["unavailable", "unscored", "net 0"]
print(" | ".join(states))
