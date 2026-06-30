#!/usr/bin/env python3
import os
import sys

def usage():
    print("Usage: python create-problem.py <number> <name> <difficulty>")
    print("Example: python create-problem.py 001 even-or-odd beginner")
    sys.exit(1)

def load_template(template_name, replacements):
    templates_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "templates"))
    template_path = os.path.join(templates_dir, f"{template_name}.template")
    
    if not os.path.exists(template_path):
        print(f"Error: Template file not found: {template_path}")
        sys.exit(1)
        
    with open(template_path, "r") as f:
        content = f.read()
        
    for key, value in replacements.items():
        content = content.replace(f"${{{key}}}", str(value))
        
    return content

def main():
    if len(sys.argv) < 4:
        usage()

    number = sys.argv[1]
    name_slug = sys.argv[2]
    difficulty = sys.argv[3].lower()

    if difficulty not in ["beginner", "easy", "medium", "hard"]:
        print(f"Error: Invalid difficulty '{difficulty}'. Must be one of: beginner, easy, medium, hard.")
        sys.exit(1)

    if not number.isdigit() or len(number) != 3:
        print(f"Error: Number '{number}' must be a 3-digit numeric string (e.g., 001).")
        sys.exit(1)

    dir_name = f"{number}-{name_slug.replace('_', '-')}"
    target_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises", difficulty, dir_name))

    if os.path.exists(target_dir):
        print(f"Error: Directory already exists at {target_dir}")
        sys.exit(1)

    os.makedirs(target_dir, exist_ok=True)

    # Prepare template replacements
    safe_name = name_slug.replace("-", "_").lower()
    package_name = f"exercises.{difficulty}.p{number}_{safe_name}"
    name_title = name_slug.replace("-", " ").title()
    
    replacements = {
        "package_name": package_name,
        "number": number,
        "number_int": int(number),
        "name_title": name_title,
        "difficulty": difficulty,
        "difficulty_title": difficulty.title()
    }

    # Write files using templates
    files_to_generate = {
        "Solution.java": "Solution.java",
        "SolutionTest.java": "SolutionTest.java",
        "Main.java": "Main.java",
        "Problem.md": "Problem.md",
        "README.md": "README.md",
        "notes.md": "notes.md",
        "metadata.yaml": "metadata.yaml",
        "testcase.json": "testcase.json"
    }

    for target_file, template_name in files_to_generate.items():
        file_content = load_template(template_name, replacements)
        target_path = os.path.join(target_dir, target_file)
        with open(target_path, "w") as f:
            f.write(file_content)

    print(f"Successfully scaffolded problem '{number}-{name_slug}' in 'exercises/{difficulty}/'.")

if __name__ == "__main__":
    main()
