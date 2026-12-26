"""Quant-Grade | Two different jobs behind a market feed
Independent teaching example. Uses local sample values only.
"""

from decimal import Decimal as D

bids = {D("45283.5"): 2}
asks = {D("45285.2"): 3, D("45287.0"): 1}

def spread():
    return min(asks) - max(bids)

assert spread() == D("1.7")
del asks[D("45285.2")]
assert spread() == D("3.5")
print("Spread widened from 1.7 to 3.5")
