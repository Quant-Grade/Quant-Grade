"""Quant-Grade | Keep the experiments that said no
Independent teaching example. Uses local sample values only.
"""

from decimal import Decimal as D

baseline, candidate = D("-0.362378"), D("-0.364043")
difference = candidate - baseline
checks = [False, False, False, False]
assert difference == D("-0.001665")
admit = difference > 0 and all(checks)
assert not admit
print("Paired difference", difference, "| admit", admit)
