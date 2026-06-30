# 047 - Least Common Multiple (LCM)

## Difficulty
Easy

## Problem Description
Calculate the Least Common Multiple (LCM) of two non-negative integers a and b. Formula: LCM(a, b) = (a * b) / GCD(a, b). Return 0 if either is 0.

## Input Format
int a, int b.

## Output Format
int lcm.

## Constraints
a, b >= 0

## Examples
### Example 1
**Input:**
```text
{"a": 12, "b": 18}
```
**Output:**
```text
36
```

## Hints
<details>
<summary>Hint 1</summary>
Find the Greatest Common Divisor (GCD) of a and b first
</details>

<details>
<summary>Hint 2</summary>
Compute LCM = (a * b) / GCD(a, b)
</details>

<details>
<summary>Hint 3</summary>
Cast to long to prevent overflow during multiplication
</details>


