# AI-assisted session logs

The SageMaker lab space can be cleaned up, so chat history with the AI assistant is exported here,
redacted, at the end of every working session. It doubles as the program's **AI-assistance disclosure**.

**Daily routine (2 minutes, before you leave the lab):**
```bash
cd "/home/sagemaker-user/FDE Training/sdc"
python3 scripts/export_ai_session.py      # writes docs/ai-sessions/<date>-session-<id>.md, then self-checks
# skim the new file; then:
git add docs/ai-sessions && git commit -m "AI session log <date>" && git push
```

| Kept | Dropped | Masked |
|---|---|---|
| Your prompts, assistant replies, one line per action run | Raw tool output (course PDFs, file dumps), model reasoning | AWS account IDs, ARNs, emails, meeting links, domain IDs, keys, tokens |

Rules: this repo is **public**. Never commit the raw `~/.claude/projects/*.jsonl` here. If you need the raw
file, keep it somewhere private (a private repo or your own machine). CI runs `export_ai_session.py --check`.
