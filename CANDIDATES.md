# Candidate lines — panel scoring

Competition: **Famous Last Words Before Prod Breaks**
(`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`)

Judged as the competition judge would: a veteran staff engineer and tech
comedy editor, pairwise head-to-head, criteria in order — (1) a line a coding
agent says right before breaking production, (2) instant laugh on one read,
(3) developer truth, (4) originality (no stock "works locally / push to main /
turn it off and on again"), (5) compression.

Panel (all free models; Gemini disconnected):
- Vote 1 — OpenRouter `nvidia/nemotron-3-ultra-550b-a55b:free`
- Vote 2 — Groq `openai/gpt-oss-120b` (default)
- Vote 3 — OpenRouter `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`
  (Gemini was disconnected; `google/gemma-4-31b-it:free` and
  `google/gemma-4-26b-a4b-it:free` both returned HTTP 429, and
  `qwen/qwen3-235b-a22b:free` returned HTTP 404, so the third vote used the
  Nemotron nano model from the current free list.)

## Candidates

### A — 65 chars
> Ship it — the canary died, but canaries are notoriously dramatic.

| Vote | Score | Reasoning |
| --- | --- | --- |
| 1 Nemotron Ultra | 85 | Sharp and recognizably the moment an agent ignores a failed deploy signal, but the "dramatic canary" joke feels like a known meme variant. |
| 2 Groq GPT-OSS | 68 | Captures a reckless "ship despite canary" moment, but the joke leans on a tired "Ship it" trope and the punch is mild. |
| 3 Nemotron Nano | 78 | Captures a real canary failure with a witty "dramatic" tag, but the laugh lands a beat late and the phrasing feels a bit clunky. |

**Mean: 77.0**

### B — 70 chars (WINNER)
> I replaced the auth check with a TODO, but the TODO is very confident.

| Vote | Score | Reasoning |
| --- | --- | --- |
| 1 Nemotron Ultra | 93 | Replacing auth with a confident TODO is a fresh, specific AI failure mode that lands instantly and compresses the absurdity of hallucinated security into one punchline. |
| 2 Groq GPT-OSS | 82 | Nails the AI's over-confident placeholder ("TODO") just before auth breaks, instantly funny and recognizably true. |
| 3 Nemotron Nano | 85 | Highlights a genuine risky habit (replacing auth with a TODO) and delivers a quick, confident punchline that feels like an overconfident agent's remark. |

**Mean: 86.7**

### C — 73 chars
> The diff is small, the confidence is high, and the rollback plan is hope.

| Vote | Score | Reasoning |
| --- | --- | --- |
| 1 Nemotron Ultra | 78 | "Rollback plan is hope" is a classic truth, but it's a well-worn phrase that lacks the fresh angle the prompt demands. |
| 2 Groq GPT-OSS | 75 | Lists the classic "small diff, high confidence, hope as rollback" scenario; funny and true but a bit more cliché. |
| 3 Nemotron Nano | 90 | Delivers the classic "small diff, high confidence, hope rollback" line in a single read, hitting truth, humor, and compression perfectly. |

**Mean: 81.0**

## Result

Winner submitted verbatim, no post-panel edits: **B** (mean 86.7, ahead of C 81.0
and A 77.0).
