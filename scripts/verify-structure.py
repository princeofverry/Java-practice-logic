#!/usr/bin/env python3
import os
import sys
import yaml
import json

REQUIRED_FILES = [
    "Problem.md",
    "README.md",
    "Main.java",
    "Solution.java",
    "SolutionTest.java",
    "testcase.json",
    "notes.md",
    "metadata.yaml"
]

def verify_java_package(file_path, expected_package):
    if not os.path.exists(file_path):
        return False, f"File {file_path} not found"
        
    with open(file_path, "r") as f:
        content = f.read()

    # Search for package declaration
    package_line = None
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("package ") and line.endswith(";"):
            package_line = line
            break

    if not package_line:
        return False, f"Missing package declaration in {file_path}"

    declared_package = package_line[8:-1].strip()
    if declared_package != expected_package:
        return False, f"Package name mismatch in {file_path}. Expected: '{expected_package}', found: '{declared_package}'"

    return True, ""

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
            
            # Skip hidden folders or special metadata directories
            if item.startswith("."):
                continue

            print(f"Verifying structure for: {diff}/{item}...")

            # Check for folder naming format: e.g. "001-even-odd"
            parts = item.split("-")
            if len(parts) < 2 or not parts[0].isdigit() or len(parts[0]) != 3:
                errors.append(f"Folder '{item}' under '{diff}' has invalid name format. Expected 'NNN-slug-name'")
                continue

            number = parts[0]
            name_slug = "-".join(parts[1:])
            safe_name = name_slug.replace("-", "_").lower()
            expected_package = f"exercises.{diff}.p{number}_{safe_name}"

            # Check presence of all required files
            for req_file in REQUIRED_FILES:
                file_path = os.path.join(item_path, req_file)
                if not os.path.exists(file_path):
                    errors.append(f"Missing required file '{req_file}' in '{diff}/{item}'")
                    continue

                # Verify metadata.yaml schema
                if req_file == "metadata.yaml":
                    try:
                        with open(file_path, "r") as mf:
                            meta = yaml.safe_load(mf)
                        if not isinstance(meta, dict):
                            errors.append(f"metadata.yaml in '{diff}/{item}' must be a YAML dictionary")
                            continue
                        
                        # Validate basic fields
                        required_fields = ["number", "difficulty"]
                        for field in required_fields:
                            if field not in meta:
                                errors.append(f"Missing field '{field}' in '{diff}/{item}/metadata.yaml'")
                        
                        if str(meta.get("number")).zfill(3) != number:
                            errors.append(f"Number mismatch in '{diff}/{item}/metadata.yaml'. Path specifies {number}, yaml specifies {meta.get('number')}")
                        
                        if meta.get("difficulty") != diff:
                            errors.append(f"Difficulty mismatch in '{diff}/{item}/metadata.yaml'. Path specifies {diff}, yaml specifies {meta.get('difficulty')}")
                    except Exception as e:
                        errors.append(f"Error parsing metadata.yaml in '{diff}/{item}': {e}")

                # Verify testcase.json format
                if req_file == "testcase.json":
                    try:
                        with open(file_path, "r") as tf:
                            testcases = json.load(tf)
                        if not isinstance(testcases, list):
                            errors.append(f"testcase.json in '{diff}/{item}' must be a JSON array")
                            continue
                        if len(testcases) == 0:
                            errors.append(f"testcase.json in '{diff}/{item}' must contain at least 1 test case")
                    except Exception as e:
                        errors.append(f"Error parsing testcase.json in '{diff}/{item}': {e}")

                # Verify Java packages
                if req_file in ["Main.java", "Solution.java", "SolutionTest.java"]:
                    ok, errMsg = verify_java_package(file_path, expected_package)
                    if not ok:
                        errors.append(errMsg)

    if errors:
        print("\nStructure verification failed! The following errors were found:")
        for err in errors:
            print(f"- {err}")
        sys.exit(1)
    else:
        print("\nStructure verification passed successfully! All modules conform to target patterns.")
        sys.exit(0)

if __name__ == "__main__":
    main()
