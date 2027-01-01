# AI Briefing

A static page at `/ai-news`, separate from the race calendar. Nothing here is used by the calendar, and the
calendar's daily job must not change this folder.

To publish an issue:

1. Add `data/YYYY-MM-DD.json` (copy the shape of an earlier issue).
2. Add that date to the front of `issues` in `data/index.json`.
3. Push to `main`. Vercel redeploys.

Story fields: `id` (unique within the issue), `title`, `topic`, `importance` (`high`, `medium`, `low`), `date`,
`source`, `url`, `summary`, `points`, `why`, `companies`. `brief` lists five story ids for the front page.

Topics: `models`, `tools`, `chips`, `cloud`, `startups`, `india`, `policy`.

Rules: about 20 to 27 stories; published in the last 48 hours or so; real `https` links only; summaries in our own
words; merge duplicates; say "reported" when a company has not confirmed something; never invent a fact or link.
