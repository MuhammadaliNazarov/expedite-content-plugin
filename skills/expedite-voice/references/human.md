# Write like a person

Every Expedite post is drafted by a model and has to read as if a senior attorney wrote it on a
Tuesday morning. These rules come from Wikipedia's "Signs of AI writing" field guide (WikiProject AI
Cleanup), ghostwriter editing checklists (Taplio, Reepl, IONOS, Lilach Bullock) and prompt guides
(Surfer, AirOps, The Algorithmic Bridge), collected 27 Oct 2026. `tools/check.py` enforces the
mechanical ones; the rest are on you.

## 1. Adjectives and adverbs: earn every one

Most adjectives and adverbs in AI drafts are padding. A person writing fast uses nouns and verbs.

- **Delete intensifiers.** very, really, truly, incredibly, extremely, highly, deeply, simply,
  actually, basically, genuinely, significantly, ultimately. The sentence is stronger without them.
  `check.py` fails the post if one is present.
- **Replace an adjective with the fact behind it.** Not "a fast process", but "about 14 days to file".
  Not "affordable", but "$450". Not "experienced attorneys", but "attorneys from Cooley and Fragomen".
- **One adjective per noun, at most.** Never stack ("a simple, clear, predictable fee"). Pick the one
  the reader would argue with, or none.
- **Cut -ly adverbs that modify a verb you could change.** "quickly filed" becomes "filed in 14 days";
  "carefully reviewed" becomes "reviewed by a senior attorney". Keep under about 1 per 100 words.
- **No puffery.** crucial, pivotal, vital, robust, comprehensive, innovative, powerful, seamless,
  transformative, tailored, invaluable, unique, journey, realm, testament, showcase, foster,
  underscore, elevate, empower, streamline. If something matters, show the consequence instead
  ("miss it and you owe tax every time your shares vest").

## 2. Structures that give AI away

- **Negative parallelism.** "It's not just X, it's Y", "not X, but Y", "no X, no Y, just Z". State Y.
  (The house pattern "That version is not wrong. It is just incomplete." is allowed once in a while,
  because it corrects a real belief. Don't use it as a reflex.)
- **The reflex triplet.** Models list things in threes. Use the real number of items. If you have three,
  fine, but not three triplets in one post.
- **Copula dodges.** "serves as", "stands as", "acts as", "represents", "boasts". Write "is" or "has".
- **Trailing -ing commentary.** ", highlighting the importance of...", ", ensuring that...". Cut it.
- **Essay connectors.** Additionally, Furthermore, Moreover, Notably, In conclusion. Use and, but, so,
  or nothing.
- **Stock framings.** "In today's...", "In a world where...", "When it comes to...", "The reality is...".
- **Vague attribution.** "Experts say", "many founders believe". Name who, or say "we see".
- **Upbeat wrap-up.** Don't end with a moral or a forecast ("The future of legal is here."). End on the
  practical answer or a specific question.
- **Over-formatting.** No bold in LinkedIn posts, no emoji bullets, no headings, no arrows (→).
  Lists only when the items are really parallel.

## 3. Rhythm

- **Vary sentence length on purpose.** A 4-word sentence next to a 25-word one. `humanize.py` flags
  uniform length; when it does, split one sentence and let another run.
- **Start some sentences with And, But or So.** People do.
- **Allow a fragment.** "No extension." "Fourteen days." Once or twice per post.
- **Contractions** in company and founder posts (don't, it's, we're). Formal attorney posts may skip
  them, but never mix.

## 4. Content only a person has

Voice training changes word choice, not knowledge. What makes a post feel human is something a model
could not have known:

- A specific situation, deadline, document or country, not a category.
- The author's own view, which they would defend in the comments.
- A detail from this week: an event, a question someone asked, a number from the site.
- Never invent any of these. Write `{{fill}}` and ask. An invented anecdote is worse than none.

## 5. The edit pass (in this order)

1. Read the draft aloud, or as if you were saying it to a founder across a table. Anything you
   wouldn't say, rewrite.
2. Delete every adjective and adverb, then put back only the ones the post breaks without.
3. Swap each abstract noun for the concrete one (a "solution" is an O-1A petition).
4. Cut the first sentence if the second one is a better opener. Cut the last sentence if it is a summary.
5. Run `tools/check.py`, then `<plugin>/skills/expedite-voice/tools/humanize.py --report`. Fix every FAIL and
   every structural tell.
6. Check every number against `facts.md`.
