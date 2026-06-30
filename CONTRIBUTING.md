# Contributing to Java Logic & Problem Solving

First off, thank you for considering contributing to this repository! It's people like you who make the open-source community an amazing place to learn, inspire, and create.

---

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md). Please report any unacceptable behavior to the maintainers.

---

## How Can I Contribute?

### 1. Adding Alternative Solutions
If you have a more optimal, elegant, or unique way to solve an existing problem:
1. Locate the problem folder (e.g., `exercises/beginner/001-even-odd/`).
2. Add your alternative solution to `Solution.java` or document it in the problem's `README.md`.
3. Provide unit tests in `SolutionTest.java` to ensure correctness.

### 2. Improving Documentation
- Spot a typo in a problem description or solution explanation?
- Have a clearer ASCII visualization?
- Submit a PR updating the relevant `Problem.md`, `README.md`, or `notes.md`.

### 3. Adding New Problems
We welcome new problems! However, please ensure:
- The problem follows the exact structure specified in our templates.
- It contains at least 5 robust unit tests (covering edge cases, large inputs, etc.).
- You run the validation script before submitting.

---

## Development Setup

### Prerequisites
- **JDK 21** or higher.
- **Maven 3.9+** (optional, wrapper is preferred).
- **Python 3.10+** (for running automation scripts).

### Running Tests
To run all tests in the repository:
```bash
mvn test
```

To run tests for a specific package/class:
```bash
mvn test -Dtest=SolutionTest
```

### Code Formatting
This project uses **Spotless** with the **Google Java Style Guide** to format Java code. Before committing your changes, format your code by running:
```bash
mvn spotless:apply
```

If your code violates the checkstyle rules, compile will fail. Check style reports can be found in `target/checkstyle-result.xml`.

---

## Pull Request Guidelines

1. **Branch Naming**: Use descriptive branch names (e.g., `feature/add-002-hello-world` or `fix/001-even-odd-edge-case`).
2. **Commit Messages**: Write clear, imperative commits (e.g., `feat: add solution and tests for even-odd problem`).
3. **Run Verification**: Ensure all tests pass, and code formatting is correct before pushing.
4. **Single Focus**: Each PR should address a single concern.
