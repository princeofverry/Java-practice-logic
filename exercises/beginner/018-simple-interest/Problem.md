# 018 - Simple Interest

## Difficulty
Beginner

## Problem Description
Calculate simple interest given principal, rate (percentage), and time (years). Formula: Interest = Principal * Rate * Time / 100.

## Input Format
double principal, double rate, double time.

## Output Format
double interest.

## Constraints
principal, rate, time >= 0

## Examples
### Example 1
**Input:**
```text
{"principal": 1000.0, "rate": 5.0, "time": 2.0}
```
**Output:**
```text
100.0
```

## Hints
<details>
<summary>Hint 1</summary>
Multiply all arguments together
</details>

<details>
<summary>Hint 2</summary>
Divide by 100.0 to account for rate percentage
</details>

<details>
<summary>Hint 3</summary>
Zero value parameters return zero interest
</details>


