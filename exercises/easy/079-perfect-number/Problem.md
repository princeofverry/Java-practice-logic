# 079 - Perfect Number

## Difficulty
Easy

## Problem Description
Check if an integer is a perfect number. A perfect number is equal to the sum of its positive proper divisors (excluding itself). Numbers <= 0 return false.

## Input Format
int n.

## Output Format
boolean isPerfect.

## Constraints
n <= 10^7

## Examples
### Example 1
**Input:**
```text
{"n": 6}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Iterate check up to square root of n
</details>

<details>
<summary>Hint 2</summary>
Add both i and n / i when a factor is found
</details>

<details>
<summary>Hint 3</summary>
Ensure not to count factors like n or square root duplicates twice
</details>


