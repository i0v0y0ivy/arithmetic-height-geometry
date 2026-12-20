"""Run the full two-state suite with Python 3.10+ and SymPy."""
import runpy
from pathlib import Path

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    for script in ("audit", "normalized", "hundred", "lower", "identities"):
        print(f"[{script}.py]", flush=True)
        runpy.run_path(str(Path(__file__).with_name(script + ".py")), run_name="__main__")
    print("All two-state checks passed.")
