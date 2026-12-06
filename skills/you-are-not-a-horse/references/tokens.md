# Tokens: do the whole job without burning the budget

## Where tokens actually go in an agent session
- **Context re-reading.** Every model call re-reads the whole conversation so far, cached or not. In long agent
  sessions this is usually the biggest cost by far. A 200k-token chat pays for 200k on every single call.
- **Tool output.** Big file reads, long command output, full web pages and screenshots land in the context and are
  re-read on every later call.
- **Output and thinking.** Long answers and long reasoning cost the most per token, but they are usually a smaller
  share of the total.

So the levers, biggest first: keep the context small, keep tool output small, then keep answers short.

## Habits
1. **Search, then read the part.** Use a pattern search to find the line, then read that range. Never read a whole
   large file to find one thing. Never read the same unchanged file twice.
2. **One command, not five.** Chain related shell steps into one call or one small script. Each extra call re-reads
   the whole context.
3. **Cap output at the source.** Pipe through head or tail, filter with grep, and ask for counts or summaries instead
   of full listings. Use half-size or cropped screenshots, and page text instead of screenshots when text is enough.
4. **Start fresh for big jobs.** If your tool allows it, run a large, separate job in a new session or sub-agent with a short brief and a
   hand-over file, instead of carrying a long chat into it. Write state to files, so a fresh start loses nothing.
5. **Use the cheapest capable model** (if you can choose). Mechanical work (search, list, convert, check) goes to a smaller model.
   Keep the strongest model for judgement and craft.
6. **Messages are for decisions.** Between agents or to the user, send a block, a miss or a decision, not "done,
   nothing needed". Log routine status in a file.
7. **Short answers.** Lead with the result. No recap of what the user just said, and no padding.

## Balancing with breadth and checking
- **Breadth is cheap when it is a search.** One pattern search over a project costs little. Reading every file
  costs a lot. Sweep with searches and counts, and read only the hits.
- **Checking is cheap when it is a read-back.** A status code, a grep, a row count or a test run costs little.
  Re-reasoning the whole task costs a lot. Choose the cheapest check that would catch the error (see
  hallucination.md, "Checks ranked by cost").
- **The real waste is the redo.** A narrow first pass that the user sends back, or a wrong claim that has to be
  fixed later, costs more than the sweep or check would have.
