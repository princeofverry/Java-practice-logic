# 015 - Sum of Digits

## Difficulty
Beginner

## Problem Description
Calculate the sum of all digits of an integer. Disregard negative signs (e.g. -123 -> 6).

## Input Format
int n.

## Output Format
int sum.

## Constraints
-2^31 <= n <= 2^31 - 1

## Examples
### Example 1
**Input:**
```text
{"n": 123}
```
**Output:**
```text
6
```

## Hints
<details>
<summary>Hint 1</summary>
Use Math.abs to disregard negative sign
</details>

<details>
<summary>Hint 2</summary>
Extract last digit using modulo 10
</details>

<details>
<summary>Hint 3</summary>
Chop last digit off using division by 10
</details>


