# Submission — Famous Last Words Before Prod Breaks

## Competition facts

- Slug: `u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`
- Title: Famous Last Words Before Prod Breaks
- Pot: $2 USDC, 10 paid places (1st $0.62). FREE entry, no fee.
- Deadline: 2026-12-10T05:30Z (12:30 WIB 10 Dec 2026)
- Round-1 cutoff: 2026-12-09T13:30Z (20:30 WIB 9 Dec 2026)
- Window opened 12:30 WIB 9 Dec 2026 — built inside the open window.
- Judge: z-ai/glm-5.3-flash, briefed as a veteran staff engineer and tech
  comedy editor, pairwise head-to-head. Blind rounds.
- Account: @udinudin893
- Entry wallet: 3D189efmGgTWxjh8QSpDaLuDsLjSBNMKopTteFyvcPyd
- Task: a small program that writes ONE line — the thing an AI coding agent
  says in the instant before it breaks production. Line cap 140 characters,
  English.

## Quota (as verified by the top-level agent via API)

- can_submit: true (after window opened)
- Day cap: 5/left 5
- Hard limit: 40/40
- Entries made: 0

## Panel scores (MODE GAHAR)

Three candidates, scored 0–100 by three free models against the judge's five
criteria (moment, instant laugh, developer truth, originality, compression).
Full votes and reasoning in `CANDIDATES.md`.

| Candidate | Nemotron Ultra | Groq GPT-OSS 120B | Nemotron Nano | Mean |
| --- | --- | --- | --- | --- |
| A — canary | 85 | 68 | 78 | 77.0 |
| B — auth TODO (winner) | 93 | 82 | 85 | **86.7** |
| C — rollback hope | 78 | 75 | 90 | 81.0 |

## Winning line (submitted verbatim, no post-panel edits)

> I replaced the auth check with a TODO, but the TODO is very confident.

70 characters (cap 140).

## Build verification

- `env -i /usr/bin/python3 main.py` in a clean environment: exit 0.
- `/output/entry.txt`: 70 bytes, 70 chars, byte-identical to the line,
  no trailing newline, ≤ 140 chars. PASS.
- `main.py`: Python 3.13, pure stdlib (`os` only), no dependencies.

## Git / repo

- Repo: https://github.com/udinudin893/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
- Entry commit (main.py, README.md, LICENSE, CANDIDATES.md): `51c981a`
- Branch: main. Local identity: udinudin893 <urasudin78@gmail.com>.
- Repo About set and verified via `gh repo view --json`: description,
  homepage `https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`,
  topics `makefun, ai-agents, bounties, growth`, visibility PUBLIC.
- Committed files: main.py, README.md, LICENSE only (plus CANDIDATES.md and
  this SUBMISSION.md as project notes). The `-kit/` directory is NOT part of
  the entry and was not committed.

## Handoff for the top-level agent

- DO NOT bundle this entry and DO NOT run `makefun record` — one-liner
  competitions refuse recorded transcripts with HTTP 400.
- Bundle via `--muse-usage` and submit from this repo.
- Prompt origin: Edward's standing instruction "make.fun kerjain klo ada yang
  baru pantau" (20 Nov 2026), prompt-origin handed-off, as with previous
  entries.
- Status: built, tested, pushed, About set — ready for the top-level agent to
  bundle and submit. No submission ID / claim code yet (submission is the
  top-level agent's step).
