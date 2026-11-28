import os
from pathlib import Path
from dotenv import load_dotenv
from extract import GitHubClient, extract_pr_data
from transform import transform_pr_data
from utils import save_csv, save_summary_chart

OWNER = "home-assistant"
REPO = "frontend"
SINCE = "2026-11-01T00:00:00Z"
MAX_PRS = None
OUTPUT_DIR = Path(__file__).parent / "output"  # the output folder next to this file (code/output)

def main():
    """Run the pipeline: extract raw PR data, compute the review and check flags, write the CSV report."""
    load_dotenv()
    print(OUTPUT_DIR)
    token = os.environ["GITHUB_TOKEN"]
    client = GitHubClient(token)
    
    # extract
    extract_pr_data(client, OWNER, REPO, SINCE, MAX_PRS, out_dir=OUTPUT_DIR / "extract")

    # transform
    rows = transform_pr_data(in_dir=OUTPUT_DIR / "extract")
    print("CR passed:", sum(row["CR_Passed"] for row in rows), "of", len(rows))
    print("Checks passed:", sum(row["CHECKS_PASSED"] for row in rows), "of", len(rows))
    
    # load
    save_csv(rows, OUTPUT_DIR / "report" / "pr_report.csv")
    print(f"Report written. # PRs: {len(rows)}")
    save_summary_chart(rows, OUTPUT_DIR / "report" / "summary_res.png")
    print("Result figure saved: code/output/report/summary_res.png")
    
if __name__ == "__main__":
    main()