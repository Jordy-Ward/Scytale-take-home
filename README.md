# GitHub PR Review Report

A small ETL script that pulls merged pull requests from a Home Assistant repo and checks two things for each one:

1.  Was it approved by at least one reviewer before it was merged?
2. Did all the required status checks pass before it was merged?

The result is a CSV with one row per PR.

## Running it

Add your GitHub token to a `.env` file in the project root as `GITHUB_TOKEN=...`, then:

```
pip install -r requirements.txt
python3 code/main.py
```

The report is saved to `code/output/report/pr_report.csv`.

## How I decided pass/fail

I found the checks for merges to go into dev branch here.
https://api.github.com/repos/home-assistant/frontend/branches/dev 
Control f "checks" to find them

**CR_Passed** is true if at least one person approved the PR before it was merged. Bot reviews don't count, and neither do approvals that came in after the merge. If an approval was dismissed (for example because new commits were pushed), GitHub marks it as dismissed, so it doesn't count either.

**CHECKS_PASSED** is true if every required check on the branch the PR was merged into succeeded before the merge. I get the list of required checks from the branch's protection rules. For `dev` that's `Build frontend`, `Lint and check format`, `Run tests` and `ha-bot`.

To note. I did notice GitHub has two separate systems for CI results, check runs and commit statuses. `ha-bot` reports through the older statuses API, so the script looks in both.

## Results

1–28 Nov 2026, 473 merged PRs.

![Results](code/output/report/summary_res.png)

- CR_Passed: 472 of 473. The one failure, #55672, was merged into a feature branch with no protection rules and no human approval.
- CHECKS_PASSED: 297 of 473. All 176 failures are missing `ha-bot`, which only started reporting around 10 Nov. GitHub only shows today's branch rules, so older PRs get checked against a check that didn't exist yet. I left them as failures rather than guess.

## Assumptions and limitations

1. The current branch protection rules are applied to every PR, even ones merged before rules might have changed.
2. If a PR's base branch has no protection rules, or has been deleted, it has no required checks, so it passes.
3. I didn't fail PRs where someone requested changes and never came back to approve. GitHub itself allowed those merges (like merge #55231).
4. Checks are taken from the PR's last commit before the merge.

