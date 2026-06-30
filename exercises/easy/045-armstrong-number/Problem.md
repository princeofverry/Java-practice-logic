# 045 - Armstrong Number

## Difficulty
Easy

## Problem Description
Check if a number is an Armstrong number (Narcissistic number), where the sum of its digits raised to the power of the number of digits equals the original number. Negative numbers return false.

## Input Format
int n.

## Output Format
boolean isArmstrong.

## Constraints
n <= 10^7

## Examples
### Example 1
**Input:**
```text
{"n": 153}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Count the number of digits in the integer first
</details>

<details>
<summary>Hint 2</summary>
Raise each digit to that count and sum them up
</details>

<details>
<summary>Hint 3</summary>
Compare the sum to the original number
</details>


