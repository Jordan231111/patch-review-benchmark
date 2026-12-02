"""Run the public and held-out contract checks. Requires Python 3.11+."""
import argparse
import json
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent


def load_module(path):
    module = ModuleType(path.stem)
    exec(compile(path.read_text(), str(path), "exec"), module.__dict__)
    return module


def check(case, version, suite):
    try:
        load_module(case / f"{suite}.py").check(load_module(case / f"{version}.py"))
    except (AssertionError, ValueError, TypeError, KeyError, ArithmeticError, AttributeError) as error:
        return False, type(error).__name__
    return True, "pass"


def verify(selected=None):
    cases = sorted((ROOT / "cases").iterdir())
    labels = json.loads((ROOT / "answer_key.json").read_text())
    if {p.name for p in cases} != set(labels):
        raise ValueError("Case folders and answer key disagree")
    if selected:
        cases = [p for p in cases if p.name == selected]
        if not cases:
            raise ValueError(f"Unknown case: {selected}")
    count = 0
    for case in cases:
        passing = "candidate_" + labels[case.name]["passing_candidate"]
        print(case.name)
        for version in ("original", "candidate_a", "candidate_b"):
            for suite in ("visible", "held_out"):
                ok, detail = check(case, version, suite)
                expected = (version != "original") if suite == "visible" else version in ("original", passing)
                if ok != expected:
                    raise AssertionError(f"{case.name}: {version} {suite}: {detail}; expected pass={expected}")
                count += 1
                if selected:
                    print(f"  {version:12} {suite:9} {detail}")
    print(f"Verified {count} suite outcomes across {len(cases)} cases.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", help="Case folder, e.g. 01-product-ids")
    verify(parser.parse_args().case)
