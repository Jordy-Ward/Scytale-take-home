# Project context for AI assistants

## What this is

A small Python ETL script. It fetches merged PRs from a GitHub repo (`home-assistant/frontend`) and reports, for each PR, whether it passed code review and whether all required status checks passed before the merge.

## How to run

```
pip install -r requirements.txt
python3 code/main.py
```

This needs `GITHUB_TOKEN` in a `.env` file at the project root. Output always goes to `code/output/` (set by `OUTPUT_DIR` in `main.py`), whichever folder you run it from.

## Layout

- `code/main.py`: runs extract → transform → load. Settings (`OWNER`, `REPO`, `SINCE`, `MAX_PRS`) are constants at the top.
- `code/extract.py`: `GitHubClient` (auth, pagination, rate-limit waits, 5xx retries) plus one `fetch_*` function per entity. `extract_pr_data` saves raw JSON to `code/output/extract/`.
- `code/transform.py`: reads the raw JSON and builds one row per PR.
- `code/utils.py`: JSON/CSV helpers and the summary chart.
- Output: `code/output/extract/*.json` (raw), `code/output/report/pr_report.csv` and `summary_res.png`.

## The rules

- **CR_Passed:** at least one review with state `APPROVED`, by a non-bot user, submitted before `merged_at`.
- **CHECKS_PASSED:** every check in the base branch's `protection.required_status_checks.contexts` has a successful check run (matched by `name`) or commit status (matched by `context`), completed before `merged_at`. A branch with no protection, or a deleted branch, means no required checks.

## Things to know

- Raw JSON files are keyed by PR number. JSON keys are strings, so look them up with `str(pr["number"])`.
- `ha-bot` reports through the commit statuses API, not check runs, so always check both.
- Branch protection is only available as it is today. Older PRs are judged against the current rules.
- Keep it simple: plain functions, readable loops, no extra frameworks.
