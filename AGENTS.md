# AGENTS.md — hello

## Agent Loop & Mode
- Loop: **Read -> Plan -> Act -> Check**
- Mode: Start in **ask every time** (review every edit and command).

## Five Safety Rules
1. Never paste secrets or `.env` values into prompts.
2. Read every `git diff` before accepting changes.
3. Read every terminal command before approving it.
4. Never commit or merge without green checks (`uv run main.py`).
5. Keep `AGENTS.md` short and watch token/API cost.