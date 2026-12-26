"""Run the adjacent Quant-Grade examples with a standard Python installation."""
from pathlib import Path
import subprocess
import sys

CASES = [
    "quant-grade",
    "local-ai",
    "memory-ready",
    "builder-agent",
    "cryptosystems",
    "order-book",
    "visual-lab",
    "foundation-archive",
    "agent-foundation",
    "market-agents",
    "algo-training",
    "paper-100",
    "forecast-ledger",
    "cub-exchange",
    "cub-team",
    "nova-workshop",
    "mission-control",
    "cubforge",
    "whale-intelligence",
    "candleforge",
    "control-center",
    "social-crew",
    "cub-snapshot",
    "auction-atlas",
    "research-archive",
    "intelligence-refinery",
    "nova-frontier"
]

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for name in CASES:
        run = subprocess.run(
            [sys.executable, "-I", "-B", str(here / (name + ".py"))],
            capture_output=True, text=True, timeout=10
        )
        if run.returncode:
            raise SystemExit(f"{name} failed\n{run.stderr}")
        print(f"{name} | {run.stdout.strip()}")
    print(f"{len(CASES)} examples passed.")
