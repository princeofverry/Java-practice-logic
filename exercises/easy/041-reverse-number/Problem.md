# 041 - Reverse Number

## Difficulty
Easy

## Problem Description
Reverse the digits of an integer n. Keep the sign intact. E.g. 1234 -> 4321, -123 -> -321. Avoid overflow (if it overflows 32-bit signed integer range, return 0).

## Input Format
int n.

## Output Format
int reversed.

## Constraints
-2^31 <= n <= 2^31 - 1

## Examples
### Example 1
**Input:**
```text
{"n": 1234}
```
**Output:**
```text
4321
```

## Hints
<details>
<summary>Hint 1</summary>
Extract digits using % 10
</details>

<details>
<summary>Hint 2</summary>
Multiply reversed result by 10 and add the digit
</details>

<details>
<summary>Hint 3</summary>
Use long to detect 32-bit signed integer overflow
</details>


