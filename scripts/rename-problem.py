#!/usr/bin/env python3
import os
import sys

def usage():
    print("Usage: python rename-problem.py <number> <new-name>")
    print("Example: python rename-problem.py 001 even-odd-check")
    sys.exit(1)

def update_java_packages(dir_path, old_pkg_part, new_pkg_part):
    for root_dir, _, files in os.walk(dir_path):
        for file in files:
            if file.endswith(".java"):
                file_path = os.path.join(root_dir, file)
                with open(file_path, "r") as f:
                    content = f.read()

                updated_content = content.replace(old_pkg_part, new_pkg_part)

                with open(file_path, "w") as f:
                    f.write(updated_content)
                print(f"Updated package declarations in {file}")

def main():
    if len(sys.argv) < 3:
        usage()

    number = sys.argv[1]
    new_name = sys.argv[2].replace("_", "-").lower()

    if not number.isdigit() or len(number) != 3:
        print(f"Error: Number '{number}' must be a 3-digit numeric string (e.g., 001).")
        sys.exit(1)

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises"))
    found = False
    target_difficulty = None
    old_folder_name = None

    for difficulty in ["beginner", "easy", "medium", "hard"]:
        diff_dir = os.path.join(base_dir, difficulty)
        if not os.path.exists(diff_dir):
            continue

        for item in os.listdir(diff_dir):
            if item.startswith(f"{number}-"):
                old_folder_name = item
                target_difficulty = difficulty
                found = True
                break
        if found:
            break

    if not found:
        print(f"Error: Problem with number {number} not found.")
        sys.exit(1)

    old_path = os.path.join(base_dir, target_difficulty, old_folder_name)
    new_folder_name = f"{number}-{new_name}"
    new_path = os.path.join(base_dir, target_difficulty, new_folder_name)

    print(f"Renaming {old_path} to {new_path}...")
    os.rename(old_path, new_path)

    # Derive package name changes
    old_name_slug = old_folder_name[4:].replace("-", "_").lower()
    new_name_slug = new_name.replace("-", "_").lower()

    old_pkg = f"exercises.{target_difficulty}.p{number}_{old_name_slug}"
    new_pkg = f"exercises.{target_difficulty}.p{number}_{new_name_slug}"

    update_java_packages(new_path, old_pkg, new_pkg)
    print(f"Successfully renamed problem {number} to '{new_name}'.")

if __name__ == "__main__":
    main()
