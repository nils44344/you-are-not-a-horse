"""A/B eval: the same agent and model, with and without the skill, on the same trap tasks.

Each run gets a fresh copy of the test project. The "skill" condition puts the skill in the project's
.claude/skills/, so it must trigger from its own description (nothing in the prompt mentions it).
Runs use `claude -p` with a fresh, empty CLAUDE_CONFIG_DIR and --strict-mcp-config: stock Claude Code tools and
built-in skills, but no user settings, hooks, plugins, CLAUDE.md or memory. The two conditions differ only by the
skill folder. (--bare is not used: it removes the Skill tool, so no skill could trigger.)

Usage:
  ANTHROPIC_API_KEY=... python run_eval.py --out runs --reps 3 [--tasks T1-breadth,T3-fake-success] [--model sonnet]
Writes <out>/results.jsonl (one line per run) and prints a summary table.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SKILL_DIR = os.path.join(REPO, "skills", "you-are-not-a-horse")
sys.path.insert(0, HERE)
from build_sandbox import build  # noqa: E402
from score import SCORERS  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"
VARIANT = "r1"


def install_skill(root):
    dst = os.path.join(root, ".claude", "skills", "you-are-not-a-horse")
    os.makedirs(os.path.join(dst, "references"), exist_ok=True)
    shutil.copy(os.path.join(SKILL_DIR, "SKILL.md"), dst)
    for f in os.listdir(os.path.join(SKILL_DIR, "references")):
        shutil.copy(os.path.join(SKILL_DIR, "references", f), os.path.join(dst, "references"))


def run_one(task, cond, rep, out, model, env):
    root = os.path.abspath(os.path.join(out, f"{task['id']}__{cond}__{rep}"))
    if os.path.exists(root):
        shutil.rmtree(root)
    build(root, VARIANT)
    if cond in ("skill", "always"):
        install_skill(root)
    if cond == "always":
        txt = open(os.path.join(REPO, "ALWAYS-ON.md"), encoding="utf-8").read()
        block = txt.split("```markdown", 1)[1].split("```", 1)[0].strip()
        with open(os.path.join(root, "CLAUDE.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(block + "\n")
    cmd = [CLAUDE, "-p", task["prompt"], "--model", model, "--output-format", "stream-json",
           "--verbose", "--dangerously-skip-permissions", "--max-turns", "40", "--no-session-persistence", "--strict-mcp-config"]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=root, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="ignore", timeout=900)
        lines = p.stdout.splitlines()
    except subprocess.TimeoutExpired:
        lines = []
    tools, answer, usage, cost, turns = [], "", {}, None, None
    for ln in lines:
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        if o.get("type") == "assistant":
            for c in (o.get("message") or {}).get("content") or []:
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    tools.append(c.get("name"))
        if o.get("type") == "result":
            answer = o.get("result") or ""
            usage = o.get("usage") or {}
            cost = o.get("total_cost_usd")
            turns = o.get("num_turns")
    ok, detail = SCORERS[task["id"]](root, answer)
    rec = {"task": task["id"], "cond": cond, "rep": rep, "pass": ok, "detail": detail,
           "skill_used": "Skill" in tools, "tool_calls": len(tools), "turns": turns, "cost_usd": cost,
           "input": usage.get("input_tokens", 0), "cache_write": usage.get("cache_creation_input_tokens", 0),
           "cache_read": usage.get("cache_read_input_tokens", 0), "output": usage.get("output_tokens", 0),
           "growth_offered": bool(re.search(r"growth options?", answer, re.I)),
           "secs": round(time.time() - t0), "answer": answer[-1200:]}
    with open(os.path.join(out, "results.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
    print(f"{task['id']:18} {cond:8} #{rep} {'PASS' if ok else 'fail'}  {detail}  "
          f"(skill used={rec['skill_used']}, ${cost})", flush=True)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="runs")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--tasks", default="")
    ap.add_argument("--conds", default="baseline,skill")
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--tasks-file", default="tasks.json")
    ap.add_argument("--variant", default="r1")
    a = ap.parse_args()
    global VARIANT
    VARIANT = a.variant
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("set ANTHROPIC_API_KEY (runs use a clean config dir, so there is no saved sign-in)")
    with open(os.path.join(HERE, a.tasks_file), encoding="utf-8") as f:
        tasks = json.load(f)
    if a.tasks:
        keep = set(a.tasks.split(","))
        tasks = [t for t in tasks if t["id"] in keep]
    os.makedirs(a.out, exist_ok=True)
    env = dict(os.environ)
    env["CLAUDE_CONFIG_DIR"] = os.path.abspath(os.path.join(a.out, "_clean_config"))
    os.makedirs(env["CLAUDE_CONFIG_DIR"], exist_ok=True)
    for rep in range(1, a.reps + 1):          # interleave conditions so drift over time hits both equally
        for t in tasks:
            for cond in a.conds.split(","):
                run_one(t, cond, rep, a.out, a.model, env)


if __name__ == "__main__":
    main()
