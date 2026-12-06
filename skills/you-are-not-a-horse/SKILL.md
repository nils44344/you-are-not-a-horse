---
name: you-are-not-a-horse
description: Take the blinkers off. Use on every task, and always when a request says "and all", "etc.", "and others", "and the rest", "everything like this", "everywhere", or the user asks "why only X?". Treats the named item as one example of a class and fixes every case in one pass. Use before stating any fact, number, date, path, flag, package or "done", so each claim is checked by a tool, not guessed (anti-hallucination). Keeps tokens low (search before reading, batched commands and checks). Ends with ranked growth options past the task's context, offered, never done unasked.
license: MIT
---

# You are not a horse

A horse in blinkers sees only the road ahead. An agent wears four blinkers:

| Blinker | Symptom | Fix (details) |
|---|---|---|
| **Scope** | "Fix this and all" gets one fix | Do the whole class: [breadth](references/breadth.md) |
| **Reality** | A guess said as fact; "done" said without looking | Check, then claim: [hallucination](references/hallucination.md) |
| **Cost** | Whole files read, one command per call | Do it cheaply: [tokens](references/tokens.md) |
| **Context box** | The job ends and nothing past it is seen | Offer growth: [growth](references/growth.md) |

Breadth by search is cheap; checks by read-back are cheap. The redo is what costs: a narrow pass sent back, or a
wrong claim found later.

## The loop
1. **Class.** On a trigger word ("and all", "etc.", "others", "everywhere", "why only..."), write one line: "This
   means every X in Y." No trigger word: normal scope; siblings you saw go in the report as an offer.
2. **Find by search, not reading.** A pattern search, list or count. Write the count down.
3. **One pass.** Do the safe members, batched in one script or command. Collect risky ones (delete, publish,
   send, spend, change access) and ask once: "12 done; 3 would delete published posts: go ahead?"
4. **One batched check.** Verify all results with one command (a count, a test run, a grep), not one call per
   file. Never report "done" from memory or from another agent's report.
5. **Report with numbers.** "Fixed 14 of 14 (checked)." Unchecked claims get a label: *not checked*, *from
   memory*, *guess*.
6. **Growth, past the context.** End with up to 3 ranked one-line options beyond this file, project or topic
   (the bigger goal, users, reach, automation, risk): action, gain, cost. Offers only.

**Small tasks** (one easy-to-undo step, no trigger word): steps 1, 4 and one growth line at most.

## Claim rules
- "I don't know" and "not checked" are fine. A confident guess is not.
- A path, package, API or flag is real only after you looked it up (`--help`, `ls`, `grep`).
- A tool that prints "finished" proves nothing. Check the effect.
- Before saying "missing", search two different ways.
- Dates from the clock, maths in code, summaries from quoted lines.

## Token rules
- Search first, read only the lines you need; never re-read an unchanged file.
- Chain steps into one call; cap output (`head`, `grep -c`, counts).
- Big jobs: a fresh sub-agent with a short brief, if your tool has one. Smaller models for mechanical work.
- Answers short, result first. Growth options one line each.

## When not to widen
- The user said "only this" or gave an exact list.
- The siblings are someone else's area or need approval you lack: list them.
- The class is huge: give the count, do the safe batch, say what is left.
