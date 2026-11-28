# How I used AI on this task

I used Claude Code in VS Code throughout. I worked through the ETL task using Opus 5.5 step by step. I primarily like to work in this manner. The AI explained a concept, I wrote the code, tested it, and then had it review what I'd written. Some code was generated and reviewed and other times code was written from code snippets produced by the AI, and then reviewed.

## What Claude helped with
1. **Exploring the API.** It probed the GitHub endpoints to find where the required checks are publicly visible (`/branches/{branch}`). The `/protection` endpoint needs admin access, so that one was out.
2. **Finding edge cases in the data.** Examples included:
   - `ha-bot` reports as a commit status, not a check run
   - Some approvals came in after the merge
   - Bots (including Copilot) leave reviews
   - `ha-bot` only started showing up around 10 Nov
   - One PR was merged into an unprotected feature branch
3. **Code review.** It caught bugs as I went: a function accidentally indented inside a class, `Path()` missing its argument, a broad `except`, and a broken virtual environment that was cluttering  `requirements.txt` with unnecessary packages.
4. **Debugging.** When GitHub returned a random 500 error mid-run, it helped me add retries with backoff, in `extract.py`
5. **Writing.** It helped me write concise docstrings and in lines.

## Decisions I made

1. Goal was to keep it simple. 
2. Picking `home-assistant/frontend` over `core`, to keep the run small.
3. Readability choices.

## Files in this folder

- `ai_usage.md`: this file
- `CLAUDE.md`: project context for an AI assistant working on this repo
