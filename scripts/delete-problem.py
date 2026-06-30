#!/usr/bin/env python3
import os
import sys
import shutil

def usage():
    print("Usage: python delete-problem.py <number>")
    print("Example: python delete-problem.py 001")
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        usage()

    number = sys.argv[1]
    if not number.isdigit() or len(number) != 3:
        print(f"Error: Number '{number}' must be a 3-digit numeric string (e.g., 001).")
        sys.exit(1)

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises"))
    found = False

    for difficulty in ["beginner", "easy", "medium", "hard"]:
        diff_dir = os.path.join(base_dir, difficulty)
        if not os.path.exists(diff_dir):
            continue

        for item in os.listdir(diff_dir):
            if item.startswith(f"{number}-"):
                target_path = os.path.join(diff_dir, item)
                print(f"Found problem {number} at {target_path}. Deleting...")
                shutil.rmtree(target_path)
                found = True
                break
        if found:
            break

    if not found:
        print(f"Error: Problem with number {number} not found.")
        sys.exit(1)
    else:
        print(f"Successfully deleted problem {number}.")

if __name__ == "__main__":
    main()
