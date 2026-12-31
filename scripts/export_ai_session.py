"""Export AI-assistant chat sessions (Claude Code) to readable, REDACTED Markdown in docs/ai-sessions/.

Why: the SageMaker lab space can be cleaned up, and the program asks us to disclose AI-assisted work.
What is kept: your prompts, the assistant's replies, and a one-line list of the actions it ran.
What is dropped: raw tool output (it can contain course material, account IDs, file dumps) and model reasoning.
What is masked: AWS account IDs, ARNs, emails (except *.example / GitHub noreply), meeting links,
SageMaker domain IDs, access keys, GitHub tokens.

  python3 scripts/export_ai_session.py            # all sessions in ~/.claude/projects
  python3 scripts/export_ai_session.py --check    # fail if anything unredacted slipped into docs/ai-sessions

Review the Markdown before every push: redaction is pattern-based, not perfect.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "ai-sessions"
SRC = pathlib.Path.home() / ".claude" / "projects"

REDACT = [
    (re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b"), "[AWS-KEY]"),
    (re.compile(r"\b(ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{20,}\b"), "[GITHUB-TOKEN]"),
    (re.compile(r"arn:aws[a-z-]*:[^\s`'\"<>|)]+"), "[ARN]"),
    (re.compile(r"(?<![\w-])\d{12}(?![\w-])"), "[ACCOUNT-ID]"),
    (re.compile(r"https?://(teams\.microsoft\.com|[\w.-]*zoom\.us)/[^\s)>\]]+"), "[MEETING-LINK]"),
    (re.compile(r"\bd-[a-z0-9]{10,}\b"), "[DOMAIN-ID]"),
    (re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com)(?![\w-]+(\.[\w-]+)*\.example\b)[\w-]+(\.[\w-]+)+"), "[EMAIL]"),
]
NOISE = re.compile(r"^System note:.*?(?:\n\n|$)", re.S)


def redact(text: str) -> str:
    for pat, rep in REDACT:
        text = pat.sub(rep, text)
    return text


def blocks(content):
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return content if isinstance(content, list) else []


def tool_line(b):
    inp = b.get("input") or {}
    what = inp.get("description") or inp.get("file_path") or inp.get("query") or inp.get("skill") or ""
    return f"- `{b.get('name', 'tool')}`: {str(what)[:140]}"


def export(path: pathlib.Path) -> pathlib.Path | None:
    parts, steps, first_ts = [], [], None

    def flush():
        if steps:
            parts.append("<details><summary>Actions run (" + str(len(steps)) + ")</summary>\n\n" + "\n".join(steps) + "\n\n</details>\n")
            steps.clear()

    for line in path.open():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("isSidechain") or d.get("type") not in ("user", "assistant"):
            continue
        first_ts = first_ts or d.get("timestamp")
        for b in blocks((d.get("message") or {}).get("content")):
            if d["type"] == "user" and b.get("type") == "text":
                t = NOISE.sub("", b.get("text", "")).strip()
                if not t or t.startswith("<") or t.startswith("Base directory for this skill"):
                    continue
                flush()
                parts.append("## 🧑 You\n\n" + t + "\n")
            elif d["type"] == "assistant" and b.get("type") == "text" and b.get("text", "").strip():
                flush()
                parts.append("### 🤖 Assistant\n\n" + b["text"].strip() + "\n")
            elif d["type"] == "assistant" and b.get("type") == "tool_use":
                steps.append(tool_line(b))
    flush()
    if not parts:
        return None
    day = (first_ts or "unknown")[:10]
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / f"{day}-session-{path.stem[:8]}.md"
    header = (f"# AI-assisted session {day} ({path.stem[:8]})\n\n"
              "> Exported with `scripts/export_ai_session.py`: prompts, replies and actions only; raw tool output "
              "dropped; account IDs, ARNs, emails, links and keys masked. AI assistance disclosed per program rules.\n\n")
    dest.write_text(redact(header + "\n".join(parts)))
    return dest


def check() -> int:
    bad = 0
    for f in OUT.glob("*.md"):
        s = f.read_text()
        for pat, rep in REDACT:
            for m in pat.finditer(s):
                bad += 1
                print(f"UNREDACTED in {f.name}: {m.group(0)[:40]}")
    print("OK: nothing unredacted" if not bad else f"FAIL: {bad} findings")
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        sys.exit(check())
    files = sorted(SRC.glob("*/*.jsonl"))
    if not files:
        sys.exit(f"No sessions found under {SRC}")
    for f in files:
        out = export(f)
        if out:
            print("Exported", out.relative_to(ROOT))
    sys.exit(check())
