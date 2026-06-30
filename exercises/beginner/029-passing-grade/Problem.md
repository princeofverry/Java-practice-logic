# 029 - Passing Grade

## Difficulty
Beginner

## Problem Description
Determine if a student passes a course. Requirements: score >= 70.0 AND attendancePct >= 80.0. Return true if passed, false otherwise.

## Input Format
double score, double attendancePct.

## Output Format
boolean passed.

## Constraints
0.0 <= score, attendancePct <= 100.0

## Examples
### Example 1
**Input:**
```text
{"score": 75.0, "attendancePct": 85.0}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Combine both checks using && logical operator
</details>

<details>
<summary>Hint 2</summary>
Check exact boundaries (score = 70.0, attendance = 80.0)
</details>

<details>
<summary>Hint 3</summary>
Floating-point comparisons are standard
</details>


