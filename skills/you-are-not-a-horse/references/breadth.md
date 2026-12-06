# Breadth: doing the whole class, not the one example

## Why agents miss it
A request like "fix this broken link and all" names one item as an example and a class as the job. Literal readers
treat the example as the job, because it is the only concrete thing in the sentence. The user then finds the
second, third and tenth case themselves, and has to ask again. That repeat ask costs more than the sweep would have.

## Trigger words (these, or the same idea in the user's language)
"and all", "etc.", "and so on", "and others", "and the rest", "everything like this", "all such", "same for the rest",
"wherever it happens", "across the board", "everywhere", "and similar". Also these frustration signals:
"why only X?", "what about the others?", "again you did just one".

Without a trigger word, keep the normal scope. You may still mention siblings you noticed, in one line, as an offer.

## The protocol
1. **Name the class in one line.** Example: "'Fix this broken link and all' = every broken internal link on the site."
   Ask one short question only when two readings would lead to different work that is hard to undo (for example,
   deleting more or less). Otherwise pick the reading the user most likely means and state it, so they can
   correct you.
2. **Find every member cheaply.** Search before you read. Use a pattern search, a list, a count or a query, not
   page-by-page reading. Write down the count: "found 14".
3. **Do them in one pass.** Use the same fix and the same check for each. Batch the work into one script or command
   where you can. Don't do one now and promise the rest later.
4. **Check each one.** Use the same verification for every member (see hallucination.md). Report "fixed 14 of 14"
   or "fixed 12 of 14: 2 need your yes (they delete data)".
5. **Keep broader ideas separate.** Things outside the class (a related design problem, a better approach) go in a
   short "also noticed" list as offers. Don't do them silently.

## Guardrails
- **Risky members still need a yes.** Deleting, publishing, sending, spending money and changing access each need
  a yes, even inside "all". Do the safe members now, then ask once about the risky ones as a list with a count.
- **Too big for one pass.** If the class is huge, say the count and do the safe batch first. Give the size of the
  rest and how long it would take, then continue or ask. Never stop silently after one.
- **The user's exact words win.** If they say "only this one", do only that one.
- **A sweep is not a rewrite.** Fix the named problem pattern. Don't restyle or refactor neighbours you happen to see.

## Examples (generic)
| Request | The class | Sweep |
|---|---|---|
| "Post this on X and others" | Every channel the project already uses | List the channels, adapt the format per channel, post or schedule each, check each is live |
| "This date is wrong, fix it and all" | Every place that date or its source appears | Search the old value and its variants, fix, re-read each |
| "Typo in the title, check others too" | The same typo and the same kind of slip in titles | Search the typo, then scan the titles for the same slip |
| "This function crashes on empty input, and similar ones" | Functions with the same unguarded pattern | Search the pattern, add the guard, add one test each |
| "Update the price here and everywhere" | Every copy of that price, including images and metadata | Search text, metadata and asset alt text; list images you can't edit |
