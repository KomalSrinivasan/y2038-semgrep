"""LLM triage of y2038 findings with a hard USD cap. Resumable. Run: uv run --with anthropic python scan/triage.py"""
import argparse
import json
import os
import pathlib
import re
import sys
from concurrent.futures import ThreadPoolExecutor

OUT = pathlib.Path(__file__).resolve().parent.parent / "results"
MODEL = "claude-haiku-5-5"
PRICE_IN, PRICE_OUT = 0.10 / 1e6, 0.50 / 1e6  # USD per token, prompts under 100k

PROMPT = """You review static-analysis hits for Year 2038 bugs: Unix time stored in a signed 32-bit integer overflows at 2038-01-19 03:14:07 UTC.

Rule: {rule}
Rule message: {message}
Repo: {repo}  File: {path}  Line: {line}

```
{context}
```

Verdict "real" only if the flagged value is wall-clock Unix time (seconds or ms since 1970) AND it lands in a signed 32-bit type that is stored, sent, compared or used for logic.
Verdict "false_positive" if: not a timestamp, a duration or counter, a format the protocol fixes at 32 bits, a hash, or truly harmless.
Otherwise "unsure".

Reply with one JSON object only: {{"verdict": "real|false_positive|unsure", "impact": "<what breaks, max 15 words>", "reason": "<max 25 words>"}}"""


def key(f):
    return f"{f['repo']}:{f['path']}:{f['line']}:{f['rule']}"


def parse(text):
    m = re.search(r"\{.*\}", text, re.DOTALL)
    try:
        d = json.loads(m.group()) if m else {}
    except json.JSONDecodeError:
        d = {}
    if d.get("verdict") not in ("real", "false_positive", "unsure"):
        return {"verdict": "unsure", "impact": "", "reason": "unparsed", "raw": text[:300]}
    return d


def cost(usage):
    return usage.input_tokens * PRICE_IN + usage.output_tokens * PRICE_OUT


def check():
    assert parse('x {"verdict": "real", "impact": "a", "reason": "b"} y')["verdict"] == "real"
    assert parse("nope")["verdict"] == "unsure"
    assert parse('{"verdict": "maybe"}')["verdict"] == "unsure"
    class U: input_tokens, output_tokens = 1_000_000, 1_000_000
    assert abs(cost(U) - 0.60) < 1e-9
    print("check ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=float, default=3.0, help="hard USD cap for this run")
    ap.add_argument("--limit", type=int, default=0, help="max findings this run (0 = all)")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        return check()
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_CREDITS_API_KEY"])
    tri_f = OUT / "triage.jsonl"
    done = {json.loads(l)["key"] for l in tri_f.open()} if tri_f.exists() else set()
    todo, seen = [], set(done)
    for l in (OUT / "findings.jsonl").open():
        f = json.loads(l)
        if f["severity"] != "INFO" and key(f) not in seen:
            seen.add(key(f))
            todo.append(f)
    if a.limit:
        todo = todo[:a.limit]
    spent = 0.0
    print(f"{len(todo)} findings to triage, cap ${a.cap}")

    def one(f):
        r = client.messages.create(model=MODEL, max_tokens=1024, output_config={"effort": "low"},
                                   messages=[{"role": "user", "content": PROMPT.format(**f)}])
        text = "".join(b.text for b in r.content if b.type == "text")
        return f, parse(text), cost(r.usage)

    with ThreadPoolExecutor(8) as pool, tri_f.open("a") as out:
        # ponytail: batches of 8, so spend can pass the cap by at most 8 calls (~$0.002)
        for i in range(0, len(todo), 8):
            if spent >= a.cap:
                print(f"cap reached at ${spent:.4f}, stopping")
                break
            for f, v, c in pool.map(one, todo[i:i + 8]):
                spent += c
                out.write(json.dumps({"key": key(f), **v, "cost": c}) + "\n")
            out.flush()
            print(f"  {min(i + 8, len(todo))}/{len(todo)}  ${spent:.4f}", flush=True)
    print(f"spent ${spent:.4f}")
    summary()


def summary():
    import collections
    tri = {json.loads(l)["key"]: json.loads(l) for l in (OUT / "triage.jsonl").open()}
    finds = [json.loads(l) for l in (OUT / "findings.jsonl").open()]
    scanned = [json.loads(l) for l in (OUT / "scanned.jsonl").open()]
    by = {key(f): f for f in finds}
    lines = ["# Y2038 scan summary", "",
             f"Repos: {sum(s['status'] == 'ok' for s in scanned)} scanned, {len(scanned)} listed",
             f"Findings: {len(by)} unique ({sum(f['severity'] != 'INFO' for f in by.values())} WARNING)", "",
             "| Rule | Hits | real | unsure | false_positive |", "|---|---|---|---|---|"]
    for rule, n in collections.Counter(f["rule"] for f in by.values()).most_common():
        v = collections.Counter(tri[k]["verdict"] for k, f in by.items() if f["rule"] == rule and k in tri)
        lines.append(f"| {rule} | {n} | {v['real']} | {v['unsure']} | {v['false_positive']} |")
    lines += ["", "## Likely real", ""]
    for k, t in tri.items():
        if t["verdict"] == "real" and k in by:
            f = by[k]
            lines.append(f"- [{f['repo']} {f['path']}:{f['line']}](https://github.com/{f['repo']}/blob/{f['sha']}/{f['path']}#L{f['line']}) `{f['rule']}`: {t.get('impact', '')}")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT / 'summary.md'}")


if __name__ == "__main__":
    sys.exit(main())
