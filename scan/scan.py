"""Scan top GitHub repos with the y2038 rules. Resumable; one clone on disk at a time."""
import argparse
import json
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "results"
LANGS = ["python", "java", "go", "javascript", "typescript"]
EXCLUDES = ["node_modules", "vendor", "third_party", "dist", "build", "venv", ".venv", "test", "tests", "testdata", "__tests__", "*_test.go", "*.min.js"]


def sh(*cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, check=False, **kw)


def top_repos(lang, n):
    r = sh("gh", "search", "repos", "--language", lang, "--sort", "stars", "--limit", str(n),
           "--json", "fullName,size,stargazersCount")
    return json.loads(r.stdout or "[]")


def scan(repo, workdir):
    dest = workdir / "repo"
    shutil.rmtree(dest, ignore_errors=True)
    if sh("git", "clone", "-q", "--depth", "1", f"https://github.com/{repo}.git", str(dest), timeout=600).returncode:
        return None, []
    sha = sh("git", "-C", str(dest), "rev-parse", "HEAD").stdout.strip()
    cmd = ["semgrep", "--config", str(ROOT / "rules"), "--json", "-q", "--metrics", "off",
           "--timeout", "10", "--max-target-bytes", "1000000"]
    for e in EXCLUDES:
        cmd += ["--exclude", e]
    res = json.loads(sh(*cmd, str(dest), timeout=1800).stdout or '{"results": []}')["results"]
    rows = []
    for x in res:
        path = pathlib.Path(x["path"])
        lines = path.read_text(errors="ignore").splitlines()
        ln = x["start"]["line"]
        lo = max(ln - 15, 1)
        rows.append({
            "repo": repo, "sha": sha, "path": str(path.relative_to(dest)), "line": ln,
            "rule": x["check_id"].split(".")[-1], "severity": x["extra"]["severity"],
            "message": x["extra"]["message"], "code": lines[ln - 1].strip() if ln <= len(lines) else "",
            "context": "\n".join(f"{i}: {l}" for i, l in enumerate(lines[lo - 1:ln + 15], lo)),
        })
    shutil.rmtree(dest, ignore_errors=True)
    return sha, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-lang", type=int, default=50)
    ap.add_argument("--max-mb", type=int, default=300)
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    done_f, find_f = OUT / "scanned.jsonl", OUT / "findings.jsonl"
    done = {json.loads(l)["repo"] for l in done_f.open()} if done_f.exists() else set()
    work = pathlib.Path(tempfile.mkdtemp(prefix="y2038-"))
    try:
        for lang in LANGS:
            for r in top_repos(lang, a.per_lang):
                repo = r["fullName"]
                if repo in done:
                    continue
                status, n = "skipped-size", 0
                if r["size"] <= a.max_mb * 1024:
                    try:
                        sha, rows = scan(repo, work)
                    except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
                        sha, rows = None, []
                        print(f"  error {repo}: {type(e).__name__}")
                    status, n = ("ok" if sha else "clone-failed"), len(rows)
                    with find_f.open("a") as f:
                        f.writelines(json.dumps(x) + "\n" for x in rows)
                with done_f.open("a") as f:
                    f.write(json.dumps({"repo": repo, "lang": lang, "stars": r["stargazersCount"], "status": status, "findings": n}) + "\n")
                done.add(repo)
                print(f"{lang:10} {repo:45} {status:12} {n}", flush=True)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
