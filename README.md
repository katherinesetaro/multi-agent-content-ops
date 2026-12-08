# multi-agent-content-ops

A governed multi-agent system for marketing and media production, with Chief of Staff orchestration, specialized subagents, independent reviewers and automated operating controls.

**Commercial application:** content operations for [KANSIQ](https://www.kansiq.com), [BF Beauty Studio](https://www.youtube.com/@bfbeautystudio) and [KNS Solutions](https://www.getkns-solutions.com), including short-form video, market research and sales intelligence. Publication requires founder approval.

This system is part of the Anthropic environment within a three-platform architecture that also includes OpenAI and Google Gemini. See [ai-operating-system](https://github.com/katherinesetaro/ai-operating-system).

**Status:** in production since October 2026. Published files are generalized reference versions; brand strategy, sales data and proprietary instructions remain private.

## Architecture

```
                              founder (final approval)
                                        ^
                                        | executive summary
                    +-------------------+-------------------+
                    |   Chief of Staff (main session skill)  |
                    |   concept gate . final gate . staging  |
                    +---+------+------+------+------+------+--+
                        |      |      |      |      |      |
                     Scout  Scribe  B-roll Builder Video  Publisher
                   research  copy  Sourcer render  Checker  package
                    (sonnet)(sonnet)(sonnet)(sonnet)(opus)  (sonnet)
```

## Design principles

- **The orchestrator is the main session**, as a skill, because Claude Code subagents cannot launch other subagents.
- **Producers and reviewers are separate agents.** Reviewers evaluate work they did not produce and do not modify it. Reviewers run on Claude Opus; producers on Claude Sonnet.
- **Early quality control.** Scripts are reviewed before voice generation and footage before rendering, which limits the cost of rework.
- **Bounded revision cycles.** Up to three revision rounds, after which the work is held with documented reasons.
- **Every fact has a source and a date** (Fact Ledger in the Scribe, Verification Status in the Publisher, `SOURCES.md` per brand). Unverified claims are removed.
- **Context efficiency.** Agents return concise summaries and write supporting detail to files.
- **Evidence-based completion.** Work is complete only when its verification record exists. Scheduled monitoring reports exceptions without restarting paid work.

## Contents

| Path | What it is |
|---|---|
| `skills/chief-of-staff/SKILL.md` | The orchestrator: roster, fixed 11-step workflow, concept and final approvals, status tracking, executive reporting |
| `agents/scout-market-researcher.md` | Live-web research (Tavily first) returning one condensed paragraph |
| `agents/scribe-copywriter.md` | Scripts and copy with a Fact Ledger, voice markup and pacing rules |
| `agents/broll-sourcing-agent.md` | Licensed stock footage per beat: library first, segment-level checks (scene-cut detection, frame strips), grows the library |
| `agents/builder-video-producer.md` | Renders the vertical video from a story JSON; held until independent review passes |
| `agents/video-qa-agent.md` | Independent PASS/FAIL review: spec, sync, pace (words per second), pitch range, safe box, claims, casting |
| `agents/ambient-qa-agent.md` | Independent review of long loop/stream files: spec gate, colour vs original, loop pulse, jumps |
| `agents/publisher-social-distribution.md` | Platform-native staging package; no posting tools |
| `agents/sales-desk-agent.md` | Weekly revenue brief from store and funnel data; drafts outreach for approval |
| `hooks/ffmpeg_guard.py` | PreToolUse hook that blocks a full re-encode of a finished file |
| `hooks/settings.example.json` | Hook wiring for rule injection and the guard |
| `context/` | Templates for the injected rule files and the work board |
| `brands/example-brand/` | Templates for the per-brand files every agent reads |

## Implementation

Copy `agents/*.md` to `.claude/agents/`, `skills/chief-of-staff/` to `.claude/skills/`, merge `hooks/settings.example.json` into `.claude/settings.json`, and fill in `brands/<your-brand>/`. The render and loop tooling the agents call is in [short-form-video-pipeline](https://github.com/katherinesetaro/short-form-video-pipeline) and [seamless-loop-video](https://github.com/katherinesetaro/seamless-loop-video).

## Production integrations

Tavily (research), Shopify (store and analytics data for the sales desk), Composio (YouTube and Instagram, staging and approved posting only), Pixabay / Coverr / Unsplash APIs (stock footage), Fish Audio (voice), Stable Audio 3.0 and ACE-Step 1.5 (music), Modal (GPU workloads). Keys live in environment variables or a local `.env`; none are in this repository.

## License

MIT. See [LICENSE](LICENSE).
