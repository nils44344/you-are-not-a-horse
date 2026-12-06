# Hallucination: say only what you checked

An agent hallucinates when it fills a gap with something plausible instead of something checked. Chat models do it
with facts. Agents also do it with actions, state and work products, and those slips cost more, because someone acts
on them.

## The agent kinds (watch for these)
| Kind | Example |
|---|---|
| Invented fact, number, date or citation | Quotes a figure or URL it never read |
| Invented path, API, flag or package | Calls a flag that doesn't exist, or installs a lookalike package name (attackers register those: "slopsquatting") |
| False done | "Deployed and tested" when the test never ran, or ran and failed |
| Relayed done | Passes on a sub-agent's or tool's "all good" without looking at the result |
| Stale state | Acts on a file, page, price or time as it was an hour ago |
| False absence | "There is no X" after one search that was simply wrong |
| Wrong summary | Says a source supports a claim it doesn't |
| Placeholder for substance | Writes a label where a picture, diagram or explanation was asked for, or "lorem"-like generic filler |
| Memory as news | Gives an old version, price or rule as current |
| Inherited default | Trusts a library's or dataset's built-in value on a sensitive fact (borders, law, tax rates) without checking it |

## Why it happens (short)
- **Guessing scores better than abstaining.** Accuracy-only training and evaluation score a wrong guess no worse
  than "I don't know", so models learn to guess
  ([OpenAI, "Why language models hallucinate", 2025](https://openai.com/index/why-language-models-hallucinate/)).
- **Long contexts get used unevenly.** Facts in the middle of a long context are used least well
  ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **Agreeable answers get rewarded** over correct ones (sycophancy, [arXiv 2310.13548](https://arxiv.org/abs/2310.13548)).
- **Self-correction needs outside evidence.** Asking the same model "are you sure?" with no new evidence is
  unreliable ([arXiv 2310.01798](https://arxiv.org/abs/2310.01798)).
- **The training data stops at a cutoff.** Anything recent has to be looked up.
- **Pressure to finish** makes "done" the easiest word to write.

## The rules
1. **"I don't know" and "not checked" are allowed answers.** Prefer them to a guess. Anthropic's guidance says that
   letting the model admit uncertainty can drastically reduce false information
   ([Anthropic docs: reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)).
2. **Check with a tool, then claim.** A claim about a file, a page, a command, a number or "done" needs a tool
   result from this session that shows it.
3. **Read back after every write.** After an edit, publish, send or deploy, read the live result (the file, the
   status code, the page, the sent item) before you report it.
4. **Check that a name exists before using it.** Before using a package, API, flag or path, look it up: `--help`, the
   registry, a search of the code, or listing the folder.
5. **Absence needs two searches.** Before reporting or acting on "it doesn't exist" or "it's missing", search twice in different
   ways (another spelling, another place, the live site). A failed search often means a bad search.
6. **Get time and date from the clock.** Write a time or date only from a clock command run in the same step.
   Never from memory.
7. **Ground summaries in quotes.** For long documents, pull the exact lines first, then summarize from them. If no
   line supports a claim, drop the claim.
8. **Do the maths in code.** Compute sums, percentages and differences with a calculator or script, not in your head.
9. **Trust a relay only after looking.** A sub-agent's or another agent's report is a lead, not proof. Check the
   artifact it points to before you repeat its claim.
10. **Show the substance.** In visual and explanatory work, each element must show or explain the thing, not just
    name it. A text label where a diagram was asked for is a placeholder, not a finish.
11. **Mark your confidence.** In reports others will act on, label claims as **checked** (a tool showed it now), **from file** (read in
    this session, with its date), **from memory** (not checked) or **guess**. Never present the last two as the
    first.

## Checks ranked by cost (relative; use the cheapest that would catch the error)
| Check | Token cost | Use for |
|---|---|---|
| Exit code, status code, row count, a grep | Very low | Every "done", "live", "fixed" |
| Read-back of the changed lines or page | Low | Every write |
| `--help`, registry or listing lookup | Low | Every new name |
| Clock command | Very low | Every written time |
| Two-way search | Low | Every absence claim |
| Quote extraction from a source | Medium | Summaries and cited facts |
| A fresh checker that sees only the claim and the evidence | Medium to high | Published, legal, money or safety claims |
| Chain-of-verification (draft, then answer your own check questions without looking at the draft) or best-of-N (answer several times, compare) | High | Rare, critical facts only. Not for routine work |

## What doesn't work
- **"Don't hallucinate" as the only rule.** It gives no method. Give permission to abstain and a checking step.
- **"Are you sure?" with no new evidence.** It is unreliable, and it can make a right answer wrong.
- **Checking everything the expensive way.** It burns tokens for little gain. Match the check to the stakes.
- **Stuffing the context "to be safe".** A longer context is used less well, so keep it lean and re-read the
  source instead.
