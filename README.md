# multi-agent-content-ops

A Claude Code agent team that runs content production for the brands of KNS Solutions and KANS Group, with a Chief of Staff orchestrator, specialist subagents, independent reviewer agents and hooks that inject the operating rules into every session.

This is the operating layer behind daily short-form video, carousels, weekly trend plans and a sales brief for the KANSIQ, BF Beauty Studio and KNS Solutions brands. It stages finished work for a human to approve; nothing publishes without the owner typing "post".

This team is one part of a larger system that also runs on Claude Projects, Cowork, ChatGPT, Codex and Gemini. The full map is in [ai-operating-system](https://github.com/katherinesetaro/ai-operating-system).

**Status:** in daily use since October 2026. The files here are cleaned versions of the production agents: brand-specific rules, sales data and internal review history were removed and replaced with templates in `brands/example-brand/`.

## Architecture

```
                         owner (approves, rejects, says "post")
                                        ^
                                        | 3-line report
                    +-------------------+-------------------+
                    |   Chief of Staff (main session skill)  |
                    |   concept gate . final gate . staging  |
                    +---+------+------+------+------+------+--+
                        |      |      |      |      |      |
                     Scout  Scribe  B-roll Builder Video  Publisher
                   research  copy  Sourcer render  Checker  package
                    (sonnet)(sonnet)(sonnet)(sonnet)(opus)  (sonnet)

  hooks:  SessionStart + UserPromptSubmit -> inject ALWAYS_LOADED / RULES_CHECKLIST / EVERY_MESSAGE
          PreToolUse (Bash) -> ffmpeg_guard blocks re-encoding a finished deliverable
  state:  WORK_BOARD.md (one row per job per day, proof file required) . USED.txt per brand
```

Key design decisions:

- **The orchestrator is the main session**, as a skill, because Claude Code subagents cannot launch other subagents.
- **Producers and reviewers are separate agents.** The Video Checker and Ambient Checker did not build the file and are told never to fix it, only to find what is wrong. Reviewers run on Opus; producers on Sonnet.
- **Gates move left.** The checker runs in SCRIPT MODE before any voice is paid for and in CLIP MODE before the render, so most failures cost nothing.
- **Bounded fix loops.** Up to 3 fix rounds, resuming the same builder agent so it keeps context; after that the job is left HELD with reasons, never shipped.
- **Every fact has a source and a date** (Fact Ledger in the Scribe, Verification Status in the Publisher, `SOURCES.md` per brand). Unverified claims are labeled and cut.
- **Small context returns.** The Scout returns one paragraph; the Builder and Sourcer reply in three lines and write details to files.
- **Proof over claims.** A job is done only when its proof file exists (`qa.txt` with `VERDICT: PASS`, a dated brief). A watchdog run checks the board and reports without restarting paid work.

## Contents

| Path | What it is |
|---|---|
| `skills/chief-of-staff/SKILL.md` | The orchestrator: roster, fixed 11-step workflow, concept and final gates, work board rules, 3-line report |
| `agents/scout-market-researcher.md` | Live-web research (Tavily first) returning one condensed paragraph |
| `agents/scribe-copywriter.md` | Scripts and copy with a Fact Ledger, voice markup and pacing rules |
| `agents/broll-sourcing-agent.md` | Licensed stock footage per beat: library first, segment-level checks (scene-cut detection, frame strips), grows the library |
| `agents/builder-video-producer.md` | Renders the vertical video from a story JSON; stages as HELD until the checker passes |
| `agents/video-qa-agent.md` | Independent PASS/FAIL review: spec, sync, pace (words per second), pitch range, safe box, claims, casting |
| `agents/ambient-qa-agent.md` | Independent review of long loop/stream files: spec gate, colour vs original, loop pulse, jumps |
| `agents/publisher-social-distribution.md` | Platform-native staging package; no posting tools |
| `agents/sales-desk-agent.md` | Weekly revenue brief from store and funnel data; drafts outreach, never sends |
| `hooks/ffmpeg_guard.py` | PreToolUse hook that blocks a full re-encode of a finished file (tested) |
| `hooks/settings.example.json` | Hook wiring for rule injection and the guard |
| `context/` | Templates for the injected rule files and the work board |
| `brands/example-brand/` | Templates for the per-brand files every agent reads |

## Install

Copy `agents/*.md` to `.claude/agents/`, `skills/chief-of-staff/` to `.claude/skills/`, merge `hooks/settings.example.json` into `.claude/settings.json`, and fill in `brands/<your-brand>/`. The render and loop tooling the agents call is in [short-form-video-pipeline](https://github.com/katherinesetaro/short-form-video-pipeline) and [seamless-loop-video](https://github.com/katherinesetaro/seamless-loop-video).

## Connectors used in production

Tavily (research), Shopify (store and analytics data for the sales desk), Composio (YouTube and Instagram, staging and approved posting only), Pixabay / Coverr / Unsplash APIs (stock footage), Fish Audio (voice), Modal (GPU jobs). Keys live in environment variables or a local `.env`; none are in this repository.

## License

MIT. See [LICENSE](LICENSE).
