#!/usr/bin/env python3
"""Check an Expedite LinkedIn / X draft against the house voice and the claims rules.

Standard library only. Usage:
    python3 -I check.py draft.txt --platform linkedin --author leeho
    python3 -I check.py thread.txt --platform x            # separate thread posts with a line of ---
    cat draft.txt | python3 -I check.py - --platform x

Exit 0 = PASS, 1 = REVIEW (warnings only), 2 = FAIL (fix before posting) or bad input.
"""
import argparse
import re
import sys

# Outcome promises and unapproved claims (see references/facts.md). Any hit is a FAIL.
CLAIMS = [
    (r"\bguarantee(d|s)?\b", "promises an outcome"),
    (r"\b100\s?%\s*(success|approval|approved)", "success-rate claim"),
    (r"\b(success|approval) rates?\b", "success-rate claim"),
    (r"\bnever (been )?(denied|rejected)\b", "promises an outcome"),
    (r"\bwe(?:'ll| will) get (you |your )?(a |the |your )?(visa|green card|approval)", "promises an outcome"),
    (r"\b(400|2,?000)\s?\+?\s*(o-1a\s*)?cases\b", "case-count claim not approved for social"),
    (r"\bwin your case\b", "promises an outcome"),
    (r"\bbacked by (openai|anthropic|sequoia|deepmind|mistral)", "investor claim needs founder confirmation"),
]

BANNED = [
    "game-changer", "game changer", "revolutioniz", "revolutionis", "unlock", "supercharg", "delve",
    "landscape", "navigate the complexities", "fast-paced world", "let that sink in", "here's the thing",
    "hot take", "excited to announce", "thrilled to announce", "seamless", "cutting-edge", "leverage",
    "utilize", "synergy", "best-in-class", "unpopular opinion", "humbled to",
]

# Human-writing rules (see references/human.md). Intensifiers and puffery are FAILs; density is a WARN.
INTENSIFIERS = r"\b(very|really|truly|incredibly|extremely|highly|deeply|hugely|massively|super|totally|absolutely|literally|actually|basically|essentially|simply|genuinely|seamlessly|effortlessly|significantly|remarkably|undeniably|ultimately)\b"
PUFFERY = r"\b(crucial|pivotal|vital|robust|comprehensive|innovative|vibrant|transformative|powerful|incredible|amazing|unparalleled|groundbreaking|game-changing|holistic|dynamic|meticulous\w*|tailored|bespoke|invaluable|unique|exceptional|world-class|state-of-the-art|ever-evolving|nuanced|multifaceted|testament|tapestry|showcas\w*|foster\w*|underscor\w*|bolster\w*|elevat\w*|empower\w*|streamlin\w*|harness\w*|embark\w*|realm|journey)\b"
AI_STRUCTURES = [
    (r"\bnot (just|only|merely) [^.?!\n]{1,60}[,;]? (but|it's|it is)\b", 'negative parallelism ("not just X, but Y"): say Y'),
    (r"\b(it|this)(?:'s| is) not (about )?[^.?!\n]{1,40}[.,;] (it|this)(?:'s| is)\b", 'negative parallelism ("it\'s not X. It\'s Y"): say Y'),
    (r"\b(serves|stands|acts|functions) as\b", 'copula dodge ("serves as"): use "is"'),
    (r",\s(highlighting|underscoring|emphasizing|ensuring|reflecting|showcasing|fostering|contributing to)\b", "trailing -ing commentary: cut it or make it a sentence"),
    (r"\b(in today's|in an era of|in a world where|at the end of the day|when it comes to|the reality is|make no mistake)\b", "stock framing phrase: cut it"),
    (r"\b(additionally|furthermore|moreover|in conclusion|notably|importantly)\b", "essay connector: cut it or use 'and', 'but', 'so'"),
    (r"\b(experts|observers|many|some) (say|argue|agree|believe)\b", "vague attribution: name the source or cut it"),
]

WEAK_CLOSERS = [r"\bthoughts\?\s*$", r"\bagree\?\s*$", r"follow for more", r"\bdm me\b"]

