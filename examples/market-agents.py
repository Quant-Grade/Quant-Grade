"""Quant-Grade | A proposal is only the beginning
Independent teaching example. Uses local sample values only.
"""

from decimal import Decimal as D

def settle(eligible, gross, cost):
    return D(gross) - D(cost) if eligible else None

net = settle(True, "1.280436", "1.516711")
assert net == D("-0.236275")
assert settle(False, "0", "0") is None
print("Simulated net", net)
