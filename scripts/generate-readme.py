#!/usr/bin/env python3
import os
import re
import yaml

def scan_problems():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises"))
    difficulties = ["beginner", "easy", "medium", "hard"]
    problems = {d: [] for d in difficulties}

    for diff in difficulties:
        diff_dir = os.path.join(base_dir, diff)
        if not os.path.exists(diff_dir):
            continue

        for item in sorted(os.listdir(diff_dir)):
            item_path = os.path.join(diff_dir, item)
            if not os.path.isdir(item_path):
                continue

            metadata_path = os.path.join(item_path, "metadata.yaml")
            if os.path.exists(metadata_path):
                try:
                    with open(metadata_path, "r") as f:
                        meta = yaml.safe_load(f)
                except Exception as e:
                    print(f"Warning: Failed to parse {metadata_path}: {e}")
                    meta = {}
            else:
                meta = {}

            # Fallback values
            number = meta.get("number", None)
            if number is None:
                # Extract number from directory prefix
                parts = item.split("-")
                if parts[0].isdigit():
                    number = int(parts[0])
                else:
                    continue

            name = item[4:].replace("-", " ").title()
            pattern = meta.get("pattern", "N/A")
            tags = ", ".join(meta.get("tags", [])) if meta.get("tags") else "N/A"
            time_est = meta.get("time", "N/A")

            problems[diff].append({
                "number": f"{number:03d}",
                "name": name,
                "folder": item,
                "pattern": pattern,
                "tags": tags,
                "time": time_est,
                "difficulty": diff
            })

    # Sort each list by number
    for diff in difficulties:
        problems[diff] = sorted(problems[diff], key=lambda x: x["number"])

    return problems

def update_readme(problems):
    readme_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "README.md"))
    if not os.path.exists(readme_path):
        print(f"Error: README.md not found at {readme_path}")
        return

    with open(readme_path, "r") as f:
        readme_content = f.read()

    # Calculate statistics
    total_beginner = len(problems["beginner"])
    total_easy = len(problems["easy"])
    total_medium = len(problems["medium"])
    total_hard = len(problems["hard"])
    total_solved = total_beginner + total_easy + total_medium + total_hard
    total_target = 120

    # 1. Update Badges
    solved_badge = f"[![Problems Solved](https://img.shields.io/badge/Problems%20Solved-{total_solved}%20%2F%20{total_target}-lightgrey.svg)](#-progress-tracker)"
    readme_content = re.sub(
        r"\[\!\[Problems Solved\].*?\]\(.*?\)",
        solved_badge,
        readme_content
    )

    # 2. Update Progress Tracker Section
    progress_section = f"""<!-- START_PROGRESS -->
- [ ] **Beginner Level Completed** `({total_beginner} / 40)`
- [ ] **Easy Level Completed** `({total_easy} / 40)`
- [ ] **Medium Level Completed** `({total_medium} / 25)`
- [ ] **Hard Level Completed** `({total_hard} / 15)`
<!-- END_PROGRESS -->"""

    if "<!-- START_PROGRESS -->" in readme_content:
        readme_content = re.sub(
            r"<!-- START_PROGRESS -->.*?<!-- END_PROGRESS -->",
            progress_section,
            readme_content,
            flags=re.DOTALL
        )
    else:
        # Fallback search/replace
        readme_content = re.sub(
            r"- \[ \] \*\*Beginner Level Completed\*\*.*?\n- \[ \] \*\*Hard Level Completed\*\*.*?\n",
            progress_section + "\n",
            readme_content
        )

    # 3. Update Problem Lists per Difficulty
    for diff in ["beginner", "easy", "medium", "hard"]:
        start_marker = f"<!-- START_PROBLEMS_{diff.upper()} -->"
        end_marker = f"<!-- END_PROBLEMS_{diff.upper()} -->"

        # Construct markdown table for problems
        if not problems[diff]:
            table_md = "\n*No problems solved yet.*\n"
        else:
            table_md = "\n| # | Problem | Pattern | Tags | Est. Time |\n| :--- | :--- | :--- | :--- | :--- |\n"
            for p in problems[diff]:
                prob_link = f"[exercises/{diff}/{p['folder']}/Problem.md](exercises/{diff}/{p['folder']}/Problem.md)"
                table_md += f"| {p['number']} | [{p['name']}]({prob_link}) | {p['pattern']} | `{p['tags']}` | {p['time']} |\n"

        replacement = f"{start_marker}{table_md}{end_marker}"

        if start_marker in readme_content:
            readme_content = re.sub(
                f"{start_marker}.*?{end_marker}",
                replacement,
                readme_content,
                flags=re.DOTALL
            )
        else:
            # If markers are missing, let's append it or insert it dynamically
            print(f"Warning: Marker '{start_marker}' not found in README.md. Skipping table insertion.")

    with open(readme_path, "w") as f:
        f.write(readme_content)

    print(f"Successfully updated README.md. Total Solved: {total_solved}/{total_target}")

if __name__ == "__main__":
    problems = scan_problems()
    update_readme(problems)
