"""Quant-Grade | A shared world has to remember what happened
Independent teaching example. Uses local sample values only.
"""

receipts = {}
world = {"door": "closed", "revision": 0}

def open_door(player, request):
    key = ("village", player, request, "open")
    if key not in receipts:
        world["door"] = "open"
        world["revision"] += 1
        receipts[key] = world.copy()
    return receipts[key].copy()

first = open_door("visitor", 7)
assert open_door("visitor", 7) == first
assert world["revision"] == 1
print(world)
