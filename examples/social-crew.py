"""Quant-Grade | Three editorial roles, three different standards of evidence
Independent teaching example. Uses local sample values only.
"""

first = dict(count=5000, vbytes=820000, fees=2000000)
last = dict(count=4165, vbytes=795778, fees=2651960)
change = {key: last[key] - first[key] for key in first}
assert change == dict(count=-835, vbytes=-24222, fees=651960)
print("Fewer transactions queued, higher aggregate pending fees.")
