"""Quant-Grade | The test ended. Did it pass?
Independent teaching example. Uses local sample values only.
"""

def passed(result):
    status, code, output, clipped = result
    return (status == "executed" and code == 0 and not clipped
            and "decimal check passed" in output.splitlines())

runs = [("executed", 0, "decimal check passed", False),
        ("timeout", -9, "", False), ("executed", 0, "", False)]
assert list(map(passed, runs)) == [True, False, False]
print("3 recorded turns, 1 verified check")
