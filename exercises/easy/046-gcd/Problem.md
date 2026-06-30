# 046 - Greatest Common Divisor (GCD)

## Difficulty
Easy

## Problem Description
Calculate the Greatest Common Divisor (GCD) of two non-negative integers a and b using the Euclidean algorithm.

## Input Format
int a, int b.

## Output Format
int gcd.

## Constraints
a, b >= 0

## Examples
### Example 1
**Input:**
```text
{"a": 48, "b": 18}
```
**Output:**
```text
6
```

## Hints
<details>
<summary>Hint 1</summary>
Use the Euclidean algorithm: gcd(a, b) = gcd(b, a % b)
</details>

<details>
<summary>Hint 2</summary>
Loop until b becomes 0
</details>

<details>
<summary>Hint 3</summary>
Return a as the final result
</details>


