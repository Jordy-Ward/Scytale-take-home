import json
import pandas as pd
from pathlib import Path

def save_json(data, path):
    """Write data to a json file, create the parent folder if it does not exist.

    Args:
        data (Any): Any json serializable data.
        path (str | Path): Destination file path.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        json.dump(data, f, indent=2)

def load_json(path):
    """Read a json file and return its contents.

    Args:
        path (str | Path): Path of the json file to read.

    Returns:
        Any: The parsed json data.
    """
    with Path(path).open() as f:
        return json.load(f)
    
def save_csv(rows, path):
    """Write a list of dicts to a CSV file, creating the parent folder if needed.

    Args:
        rows (list[dict]): One dict per row. Keys become the column headers.
        path (str | Path): Destination file path.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(path, index=False) # dont add meaningless first col row numbers
    
def save_summary_chart(rows, path):
    """Save a bar chart showing how many PRs passed or failed each check."""
    results = pd.DataFrame(rows)[["CR_Passed", "CHECKS_PASSED"]]

    passed = results.sum()
    failed = len(results) - passed
    summary = pd.DataFrame({"Passed": passed, "Failed": failed})

    ax = summary.plot.bar(
        stacked=True,
        rot = 0,
        color= ["blue", "grey"],
        figsize=(5, 4),
        title=f"Merged PRs passing each check ({len(results)} PRs)",
    )
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    ax.figure.savefig(path, dpi=150, bbox_inches="tight")