#!/usr/bin/env python3
import os
import json
import yaml

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises"))
    difficulties = ["beginner", "easy", "medium", "hard"]
    
    stats = {
        "total": 0,
        "solved": 0,
        "breakdown": {
            "beginner": {"solved": 0, "total": 40},
            "easy": {"solved": 0, "total": 40},
            "medium": {"solved": 0, "total": 25},
            "hard": {"solved": 0, "total": 15}
        },
        "solved_problems": []
    }

    for diff in difficulties:
        diff_dir = os.path.join(base_dir, diff)
        if not os.path.exists(diff_dir):
            continue

        for item in sorted(os.listdir(diff_dir)):
            item_path = os.path.join(diff_dir, item)
            if not os.path.isdir(item_path):
                continue

            # A problem is considered "solved" if Solution.java exists and is not empty,
            # and it does not contain standard placeholders like "TODO: Implement".
            sol_path = os.path.join(item_path, "Solution.java")
            if os.path.exists(sol_path):
                with open(sol_path, "r") as f:
                    content = f.read()
                
                # Simple heuristic: if it has been modified from default stub
                if "TODO: Implement" not in content and len(content.strip()) > 100:
                    metadata_path = os.path.join(item_path, "metadata.yaml")
                    number = None
                    if os.path.exists(metadata_path):
                        try:
                            with open(metadata_path, "r") as mf:
                                meta = yaml.safe_load(mf)
                                number = meta.get("number")
                        except Exception:
                            pass
                    
                    if number is None:
                        parts = item.split("-")
                        if parts[0].isdigit():
                            number = int(parts[0])

                    if number is not None:
                        stats["breakdown"][diff]["solved"] += 1
                        stats["solved"] += 1
                        stats["solved_problems"].append({
                            "number": f"{number:03d}",
                            "name": item[4:].replace("-", " ").title(),
                            "difficulty": diff
                        })

    stats["total"] = sum(stats["breakdown"][d]["total"] for d in difficulties)
    stats["solved_problems"] = sorted(stats["solved_problems"], key=lambda x: x["number"])

    progress_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "progress.json"))
    with open(progress_path, "w") as f:
        json.dump(stats, f, indent=2)

    print(f"Successfully generated/updated progress.json. Total Solved: {stats['solved']}")

if __name__ == "__main__":
    main()
