# 009 - Simple Calculator

## Difficulty
Beginner

## Problem Description
Evaluate basic arithmetic operations (+, -, *, /). If the operator is division and b is 0.0, return Double.NaN.

## Input Format
double a, double b, char op.

## Output Format
double result.

## Constraints
op in ['+', '-', '*', '/']

## Examples
### Example 1
**Input:**
```text
{"a": 10.0, "b": 5.0, "op": "+"}
```
**Output:**
```text
15.0
```

## Hints
<details>
<summary>Hint 1</summary>
Leverage modern Java switch expression
</details>

<details>
<summary>Hint 2</summary>
Watch out for divide-by-zero cases
</details>

<details>
<summary>Hint 3</summary>
Ensure fallback for illegal operators
</details>


