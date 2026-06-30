#!/usr/bin/env python3
import os
import json
import yaml

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises"))
    difficulties = ["beginner", "easy", "medium", "hard"]
    
    # Locate all exercises in directory
    solved_numbers = set()
    for diff in difficulties:
        diff_dir = os.path.join(base_dir, diff)
        if not os.path.exists(diff_dir):
            continue
        for item in os.listdir(diff_dir):
            if os.path.isdir(os.path.join(diff_dir, item)):
                sol_path = os.path.join(diff_dir, item, "Solution.java")
                if os.path.exists(sol_path):
                    with open(sol_path, "r") as f:
                        content = f.read()
                    # Consider solved if modified from template
                    if "TODO: Implement" not in content and len(content.strip()) > 100:
                        parts = item.split("-")
                        if parts[0].isdigit():
                            solved_numbers.add(parts[0])

    # Let's map our 120 problems to the roadmap timeline.
    # Total 120 problems:
    # Days 1-40: Beginner (40 problems) - 1 problem per day
    # Days 41-80: Easy (40 problems) - 1 problem per day
    # Days 81-105: Medium (25 problems) - 1 problem per day (approx 1 per day, with rest days)
    # Days 106-120: Hard (15 problems) - 1 problem per 2 days (approx)
    
    roadmap_md = """# 📅 Interactive DSA Roadmap Progress

Track your journey through the 120 algorithmic challenges. This file is dynamically updated as you write solutions!

---

## 🟢 Phase 1: Beginner Problems (Days 1 - 40)
*Focussed on Java syntax, conditional statements, simple loops, and elementary math.*

| Day | Problem | Status |
| :--- | :--- | :--- |
"""
    
    for i in range(1, 41):
        num_str = f"{i:03d}"
        status = "✅ Completed" if num_str in solved_numbers else "❌ Pending"
        roadmap_md += f"| Day {i} | Problem #{num_str} | {status} |\n"

    roadmap_md += """
---

## 🟡 Phase 2: Easy Problems (Days 41 - 80)
*Focussed on arrays, strings, basic sorting (bubble, selection, insertion), and searching.*

| Day | Problem | Status |
| :--- | :--- | :--- |
"""
    for i in range(41, 81):
        num_str = f"{i:03d}"
        status = "✅ Completed" if num_str in solved_numbers else "❌ Pending"
        roadmap_md += f"| Day {i} | Problem #{num_str} | {status} |\n"

    roadmap_md += """
---

## 🟠 Phase 3: Medium Problems (Days 81 - 105)
*Focussed on two pointers, sliding windows, stacks, queues, and hashmaps.*

| Day | Problem | Status |
| :--- | :--- | :--- |
"""
    for i in range(81, 106):
        num_str = f"{i:03d}"
        status = "✅ Completed" if num_str in solved_numbers else "❌ Pending"
        roadmap_md += f"| Day {i} | Problem #{num_str} | {status} |\n"

    roadmap_md += """
---

## 🔴 Phase 4: Hard Problems (Days 106 - 120)
*Focussed on recursion, trees, graphs, backtracking, and dynamic programming.*

| Day | Problem | Status |
| :--- | :--- | :--- |
"""
    for i in range(106, 121):
        num_str = f"{i:03d}"
        status = "✅ Completed" if num_str in solved_numbers else "❌ Pending"
        roadmap_md += f"| Day {i} | Problem #{num_str} | {status} |\n"

    out_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "ROADMAP_PROGRESS.md"))
    with open(out_path, "w") as f:
        f.write(roadmap_md)
        
    print(f"Successfully updated docs/ROADMAP_PROGRESS.md")

if __name__ == "__main__":
    main()
