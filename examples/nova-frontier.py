"""Quant-Grade | The renderer passed. The person still walked through the wall.
Independent teaching example. Uses local sample values only.
"""

scene = [("wall", 8), ("walker", 3)]
fixed = scene[-1][0]
ordered = sorted(scene, key=lambda item: item[1])
visible = ordered[-1][0]
assert fixed == "walker" and visible == "wall"
print("Foreground after sorting", visible)
