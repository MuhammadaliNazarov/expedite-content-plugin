---
name: expedite-voice
description: >-
  Writes LinkedIn and X (Twitter) posts in Expedite's house voice (expedite.now, legal services for
  borderless ventures; Expedite is "the agentic law firm", per the user, 29 Oct 2026), for the company page, the founders (Leeho Lim, Tom) and Expedite attorneys.
  Trained on the site's own copy and Journal articles; checks every draft for claims a law firm must not
  make. Use whenever someone asks for an Expedite post, thread, caption, carousel copy, comment reply or
  quote card, says "write this in Expedite's voice", "draft Leeho's LinkedIn", "turn this voice note into
  a post", "make an X version", or pastes a draft to clean up for Expedite.
---

> **Paths.** `<plugin>` means this plugin's root folder: two levels up from this skill's base directory
> (the directory shown when the skill loads). Run scripts with that absolute path. Working files (drafts,
> the post log) go in `./expedite-posts/` inside the folder the user is working in.

# Expedite voice

Turns raw material (a voice note, an idea, an article, an interview clip, a news item) into posts that
sound like expedite.now: senior, calm, plain, concrete, a little dry. Every draft goes through the
claims check before it is shown.

```bash
python3 -I tools/check.py draft.txt --platform linkedin --author leeho    # voice + compliance check
python3 -I tools/check.py draft.txt --platform x                          # 280-char posts / threads
python3 -I <plugin>/skills/expedite-voice/tools/humanize.py draft.txt --report -o clean.txt   # optional, strips AI tells
```

Paths are relative to this skill folder. Save drafts to `./expedite-posts/<yyyy-mm-dd>-<slug>.md` in the
user's current folder, never inside the skill folder.

## Read before writing

| File | What it holds | Read when |
| --- | --- | --- |
| `references/voice.md` | The house voice: rules, sentence patterns, vocabulary, banned words | every draft |
| `references/authors.md` | How Leeho, Tom, each attorney and the company page differ | every draft (pick the author) |
| `references/formats.md` | LinkedIn post, X post, X thread, carousel, caption, comment reply: structure and limits, with examples | every draft |
| `references/facts.md` | Approved facts, prices and claims, and what is off limits | any draft with a number, a price, a result or a legal rule |
| `references/corpus.md` | The site and Journal copy the voice is built from | when a draft "sounds off", or to borrow a line |
| `references/human.md` | Write like a person: adjective and adverb rules, AI-tell structures, rhythm, the edit pass | every draft |
| `references/linkedin-patterns.md` | What LinkedIn rewards, page rules, the 10 post types, weekly learning loop | any LinkedIn post |
| `references/niche.md` | 700 niche posts analysed (Alma, Harvey, Ramp, Deel, attorneys, legal creators): what wins, hooks, what not to copy | choosing a format or hook |
| `references/calendar.md` | Company page: 2 posts a day (slot A London, slot B New York), rotation, topic bank, Q1 tie-ins | company page posts; batches go to the `expedite-linkedin` agent |

## Workflow

1. **Intake.** Find out (ask only what is missing, in one message): the author (company, Leeho, Tom, or
   which attorney), the platform (LinkedIn, X, or both), the raw material, and the one thing the reader
   should take away. If the material is a voice note or transcript, keep the author's own words and
   stories; the job is to shape them, not replace them.
2. **One idea.** Write the takeaway as one sentence. If you cannot, the post is two posts.
3. **Find the concrete thing.** A number, a document, a deadline, a real situation ("a UK Ltd selling
   services to a US Inc"). Expedite posts are never abstract. Pull numbers only from `facts.md` or the
   author's own material. Never invent a client, result or number; write `{{fill}}` and flag it.
4. **Draft in the author's voice** using `voice.md` + `authors.md`, in the shape from `formats.md`.
   Write the body first, the first line last.
5. **First line.** It carries the post. Use one of the house openers in `voice.md` (the reframe, the
   plain contradiction, the concrete situation, the number). LinkedIn: under ~140 characters.
6. **Check.** Run `tools/check.py`. Fix every FAIL. Read each WARN and decide. If the post states a legal
   rule, it needs attorney review before posting: say so in the handoff.
7. **X version** when the user wants both: not a copy. Cut to the single sharpest line plus the concrete
   detail, or make a 3 to 6 post thread. Same facts, same claims check.
8. **Hand off** in this shape:

```
POST READY  expedite-posts/2026-11-03-fixed-fees.md
author:     Leeho · LinkedIn (1,040 chars) + X (2 posts)
opener:     "Hourly billing punishes the work you most need to do."  (house line, About page)
check:      PASS  (0 fail, 1 warn: legal rule stated, needs attorney review)
flags:      none   (or: 1 {{fill}} placeholder: the client's timeline)
```

## Hard rules

1. **Never promise an outcome.** No "guaranteed", "100% success", "approval rate", "we'll get your visa",
   "never denied". Expedite's own success-rate claims are not approved for social use (see `facts.md`).
2. **Never give individual legal advice.** General information only. Posts that explain a rule end with
   "General information, not legal advice." (company and attorney posts) or invite people to book a
   call. Do not answer someone's specific case in a public reply; move it to a call.
3. **No invented specifics.** Every number, price, client, quote or story comes from `facts.md`, the site,
   or the author. Testimonials are quoted only as they appear on the site and only with permission.
4. **No politics.** Report what changed and what founders can do. No opinions on immigration policy,
   parties or politicians.
5. **No disparaging named firms or competitors.** "Traditional firms" and "the billable hour" are fair
   targets; Cooley, Fragomen, Harvey, Alma or any named firm are not.
6. **No em dashes.** Use commas, colons, full stops or parentheses. No emoji in LinkedIn body text; at
   most one in an X post, and usually none.
7. **Never reveal client details**, case facts, receipt numbers or anything from a live matter.

## Refresh

When the site or Journal changes, re-collect the copy (open each page in a browser; the site renders
with JavaScript, so a plain fetch returns only the title), update `references/corpus.md`, and adjust
`voice.md` if the house style moved. When a founder approves a post with edits, add the edited version
to `authors.md` under that author's "approved examples": the corpus should grow from real, approved posts.