LEGAL_TERMS = r"\b(o-1a?|o-1b|eb-1a|eb-2|niw|h-1b|l-1|e-2|83\(b\)|uscis|irs|visa|green card|petition|vesting|safe|cap table|incorporat\w*|global talent|sponsor licen[cs]e)\b"
POLITICS = r"\b(trump|biden|harris|democrats?|republicans?|maga|administration's|white house)\b"
NAMED_FIRMS = r"\b(cooley|fragomen|latham|bal|white & case|clifford chance|harvey|alma|legalos|boundless|deel|rippling)\b"
NEGATIVE = r"\b(bad|worse|worst|slow|overpriced|terrible|fail\w*|broken|incompetent|rip-?off)\b"
LY_OK = {"only", "hourly", "nationally", "internationally", "scholarly", "early", "family", "apply", "supply", "reply", "fly", "july", "italy", "likely", "daily", "weekly", "monthly", "quarterly", "yearly", "comply", "rally", "ally", "belly", "holy", "ugly", "silly", "jolly", "assembly", "anomaly", "elderly", "friendly", "costly", "timely", "lonely", "lovely", "orderly", "deadly", "worldly"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
CONTRACTION = re.compile(r"\b\w+n't\b|\b(it|that|there|we|you|they|i)'(s|re|ll|ve|d|m)\b", re.I)
EXPANDED = re.compile(r"\b(do not|does not|is not|are not|it is|that is|we are|you are|cannot|will not)\b", re.I)


def split_posts(text, platform):
    if platform == "x":
        parts = [p.strip() for p in re.split(r"^\s*---\s*$", text, flags=re.M)]
        return [p for p in parts if p]
    return [text.strip()]


def check(text, platform, author):
    fails, warns = [], []
    low = text.lower()

    if "—" in text:
        fails.append(f"em dash used {text.count(chr(0x2014))}x (use a comma, colon or full stop)")
    if "–" in text:
        warns.append("en dash used (fine for ranges like 5–10, otherwise replace)")

    for pat, why in CLAIMS:
        for m in re.finditer(pat, low):
            fails.append(f'claim: "{m.group(0)}" ({why}; see references/facts.md)')

    for w in BANNED:
        if w in low:
            fails.append(f'banned phrase: "{w}" (see references/voice.md)')

    hits = sorted(set(m.group(0) for m in re.finditer(INTENSIFIERS, low)))
    if hits:
        fails.append(f"intensifier adverb(s): {', '.join(hits)} (delete, or replace with a fact; see human.md)")
    hits = sorted(set(m.group(0) for m in re.finditer(PUFFERY, low)))
    if hits:
        fails.append(f"puffed-up word(s): {', '.join(hits)} (name the concrete thing instead)")
    for pat, why in AI_STRUCTURES:
        m = re.search(pat, low)
        if m:
            warns.append(f'{why}: "{m.group(0)}"')
    words = re.findall(r"[a-z']+", low)
    ly = [w for w in words if w.endswith("ly") and len(w) > 4 and w not in LY_OK]
    if words and len(ly) * 100 / len(words) > 1.5:
        warns.append(f"{len(ly)} -ly adverbs in {len(words)} words ({', '.join(sorted(set(ly))[:6])}): keep under ~1 per 100 words")
    triplets = re.findall(r"\b\w+, \w+,? and \w+\b", text)
    if len(triplets) > 1:
        warns.append(f"{len(triplets)} three-item lists: AI defaults to threes; make one of them two or four, or a sentence")

    if re.search(POLITICS, low):
        warns.append("political name or term: report the change, no opinions")

    for m in re.finditer(NAMED_FIRMS, low):
        window = low[max(0, m.start() - 80): m.end() + 80]
        if re.search(NEGATIVE, window):
            warns.append(f'"{m.group(0)}" appears near negative wording: never disparage a named firm')

    if re.search(r"\blaw firm\b", low):
        warns.append('"law firm": use counsel-approved wording for Expedite (see facts.md)')

    placeholders = re.findall(r"\{\{[^}]*\}\}", text)
    if placeholders:
        fails.append(f"{len(placeholders)} unfilled placeholder(s): {', '.join(placeholders[:3])}")

    legal = sorted(set(m.group(0) for m in re.finditer(LEGAL_TERMS, low)))
    if legal:
        warns.append(f"states legal topics ({', '.join(legal[:5])}): attorney review before posting")
        if author in ("company", "attorney") and "not legal advice" not in low and platform == "linkedin":
            warns.append('add "General information, not legal advice." at the end')

    for pat in WEAK_CLOSERS:
        if re.search(pat, low, flags=re.M):
            warns.append("weak closer (Thoughts? / Agree? / Follow / DM me): end on the practical answer or a specific question")

    if author == "attorney" and CONTRACTION.search(text) and EXPANDED.search(text):
        warns.append("mixes contractions and expanded forms: pick one for this post")

    posts = split_posts(text, platform)
    if platform == "linkedin":
        body = posts[0]
        first = body.splitlines()[0] if body else ""
        if len(first) > 140:
            warns.append(f"first line is {len(first)} chars (keep under ~140 to survive 'see more')")
        n = len(body)
        if n < 400:
            warns.append(f"{n} chars: short for LinkedIn (aim 600 to 1,300; company posts 400+)")
        elif n > 1600:
            warns.append(f"{n} chars: long for LinkedIn (aim 600 to 1,300)")
        if re.search(r"https?://|www\.", body):
            warns.append("link in the body: move it to the first comment")
        tags = re.findall(r"(?<!\w)#\w+", body)
        if len(tags) > 3:
            fails.append(f"{len(tags)} hashtags (max 3 on LinkedIn)")
        if EMOJI.search(body):
            warns.append("emoji in LinkedIn body text (house style: none)")
    elif platform == "x":
        for i, p in enumerate(posts, 1):
            if len(p) > 280:
                fails.append(f"X post {i} is {len(p)} chars (limit 280)")
            if len(re.findall(r"(?<!\w)#\w+", p)) > 1:
                warns.append(f"X post {i}: more than one hashtag")
            if len(EMOJI.findall(p)) > 1:
                warns.append(f"X post {i}: more than one emoji")
        if len(posts) > 1 and re.search(r"https?://|www\.", posts[0]):
            warns.append("link in the first post of a thread: move it to the last post")
        if len(posts) > 8:
            warns.append(f"{len(posts)} posts: long for a thread (aim 3 to 6)")
    elif platform == "caption":
        first = text.strip().splitlines()[0] if text.strip() else ""
        if len(first) > 125:
            warns.append(f"caption line 1 is {len(first)} chars (keep under ~125)")
        tags = re.findall(r"(?<!\w)#\w+", text)
        if len(tags) > 5:
            fails.append(f"{len(tags)} hashtags (Instagram allows 5)")

    return posts, fails, warns


def main():
    ap = argparse.ArgumentParser(description="Check an Expedite post against the house voice and claims rules.")
    ap.add_argument("input", help="draft file, or - for stdin")
    ap.add_argument("--platform", choices=["linkedin", "x", "caption"], default="linkedin")
    ap.add_argument("--author", choices=["company", "leeho", "tom", "attorney", "other"], default="company")
    args = ap.parse_args()
    try:
        text = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    except OSError as e:
        print(f"cannot read input: {e}", file=sys.stderr)
        return 2
    if not text.strip():
        print("empty draft", file=sys.stderr)
        return 2

    posts, fails, warns = check(text, args.platform, args.author)
    sizes = ", ".join(str(len(p)) for p in posts)
    print(f"EXPEDITE VOICE CHECK  platform={args.platform}  author={args.author}  posts={len(posts)}  chars={sizes}")
    print("-" * 78)
    for f in fails:
        print(f"FAIL  {f}")
    for w in warns:
        print(f"WARN  {w}")
    verdict = "FAIL" if fails else ("REVIEW" if warns else "PASS")
    print("-" * 78)
    print(f"{verdict}  ({len(fails)} fail, {len(warns)} warn)")
    return 2 if fails else (1 if warns else 0)


if __name__ == "__main__":
    sys.exit(main())
