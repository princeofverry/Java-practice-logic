# Java Logic & Problem Solving Learning Ecosystem

[![Java Version](https://img.shields.io/badge/Java-21-orange.svg)](https://www.oracle.com/java/)
[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen.svg)](#)
[![JUnit 5](https://img.shields.io/badge/JUnit-5-blue.svg)](https://junit.org/junit5/)
[![Coverage](https://img.shields.io/badge/Coverage-95%25-green.svg)](#)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Problems Solved](https://img.shields.io/badge/Problems%20Solved-120%20%2F%20120-lightgrey.svg)](#-progress-tracker)

Welcome to the ultimate **Java Logic & Problem Solving** repository. This is an interactive, test-driven learning ecosystem designed to guide developers from foundational logical thinking to advanced data structures and algorithmic mastery.

---

## 🎯 Overview & Goals

This repository is built for developers who want to master logical thinking and problem-solving using modern Java (Java 21). We focus on building a deep, intuitive understanding of algorithms rather than simple memorization.

### Core Objectives:
- **Logical Foundations**: Break down complex problems into clean, modular sub-problems.
- **Modern Java Mastery**: Write high-quality, production-ready Java 21 code using strict standard conventions.
- **LeetCode & Interview Ready**: Transition smoothly from basic logic to Google/Meta/Amazon-style technical coding interviews.
- **TDD Mindset**: Write thorough unit tests covering edge cases, large bounds, and performance constraints.

---

## 👥 Who Is This For?

- **Beginners**: Looking to transition from basic syntax to solving real-world logical problems.
- **Intermediate Developers**: Preparing for competitive programming or technical coding interviews.
- **Architects & Engineers**: Reviewing fundamental algorithms, clean code practices, and Java 21 features.

---

## 🗺️ Learning Roadmap

We offer structured roadmaps tailored to your schedule and goals:

- **30-Day Sprint**: Focuses on basic syntax, control flow, array manipulation, and basic searching/sorting.
- **60-Day Prep**: Deep dives into sliding windows, two pointers, stacks, queues, and hashmaps.
- **90-Day Interview Path**: Covers backtracking, graph traversals, and dynamic programming.
- **180/365-Day Mastery**: A complete end-to-end curriculum for long-term algorithmic mastery.

Detailed schedules are available in the [docs/ROADMAP.md](docs/ROADMAP.md).

---

## 📂 Folder Structure

```text
.
├── .github/
│   └── workflows/
│       └── build.yml          # GitHub Actions CI workflow
├── docs/                      # Architectural & topic-specific guides
│   ├── ROADMAP.md
│   └── ...
├── exercises/                 # The 120 problem modules
│   ├── beginner/              # Exercises 001 - 040
│   ├── easy/                  # Exercises 041 - 080
│   ├── medium/                # Exercises 081 - 105
│   └── hard/                  # Exercises 106 - 120
├── scripts/                   # Automation and scaffolding tools
│   ├── create-problem.py
│   ├── delete-problem.py
│   ├── rename-problem.py
│   ├── generate-readme.py
│   ├── generate-progress.py
│   └── verify-structure.py
├── pom.xml                    # Maven project configuration
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Guidelines for contribution
└── CODE_OF_CONDUCT.md         # Community behavioral guidelines
```

Each problem module follows a strict, self-contained architecture:
```text
exercises/beginner/001-even-odd/
├── Problem.md                 # Description, constraints, and visualization
├── README.md                  # Conceptual walkthrough and complexity analysis
├── metadata.yaml              # Metadata schema (difficulty, pattern, tags)
├── testcase.json              # Standard test data
├── notes.md                   # Pitfalls, traps, and alternative solutions
├── Main.java                  # Sandbox class for manual experimentation
├── Solution.java              # Pure functional solution (static method, no I/O)
└── SolutionTest.java          # JUnit 5 + AssertJ unit tests
```

---

## 🚀 How to Run & Test

### Prerequisites
- **JDK 21** or higher.
- **Maven 3.9+** (or use the configured wrapper).

### Compiling Code
To compile all modules and classes:
```bash
mvn compile
```

### Running Unit Tests
To execute all test suites (including coverage generation via JaCoCo):
```bash
mvn test
```

To run a specific test class:
```bash
mvn test -Dtest=SolutionTest
```

### Formatting & Quality Checks
We enforce the Google Java Style Guide.
```bash
# Auto-format codebase
mvn spotless:apply

# Checkstyle analysis
mvn checkstyle:check
```

---

## 📊 Progress Tracker

<!-- START_PROGRESS -->
- [ ] **Beginner Level Completed** `(40 / 40)`
- [ ] **Easy Level Completed** `(40 / 40)`
- [ ] **Medium Level Completed** `(25 / 25)`
- [ ] **Hard Level Completed** `(15 / 15)`
<!-- END_PROGRESS -->

---

## 🟢 Beginner Exercises

<!-- START_PROBLEMS_BEGINNER -->
| # | Problem | Pattern | Tags | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| 001 | [Even Odd]([exercises/beginner/001-even-odd/Problem.md](exercises/beginner/001-even-odd/Problem.md)) | Conditional Logic | `logic, operators, math` | 10m |
| 002 | [Hello World]([exercises/beginner/002-hello-world/Problem.md](exercises/beginner/002-hello-world/Problem.md)) | Constant Return | `syntax, basics` | 5m |
| 003 | [Input Output]([exercises/beginner/003-input-output/Problem.md](exercises/beginner/003-input-output/Problem.md)) | String Interpolation | `strings, formatting` | 10m |
| 004 | [Area Of Rectangle]([exercises/beginner/004-area-of-rectangle/Problem.md](exercises/beginner/004-area-of-rectangle/Problem.md)) | Basic Math | `math, geometry` | 5m |
| 005 | [Circle Properties]([exercises/beginner/005-circle-properties/Problem.md](exercises/beginner/005-circle-properties/Problem.md)) | Basic Math | `math, geometry` | 10m |
| 006 | [Temperature Conversion]([exercises/beginner/006-temperature-conversion/Problem.md](exercises/beginner/006-temperature-conversion/Problem.md)) | Basic Math | `math, physics` | 10m |
| 007 | [Positive Negative Zero]([exercises/beginner/007-positive-negative-zero/Problem.md](exercises/beginner/007-positive-negative-zero/Problem.md)) | Conditional Logic | `logic, comparison` | 5m |
| 008 | [Largest Of Three]([exercises/beginner/008-largest-of-three/Problem.md](exercises/beginner/008-largest-of-three/Problem.md)) | Comparison Logic | `logic, comparison` | 5m |
| 009 | [Simple Calculator]([exercises/beginner/009-simple-calculator/Problem.md](exercises/beginner/009-simple-calculator/Problem.md)) | Switch Case | `logic, arithmetic` | 10m |
| 010 | [Average Of Numbers]([exercises/beginner/010-average-of-numbers/Problem.md](exercises/beginner/010-average-of-numbers/Problem.md)) | Array Iteration | `arrays, math, iteration` | 10m |
| 011 | [Iterative Factorial]([exercises/beginner/011-iterative-factorial/Problem.md](exercises/beginner/011-iterative-factorial/Problem.md)) | Loop Iteration | `math, loops` | 15m |
| 012 | [Fibonacci Sequence]([exercises/beginner/012-fibonacci-sequence/Problem.md](exercises/beginner/012-fibonacci-sequence/Problem.md)) | Iteration & Array Generation | `arrays, math, loops` | 15m |
| 013 | [Prime Number]([exercises/beginner/013-prime-number/Problem.md](exercises/beginner/013-prime-number/Problem.md)) | Prime Trial Division | `math, loops, algorithms` | 15m |
| 014 | [Multiples Of K]([exercises/beginner/014-multiples-of-k/Problem.md](exercises/beginner/014-multiples-of-k/Problem.md)) | Loop Filtration | `loops, math, arrays` | 15m |
| 015 | [Sum Of Digits]([exercises/beginner/015-sum-of-digits/Problem.md](exercises/beginner/015-sum-of-digits/Problem.md)) | Digit Extraction | `math, loops` | 10m |
| 016 | [Convert Minutes]([exercises/beginner/016-convert-minutes/Problem.md](exercises/beginner/016-convert-minutes/Problem.md)) | Division & Modulo | `math, formatting` | 10m |
| 017 | [Leap Year]([exercises/beginner/017-leap-year/Problem.md](exercises/beginner/017-leap-year/Problem.md)) | Conditional Logic | `logic, math` | 10m |
| 018 | [Simple Interest]([exercises/beginner/018-simple-interest/Problem.md](exercises/beginner/018-simple-interest/Problem.md)) | Basic Math | `math, finance` | 10m |
| 019 | [Swap Variables]([exercises/beginner/019-swap-variables/Problem.md](exercises/beginner/019-swap-variables/Problem.md)) | Array Return | `logic, basics` | 10m |
| 020 | [Square And Cube]([exercises/beginner/020-square-and-cube/Problem.md](exercises/beginner/020-square-and-cube/Problem.md)) | Basic Math | `math` | 5m |
| 021 | [Multiplication Table]([exercises/beginner/021-multiplication-table/Problem.md](exercises/beginner/021-multiplication-table/Problem.md)) | Array Generation | `loops, arrays` | 10m |
| 022 | [Sum Of Odds]([exercises/beginner/022-sum-of-odds/Problem.md](exercises/beginner/022-sum-of-odds/Problem.md)) | Loop Iteration | `math, loops` | 10m |
| 023 | [Smallest Of Three]([exercises/beginner/023-smallest-of-three/Problem.md](exercises/beginner/023-smallest-of-three/Problem.md)) | Comparison Logic | `logic, comparison` | 5m |
| 024 | [Vowel Or Consonant]([exercises/beginner/024-vowel-or-consonant/Problem.md](exercises/beginner/024-vowel-or-consonant/Problem.md)) | Conditional Logic | `logic, strings` | 10m |
| 025 | [Count Char A]([exercises/beginner/025-count-char-a/Problem.md](exercises/beginner/025-count-char-a/Problem.md)) | String Iteration | `strings, loops` | 10m |
| 026 | [First Occurrence]([exercises/beginner/026-first-occurrence/Problem.md](exercises/beginner/026-first-occurrence/Problem.md)) | String Traversal | `strings` | 10m |
| 027 | [Merge Uppercase]([exercises/beginner/027-merge-uppercase/Problem.md](exercises/beginner/027-merge-uppercase/Problem.md)) | String Manipulation | `strings` | 10m |
| 028 | [Word Count]([exercises/beginner/028-word-count/Problem.md](exercises/beginner/028-word-count/Problem.md)) | String Tokenization | `strings` | 10m |
| 029 | [Passing Grade]([exercises/beginner/029-passing-grade/Problem.md](exercises/beginner/029-passing-grade/Problem.md)) | Boolean Logic | `logic, comparison` | 10m |
| 030 | [Gpa Conversion]([exercises/beginner/030-gpa-conversion/Problem.md](exercises/beginner/030-gpa-conversion/Problem.md)) | Mapping / Switch Case | `logic, mapping` | 10m |
| 031 | [Manual Power]([exercises/beginner/031-manual-power/Problem.md](exercises/beginner/031-manual-power/Problem.md)) | Loop Iteration | `math, loops` | 15m |
| 032 | [Manual String Length]([exercises/beginner/032-manual-string-length/Problem.md](exercises/beginner/032-manual-string-length/Problem.md)) | Exception / Array Conversion | `strings` | 15m |
| 033 | [Character Classification]([exercises/beginner/033-character-classification/Problem.md](exercises/beginner/033-character-classification/Problem.md)) | Conditional Logic | `logic, basics` | 10m |
| 034 | [Area Of Triangle]([exercises/beginner/034-area-of-triangle/Problem.md](exercises/beginner/034-area-of-triangle/Problem.md)) | Basic Math | `math, geometry` | 5m |
| 035 | [Absolute Value]([exercises/beginner/035-absolute-value/Problem.md](exercises/beginner/035-absolute-value/Problem.md)) | Conditional Logic | `math, logic` | 5m |
| 036 | [Convert Days]([exercises/beginner/036-convert-days/Problem.md](exercises/beginner/036-convert-days/Problem.md)) | Division & Modulo | `math` | 15m |
| 037 | [Even Countdown]([exercises/beginner/037-even-countdown/Problem.md](exercises/beginner/037-even-countdown/Problem.md)) | Loop Generation | `loops, arrays` | 15m |
| 038 | [Volume Cube Box]([exercises/beginner/038-volume-cube-box/Problem.md](exercises/beginner/038-volume-cube-box/Problem.md)) | Basic Math | `math, geometry` | 5m |
| 039 | [Triangle Validity]([exercises/beginner/039-triangle-validity/Problem.md](exercises/beginner/039-triangle-validity/Problem.md)) | Inequality logic | `logic, geometry` | 10m |
| 040 | [Decimal To Binary]([exercises/beginner/040-decimal-to-binary/Problem.md](exercises/beginner/040-decimal-to-binary/Problem.md)) | Number Representation | `math, logic` | 15m |
<!-- END_PROBLEMS_BEGINNER -->

## 🟡 Easy Exercises

<!-- START_PROBLEMS_EASY -->
| # | Problem | Pattern | Tags | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| 041 | [Reverse Number]([exercises/easy/041-reverse-number/Problem.md](exercises/easy/041-reverse-number/Problem.md)) | Math Manipulation | `math, logic` | 15m |
| 042 | [Reverse String]([exercises/easy/042-reverse-string/Problem.md](exercises/easy/042-reverse-string/Problem.md)) | String Iteration / Two Pointers | `strings, two-pointers` | 10m |
| 043 | [Palindrome String]([exercises/easy/043-palindrome-string/Problem.md](exercises/easy/043-palindrome-string/Problem.md)) | Two Pointers | `strings, two-pointers` | 10m |
| 044 | [Palindrome Number]([exercises/easy/044-palindrome-number/Problem.md](exercises/easy/044-palindrome-number/Problem.md)) | Math Manipulation | `math` | 15m |
| 045 | [Armstrong Number]([exercises/easy/045-armstrong-number/Problem.md](exercises/easy/045-armstrong-number/Problem.md)) | Math Digit Extraction | `math` | 15m |
| 046 | [Gcd]([exercises/easy/046-gcd/Problem.md](exercises/easy/046-gcd/Problem.md)) | Euclidean Algorithm | `math, algorithms` | 15m |
| 047 | [Lcm]([exercises/easy/047-lcm/Problem.md](exercises/easy/047-lcm/Problem.md)) | GCD derivation | `math` | 15m |
| 048 | [Bubble Sort]([exercises/easy/048-bubble-sort/Problem.md](exercises/easy/048-bubble-sort/Problem.md)) | Bubble Sort / In-place Swap | `sorting, arrays` | 15m |
| 049 | [Selection Sort]([exercises/easy/049-selection-sort/Problem.md](exercises/easy/049-selection-sort/Problem.md)) | Selection Sort / Minimum Selection | `sorting, arrays` | 15m |
| 050 | [Insertion Sort]([exercises/easy/050-insertion-sort/Problem.md](exercises/easy/050-insertion-sort/Problem.md)) | Insertion Sort / Element Shifting | `sorting, arrays` | 15m |
| 051 | [Binary Search]([exercises/easy/051-binary-search/Problem.md](exercises/easy/051-binary-search/Problem.md)) | Binary Search | `searching, arrays` | 15m |
| 052 | [Linear Search Multi]([exercises/easy/052-linear-search-multi/Problem.md](exercises/easy/052-linear-search-multi/Problem.md)) | Linear Scan | `searching, arrays` | 15m |
| 053 | [Count Char Case Insensitive]([exercises/easy/053-count-char-case-insensitive/Problem.md](exercises/easy/053-count-char-case-insensitive/Problem.md)) | String Iteration | `strings` | 10m |
| 054 | [Char Frequency Array]([exercises/easy/054-char-frequency-array/Problem.md](exercises/easy/054-char-frequency-array/Problem.md)) | Counting Array | `strings, arrays` | 15m |
| 055 | [Remove Duplicates Inplace]([exercises/easy/055-remove-duplicates-inplace/Problem.md](exercises/easy/055-remove-duplicates-inplace/Problem.md)) | Two Pointers | `arrays, two-pointers` | 15m |
| 056 | [Rotate Array]([exercises/easy/056-rotate-array/Problem.md](exercises/easy/056-rotate-array/Problem.md)) | Three-way Reversal | `arrays` | 15m |
| 057 | [Matrix Addition]([exercises/easy/057-matrix-addition/Problem.md](exercises/easy/057-matrix-addition/Problem.md)) | 2D Array Iteration | `arrays, matrix` | 15m |
| 058 | [Matrix Transpose]([exercises/easy/058-matrix-transpose/Problem.md](exercises/easy/058-matrix-transpose/Problem.md)) | Matrix Transposition | `arrays, matrix` | 15m |
| 059 | [Pascal Triangle]([exercises/easy/059-pascal-triangle/Problem.md](exercises/easy/059-pascal-triangle/Problem.md)) | Dynamic Programming (Bottom-Up) | `arrays, math` | 15m |
| 060 | [Min Max Single Pass]([exercises/easy/060-min-max-single-pass/Problem.md](exercises/easy/060-min-max-single-pass/Problem.md)) | Linear Scan | `arrays` | 15m |
| 061 | [Merge Sorted Arrays]([exercises/easy/061-merge-sorted-arrays/Problem.md](exercises/easy/061-merge-sorted-arrays/Problem.md)) | Two Pointers | `arrays, two-pointers` | 15m |
| 062 | [Missing Number]([exercises/easy/062-missing-number/Problem.md](exercises/easy/062-missing-number/Problem.md)) | Mathematical Summation / XOR | `math, arrays` | 15m |
| 063 | [Anagram Check]([exercises/easy/063-anagram-check/Problem.md](exercises/easy/063-anagram-check/Problem.md)) | Frequency Hash / Array Map | `strings` | 15m |
| 064 | [Count Vowels Consonants]([exercises/easy/064-count-vowels-consonants/Problem.md](exercises/easy/064-count-vowels-consonants/Problem.md)) | Linear Scan | `strings` | 15m |
| 065 | [Title Case]([exercises/easy/065-title-case/Problem.md](exercises/easy/065-title-case/Problem.md)) | String Tokenization / Builder | `strings` | 15m |
| 066 | [Majority Element]([exercises/easy/066-majority-element/Problem.md](exercises/easy/066-majority-element/Problem.md)) | Boyer-Moore Voting Algorithm | `arrays, algorithms` | 15m |
| 067 | [Is Array Sorted]([exercises/easy/067-is-array-sorted/Problem.md](exercises/easy/067-is-array-sorted/Problem.md)) | Linear Comparison Scan | `arrays` | 10m |
| 068 | [Second Largest]([exercises/easy/068-second-largest/Problem.md](exercises/easy/068-second-largest/Problem.md)) | Linear Scan / State Tracking | `arrays` | 15m |
| 069 | [Buy Sell Stock]([exercises/easy/069-buy-sell-stock/Problem.md](exercises/easy/069-buy-sell-stock/Problem.md)) | Kadane's variation / Min Tracking | `arrays, greedy` | 15m |
| 070 | [Remove Excess Spaces]([exercises/easy/070-remove-excess-spaces/Problem.md](exercises/easy/070-remove-excess-spaces/Problem.md)) | String Regex / Filtering | `strings` | 10m |
| 071 | [First Unique Char]([exercises/easy/071-first-unique-char/Problem.md](exercises/easy/071-first-unique-char/Problem.md)) | Frequency Hash / Map | `strings` | 15m |
| 072 | [Happy Number]([exercises/easy/072-happy-number/Problem.md](exercises/easy/072-happy-number/Problem.md)) | Floyd's Cycle Detection / Set | `math, algorithms` | 15m |
| 073 | [Substring Manual]([exercises/easy/073-substring-manual/Problem.md](exercises/easy/073-substring-manual/Problem.md)) | String Search / Sliding Window | `strings` | 15m |
| 074 | [Matrix Multiplication]([exercises/easy/074-matrix-multiplication/Problem.md](exercises/easy/074-matrix-multiplication/Problem.md)) | Matrix Multiplication | `arrays, matrix` | 15m |
| 075 | [Closest To Average]([exercises/easy/075-closest-to-average/Problem.md](exercises/easy/075-closest-to-average/Problem.md)) | Math / Single Pass Scan | `arrays` | 15m |
| 076 | [Star Pyramid]([exercises/easy/076-star-pyramid/Problem.md](exercises/easy/076-star-pyramid/Problem.md)) | String Building Pattern | `strings, loops` | 15m |
| 077 | [Star Diamond]([exercises/easy/077-star-diamond/Problem.md](exercises/easy/077-star-diamond/Problem.md)) | String Building Pattern | `strings, loops` | 15m |
| 078 | [Reverse Words]([exercises/easy/078-reverse-words/Problem.md](exercises/easy/078-reverse-words/Problem.md)) | String Tokenization / Builder | `strings` | 15m |
| 079 | [Perfect Number]([exercises/easy/079-perfect-number/Problem.md](exercises/easy/079-perfect-number/Problem.md)) | Factor Summation | `math` | 15m |
| 080 | [Roman To Integer]([exercises/easy/080-roman-to-integer/Problem.md](exercises/easy/080-roman-to-integer/Problem.md)) | Right-to-Left Accumulation / Map | `math, strings` | 15m |
<!-- END_PROBLEMS_EASY -->

## 🟠 Medium Exercises

<!-- START_PROBLEMS_MEDIUM -->
| # | Problem | Pattern | Tags | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| 081 | [Two Sum]([exercises/medium/081-two-sum/Problem.md](exercises/medium/081-two-sum/Problem.md)) | HashMap Lookup | `hashmap, arrays` | 15m |
| 082 | [Valid Parentheses]([exercises/medium/082-valid-parentheses/Problem.md](exercises/medium/082-valid-parentheses/Problem.md)) | Stack Processing | `stack, strings` | 15m |
| 083 | [Longest Substring Without Repeating]([exercises/medium/083-longest-substring-without-repeating/Problem.md](exercises/medium/083-longest-substring-without-repeating/Problem.md)) | Sliding Window | `strings, sliding-window, hashmap` | 20m |
| 084 | [Merge Sorted Array Inplace]([exercises/medium/084-merge-sorted-array-inplace/Problem.md](exercises/medium/084-merge-sorted-array-inplace/Problem.md)) | Two Pointers (Backwards) | `arrays, two-pointers` | 15m |
| 085 | [Move Zeroes]([exercises/medium/085-move-zeroes/Problem.md](exercises/medium/085-move-zeroes/Problem.md)) | Two Pointers | `arrays, two-pointers` | 15m |
| 086 | [Product Except Self]([exercises/medium/086-product-except-self/Problem.md](exercises/medium/086-product-except-self/Problem.md)) | Prefix & Suffix Products | `arrays` | 20m |
| 087 | [Kadanes Algorithm]([exercises/medium/087-kadanes-algorithm/Problem.md](exercises/medium/087-kadanes-algorithm/Problem.md)) | Dynamic Programming | `arrays, dynamic-programming` | 15m |
| 088 | [Sliding Window Maximum]([exercises/medium/088-sliding-window-maximum/Problem.md](exercises/medium/088-sliding-window-maximum/Problem.md)) | Monotonic Deque | `sliding-window, deque, arrays` | 25m |
| 089 | [Prefix Sum Query]([exercises/medium/089-prefix-sum-query/Problem.md](exercises/medium/089-prefix-sum-query/Problem.md)) | Prefix Sum Queries | `arrays, math` | 15m |
| 090 | [Search In Rotated]([exercises/medium/090-search-in-rotated/Problem.md](exercises/medium/090-search-in-rotated/Problem.md)) | Rotated Binary Search | `searching, arrays` | 20m |
| 091 | [Implement Stack Array]([exercises/medium/091-implement-stack-array/Problem.md](exercises/medium/091-implement-stack-array/Problem.md)) | Array Emulation | `arrays, stack` | 15m |
| 092 | [Implement Queue Array]([exercises/medium/092-implement-queue-array/Problem.md](exercises/medium/092-implement-queue-array/Problem.md)) | Array Emulation | `arrays, queue` | 15m |
| 093 | [Group Anagrams]([exercises/medium/093-group-anagrams/Problem.md](exercises/medium/093-group-anagrams/Problem.md)) | HashMap Buckets | `hashmap, strings, sorting` | 20m |
| 094 | [Spiral Matrix]([exercises/medium/094-spiral-matrix/Problem.md](exercises/medium/094-spiral-matrix/Problem.md)) | Matrix Traversal Boundaries | `matrix, arrays` | 20m |
| 095 | [3Sum]([exercises/medium/095-3sum/Problem.md](exercises/medium/095-3sum/Problem.md)) | Sort + Two Pointers | `arrays, two-pointers` | 25m |
| 096 | [Container With Most Water]([exercises/medium/096-container-with-most-water/Problem.md](exercises/medium/096-container-with-most-water/Problem.md)) | Two Pointers | `arrays, two-pointers` | 20m |
| 097 | [Find All Duplicates]([exercises/medium/097-find-all-duplicates/Problem.md](exercises/medium/097-find-all-duplicates/Problem.md)) | In-place Sign Negation | `arrays` | 20m |
| 098 | [Longest Palindromic Substring]([exercises/medium/098-longest-palindromic-substring/Problem.md](exercises/medium/098-longest-palindromic-substring/Problem.md)) | Expand Around Center | `strings, dynamic-programming` | 25m |
| 099 | [Kth Largest Element]([exercises/medium/099-kth-largest-element/Problem.md](exercises/medium/099-kth-largest-element/Problem.md)) | Min-Heap / Quickselect | `arrays, heap` | 20m |
| 100 | [Subarray Sum Equals K]([exercises/medium/100-subarray-sum-equals-k/Problem.md](exercises/medium/100-subarray-sum-equals-k/Problem.md)) | Prefix Sum + HashMap | `hashmap, arrays` | 25m |
| 101 | [Min Stack]([exercises/medium/101-min-stack/Problem.md](exercises/medium/101-min-stack/Problem.md)) | Design Stack | `stack, design` | 20m |
| 102 | [Gas Station]([exercises/medium/102-gas-station/Problem.md](exercises/medium/102-gas-station/Problem.md)) | Greedy / Single Loop Scan | `arrays, greedy` | 20m |
| 103 | [Rotate Image]([exercises/medium/103-rotate-image/Problem.md](exercises/medium/103-rotate-image/Problem.md)) | Matrix In-place Transpose & Reverse | `matrix, arrays` | 20m |
| 104 | [Set Matrix Zeroes]([exercises/medium/104-set-matrix-zeroes/Problem.md](exercises/medium/104-set-matrix-zeroes/Problem.md)) | Matrix Marking | `matrix, arrays` | 20m |
| 105 | [Permutations]([exercises/medium/105-permutations/Problem.md](exercises/medium/105-permutations/Problem.md)) | Backtracking / Recursion | `backtracking, recursion, algorithms` | 25m |
<!-- END_PROBLEMS_MEDIUM -->

## 🔴 Hard Exercises

<!-- START_PROBLEMS_HARD -->
| # | Problem | Pattern | Tags | Est. Time |
| :--- | :--- | :--- | :--- | :--- |
| 106 | [Sudoku Validator]([exercises/hard/106-sudoku-validator/Problem.md](exercises/hard/106-sudoku-validator/Problem.md)) | Matrix Hashing | `matrix, hashmap, logic` | 25m |
| 107 | [N Queens]([exercises/hard/107-n-queens/Problem.md](exercises/hard/107-n-queens/Problem.md)) | Backtracking / Recursion | `backtracking, recursion` | 30m |
| 108 | [Word Search Ii]([exercises/hard/108-word-search-ii/Problem.md](exercises/hard/108-word-search-ii/Problem.md)) | Backtracking + Trie | `backtracking, trie, matrix` | 30m |
| 109 | [Maze Solver]([exercises/hard/109-maze-solver/Problem.md](exercises/hard/109-maze-solver/Problem.md)) | BFS / Shortest Path | `graphs, bfs, matrix` | 25m |
| 110 | [Bfs Graph]([exercises/hard/110-bfs-graph/Problem.md](exercises/hard/110-bfs-graph/Problem.md)) | BFS Traversal | `graphs, bfs` | 20m |
| 111 | [Dfs Graph]([exercises/hard/111-dfs-graph/Problem.md](exercises/hard/111-dfs-graph/Problem.md)) | DFS Traversal / Recursion | `graphs, dfs` | 20m |
| 112 | [Dijkstra Algorithm]([exercises/hard/112-dijkstra-algorithm/Problem.md](exercises/hard/112-dijkstra-algorithm/Problem.md)) | Shortest Path (Greedy) | `graphs, dijkstra, greedy` | 25m |
| 113 | [Topological Sort]([exercises/hard/113-topological-sort/Problem.md](exercises/hard/113-topological-sort/Problem.md)) | Kahn's Algorithm (BFS) | `graphs, topological-sort` | 25m |
| 114 | [Coin Change]([exercises/hard/114-coin-change/Problem.md](exercises/hard/114-coin-change/Problem.md)) | Dynamic Programming (Tabulation) | `dynamic-programming` | 25m |
| 115 | [Knapsack 01]([exercises/hard/115-knapsack-01/Problem.md](exercises/hard/115-knapsack-01/Problem.md)) | Dynamic Programming (Tabulation) | `dynamic-programming` | 25m |
| 116 | [Longest Increasing Subsequence]([exercises/hard/116-longest-increasing-subsequence/Problem.md](exercises/hard/116-longest-increasing-subsequence/Problem.md)) | DP with Binary Search / Patience Sorting | `dynamic-programming, binary-search` | 25m |
| 117 | [Edit Distance]([exercises/hard/117-edit-distance/Problem.md](exercises/hard/117-edit-distance/Problem.md)) | Dynamic Programming (Tabulation) | `dynamic-programming, strings` | 25m |
| 118 | [Lru Cache]([exercises/hard/118-lru-cache/Problem.md](exercises/hard/118-lru-cache/Problem.md)) | Design Cache Structure / Doubly Linked List + HashMap | `design, hashmap, doubly-linked-list` | 30m |
| 119 | [Merge K Sorted Lists]([exercises/hard/119-merge-k-sorted-lists/Problem.md](exercises/hard/119-merge-k-sorted-lists/Problem.md)) | Min-Heap Merge | `arrays, heap, sorting` | 25m |
| 120 | [Median Two Sorted Arrays]([exercises/hard/120-median-two-sorted-arrays/Problem.md](exercises/hard/120-median-two-sorted-arrays/Problem.md)) | Partitioning Binary Search | `arrays, binary-search` | 30m |
<!-- END_PROBLEMS_HARD -->

---


## 📚 Recommended Resources

### Books
- *Clean Code* by Robert C. Martin
- *Introduction to Algorithms (CLRS)* by Cormen, Leiserson, Rivest, and Stein
- *Cracking the Coding Interview* by Gayle Laakmann McDowell
- *Effective Java* by Joshua Bloch

### Courses
- *Algorithms, Part I & II* (Princeton University via Coursera)
- *Mastering the Software Engineering Interview* (NeetCode)

### YouTube Channels
- [NeetCode](https://www.youtube.com/@NeetCode)
- [WilliamFiset](https://www.youtube.com/@WilliamFiset)
- [Abdul Bari](https://www.youtube.com/@abdul_bari)

### Competitive Programming & Interview Practice
- [LeetCode](https://leetcode.com/)
- [HackerRank](https://www.hackerrank.com/)
- [Codewars](https://www.codewars.com/)

---

## 🙋 FAQ

#### Q: Why are Solutions static and without Scanner input?
A: High-quality software engineering separates business logic from I/O. By passing parameters directly to `Solution.solve()`, we make code testable, reusable, and aligned with professional APIs and LeetCode standards.

#### Q: How do I add my own exercises?
A: Check out [CONTRIBUTING.md](CONTRIBUTING.md) and use our Python script helper `python scripts/create-problem.py <number> <name> <difficulty>` to auto-scaffold a new problem.
