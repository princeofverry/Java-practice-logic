#!/usr/bin/env python3
import os
import sys
import json

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises"))
    difficulties = ["beginner", "easy", "medium", "hard"]
    errors = []

    for diff in difficulties:
        diff_dir = os.path.join(base_dir, diff)
        if not os.path.exists(diff_dir):
            continue

        for item in sorted(os.listdir(diff_dir)):
            item_path = os.path.join(diff_dir, item)
            if not os.path.isdir(item_path):
                continue
            
            if item.startswith("."):
                continue

            testcase_path = os.path.join(item_path, "testcase.json")
            if os.path.exists(testcase_path):
                try:
                    with open(testcase_path, "r") as f:
                        data = json.load(f)
                    
                    if not isinstance(data, list):
                        errors.append(f"{diff}/{item}/testcase.json is not a JSON list")
                        continue

                    if len(data) == 0:
                        errors.append(f"{diff}/{item}/testcase.json is empty")
                        continue

                    for idx, tc in enumerate(data):
                        if not isinstance(tc, dict):
                            errors.append(f"{diff}/{item}/testcase.json index {idx} is not a JSON object")
                            continue
                        if "input" not in tc:
                            errors.append(f"{diff}/{item}/testcase.json index {idx} is missing 'input' key")
                        if "expected" not in tc:
                            errors.append(f"{diff}/{item}/testcase.json index {idx} is missing 'expected' key")
                except json.JSONDecodeError as e:
                    errors.append(f"{diff}/{item}/testcase.json is not valid JSON: {e}")
                except Exception as e:
                    errors.append(f"{diff}/{item}/testcase.json failed checks: {e}")

    if errors:
        print("\nTestcase validation failed! The following errors were found:")
        for err in errors:
            print(f"- {err}")
        sys.exit(1)
    else:
        print("\nTestcase validation passed successfully! All testcase schemas are valid.")
        sys.exit(0)

if __name__ == "__main__":
    main()
