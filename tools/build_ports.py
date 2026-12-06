"""Build the copies for other agents from skills/you-are-not-a-horse/SKILL.md, so there is one source.

  AGENTS.md                              Codex, Cursor, Gemini CLI, Copilot, Windsurf, Aider, Zed (agents.md standard)
  .cursor/rules/you-are-not-a-horse.mdc  Cursor project rule, always applied

Usage: python tools/build_ports.py        (run after any edit to SKILL.md; --check exits 1 if a copy is stale)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "you-are-not-a-horse", "SKILL.md")
NOTE = "<!-- Built from skills/you-are-not-a-horse/SKILL.md by tools/build_ports.py. Edit that file, not this one. -->\n"


def body():
    text = open(SKILL, encoding="utf-8").read()
    text = text.split("---", 2)[2].lstrip("\n")          # drop the skill frontmatter
    # links to references: point at the repo path, so they still resolve from the repo root
    return re.sub(r"\]\(references/", "](skills/you-are-not-a-horse/references/", text)


def outputs():
    b = body()
    mdc = ("---\ndescription: Do the whole class on \"and all\", check before claiming done, save tokens, "
           "offer growth options after each task.\nalwaysApply: true\n---\n" + NOTE + b)
    return {os.path.join(ROOT, "AGENTS.md"): NOTE + b,
            os.path.join(ROOT, ".cursor", "rules", "you-are-not-a-horse.mdc"): mdc}


if __name__ == "__main__":
    stale = []
    for path, text in outputs().items():
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old != text:
            stale.append(os.path.relpath(path, ROOT))
            if "--check" not in sys.argv:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text)
    if "--check" in sys.argv and stale:
        sys.exit("stale: " + ", ".join(stale))
    print("built: " + (", ".join(stale) if stale else "nothing changed"))
