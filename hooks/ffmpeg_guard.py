"""Claude Code PreToolUse hook: block any ffmpeg command that re-encodes a whole finished deliverable.

Why: re-encoding a finished multi-hour stream file to make a small change cost about 4 hours and lost quality.
The right move is to rebuild from the master, or grade ONE loop unit (-frames:v) and concat-copy it.

Allowed: stream copy (-c copy / -c:v copy) with no filters, probing and analysis (-f null, rawvideo, PNG grabs),
and short pieces (-frames:v <= 1800 or -t <= 60).
Wire it up in .claude/settings.json (see settings.example.json). Exit code 2 blocks the tool call and shows stderr to the agent.
"""
import json
import re
import sys

FINISHED = re.compile(r'[\\/"\s]MAIN-|[\\/"\s]FINAL-', re.I)  # naming convention for finished deliverables


def check(cmd: str) -> int:
    if not re.search(r'\bffmpeg\b', cmd, re.I) or not FINISHED.search(cmd):
        return 0
    copy = re.search(r'-c(:v)?\s+copy|-vcodec\s+copy', cmd)
    filt = re.search(r'-vf\b|-filter_complex|-c:v\s+(?!copy)\w+', cmd)
    if copy and not filt:
        return 0
    if not filt and not re.search(r'-c:v|-vcodec|-crf|libx26|_qsv|_nvenc|_amf', cmd):
        return 0  # probing or audio-only analysis
    fr = re.search(r'-frames:v\s+(\d+)', cmd)
    t = re.search(r'(?<!-s)-t\s+([\d.]+)', cmd)
    if (fr and int(fr.group(1)) <= 1800) or (t and float(t.group(1)) <= 60):
        return 0
    if re.search(r'-f\s+rawvideo|-f\s+null|\.png\b', cmd):
        return 0
    sys.stderr.write('BLOCKED by ffmpeg_guard: this re-encodes a whole finished file. Rebuild from the master, '
                     'or grade ONE loop unit (-frames:v) and concat-copy it.\n')
    return 2


def main() -> int:
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    if d.get('hook_event_name') != 'PreToolUse':
        return 0
    return check((d.get('tool_input') or {}).get('command', ''))


if __name__ == '__main__':
    sys.exit(main())
