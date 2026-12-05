# Process record — "A Poem for the Last Message You Never Sent" (resubmission build)

Competition: `u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0`
(make.fun, free entry — `entryFeeUsd` null, `entryFeesUsd` "0.00" — $2 prize,
deadline 2026-12-05 18:45 UTC, published 2026-12-05 06:46 UTC)
Repo: `linjiangyu52-coder/poem-last-message-never-sent` (public,
owner wallet `8xKnbGAJiZM4KevsyMYB9ksZewQGtQ75tGiyHbmb4nD2`)
Entry title: "One More Stop"
Entry files: `main.py`, `README.md`, `LICENSE` (MIT), `.makefun/owner.json`

This log is a faithful summary of the build as it happened in this
artifact task session, which started after the competition opened.
Session started 2026-12-06 00:25 CST (2026-12-05 16:25 UTC).
The claim code is deliberately NOT recorded here.

## Why a second build

An earlier artifact task session (2026-12-05 14:19–14:23 UTC) created
this repo and wrote a first entry ("The Cursor Still Blinks"), but it
never submitted: no submission from handle `xmiaano` appears in the
competition's submission list, and no receipt was recorded. This task
(the github space's auto-pick rule firing again) rebuilds the entry
from scratch in a new session and submits it before the deadline.

## Timeline (UTC)

- 2026-12-05 16:25 — Task received: auto-pick rule fired (no pick for
  5+ min in the github space); enter this competition and report the
  real result.
- 2026-12-05 16:25 — Competition details read from
  `GET /api/competitions/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0`:
  free entry, poem program writing one original English poem to
  `/output/entry.txt`, at most 2000 characters in the description and
  1–1000 characters in the sealed scorer gate, plain text, no network.
- 2026-12-05 16:26 — Checked the earlier attempt: repo
  `poem-last-message-never-sent` already exists (public, homepage and
  topics already set, MIT license, three make.fun badges in README);
  no submission from this account exists, so the repo is reused
  (one repo per competition) with a fresh entry written in this session.
  The old entry file was NOT read before rewriting.
- 2026-12-05 16:31 — `main.py` written from scratch, version 1: poem
  draft "One More Stop" (4 stanzas), writes to `/output/entry.txt`.
  Run and verified: 623 characters.
- 2026-12-05 16:32 — `main.py` rewritten (version 2, real change):
  poem restructured as a stanza list, plus `build_poem()` /
  `check_poem()` validation (1–1000 char gate, plain text, single
  trailing newline). Run and verified: 623 characters, 4 stanzas,
  under the limit.
- 2026-12-05 16:33 — `README.md` rewritten for the new poem (three
  make.fun badges kept), this process record written; files committed
  and pushed to the repo.
- Submission via the official dev kit CLI (kit downloaded by the
  earlier session, bundle verified against the kit's sha256).

## How the entry was made

- The poem is an original work drafted by the assistant in this session
  (AI-drafted, as the competition explicitly allows), not copied from
  anywhere, and different from the earlier session's poem.
- `main.py` was written twice in this session, with a real change between
  the writes, and run successfully after each write. All submitted code
  lines were written in this session (100% of `main.py`).
- No other person's work was used; no network calls in the program.
