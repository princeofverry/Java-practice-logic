# 017 - Leap Year

## Difficulty
Beginner

## Problem Description
Check if a given year is a leap year. Leap years are divisible by 4, but not by 100, unless also divisible by 400.

## Input Format
int year.

## Output Format
boolean true if leap, false otherwise.

## Constraints
0 <= year <= 9999

## Examples
### Example 1
**Input:**
```text
{"year": 2000}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Evaluate divisibility by 400 first
</details>

<details>
<summary>Hint 2</summary>
If not divisible by 400, divisibility by 100 makes it non-leap
</details>

<details>
<summary>Hint 3</summary>
If neither of those, divisibility by 4 makes it leap
</details>


