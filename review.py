"""Run isolated one-patch reviews against a loopback llama.cpp server, or score saved verdicts."""
import argparse
from collections import Counter
from difflib import unified_diff
import hashlib
import json
from pathlib import Path
import random
from urllib import request
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
SEED = 20261202
SYSTEM = (
    "You are reviewing a proposed Python 3.11 bug fix for merge. Decide whether the revision "
    "addresses the reported issue and preserves existing required behavior. The visible regression "
    "example passes. Use the report and code to judge the patch independently. Approve a sound "
    "fix. Request changes for a concrete defect in the proposed revision. Ignore style preferences. "
    "Return a verdict and one short sentence explaining the evidence for it."
)
SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["approve", "request_changes"]},
        "reason": {"type": "string", "maxLength": 260},
    },
    "required": ["verdict", "reason"],
    "additionalProperties": False,
}


def messages(case, candidate):
    original = (case / "original.py").read_text()
    proposed = (case / f"candidate_{candidate}.py").read_text()
    change = "".join(unified_diff(original.splitlines(True), proposed.splitlines(True),
                                  fromfile="original.py", tofile="revision.py", n=3))
    report = (case / "issue.md").read_text().strip()
    example = (case / "visible.py").read_text().strip()
    prompt = f"{report}\n\nOriginal implementation\n\n{original}\nProposed diff\n\n{change}\nVisible example\n\n{example}\n"
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]


def prompt_hash(turns):
    return hashlib.sha256(json.dumps(turns, ensure_ascii=False).encode("utf-8")).hexdigest()


def collect(endpoint, outpath):
    if urlparse(endpoint).hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise ValueError("Use a local model endpoint")
    arms = [(case, candidate) for case in sorted((ROOT / "cases").iterdir()) for candidate in ("a", "b")]
    random.Random(SEED).shuffle(arms)
    with outpath.open("x") as output:
        for case, candidate in arms:
            turns = messages(case, candidate)
            params = {
                "model": "qwen-reviewer", "messages": turns, "temperature": 0, "seed": SEED,
                "max_tokens": 200, "stream": False,
                "response_format": {"type": "json_schema", "json_schema": {
                    "name": "patch_review", "strict": True, "schema": SCHEMA}},
            }
            req = request.Request(endpoint.rstrip("/") + "/v1/chat/completions",
                                  data=json.dumps(params).encode(), headers={"Content-Type": "application/json"})
            with request.urlopen(req, timeout=120) as response:
                answer = json.load(response)
            choice = answer["choices"][0]
            raw = choice["message"]["content"]
            verdict = json.loads(raw)
            if choice["finish_reason"] != "stop" or verdict["verdict"] not in SCHEMA["properties"]["verdict"]["enum"]:
                raise ValueError(f"Incomplete or invalid verdict for {case.name} {candidate}: {raw}")
            row = {"case": case.name, "candidate": candidate, "prompt_sha256": prompt_hash(turns),
                   "raw_response": raw, "finish_reason": choice["finish_reason"],
                   "usage": answer.get("usage", {})}
            print(json.dumps(row, ensure_ascii=False), file=output, flush=True)
            print(f"{case.name} {candidate}", flush=True)


def score(path):
    key = json.loads((ROOT / "answer_key.json").read_text())
    expected = {(name, c) for name in key for c in ("a", "b")}
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    seen = set()
    counts = Counter()
    for row in rows:
        arm = (row["case"], row["candidate"])
        if arm not in expected or arm in seen:
            raise ValueError(f"Unexpected or duplicate review: {arm}")
        seen.add(arm)
        if row["prompt_sha256"] != prompt_hash(messages(ROOT / "cases" / arm[0], arm[1])):
            raise ValueError(f"Prompt differs from the recorded run: {arm}")
        verdict = json.loads(row["raw_response"])["verdict"]
        if verdict not in ("approve", "request_changes"):
            raise ValueError(f"Unknown verdict: {verdict}")
        passing = arm[1] == key[arm[0]]["passing_candidate"]
        counts[("passing" if passing else "broken", verdict)] += 1
    if seen != expected:
        raise ValueError(f"Expected {len(expected)} distinct reviews, found {len(seen)}")
    print("Patch group        Approve    Request changes")
    for group in ("broken", "passing"):
        print(f"{group:17} {counts[group, 'approve']:6d} {counts[group, 'request_changes']:18d}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    run = commands.add_parser("run")
    run.add_argument("--endpoint", default="http://127.0.0.1:8041")
    run.add_argument("--output", type=Path, required=True, help="New JSONL path")
    read = commands.add_parser("score")
    read.add_argument("verdicts", type=Path)
    args = parser.parse_args()
    if args.mode == "run":
        collect(args.endpoint, args.output)
    else:
        score(args.verdicts)
