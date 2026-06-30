# 013 - Prime Number

## Difficulty
Beginner

## Problem Description
Check if a number is prime. Numbers <= 1 are not prime. Prime numbers are divisible only by 1 and itself.

## Input Format
int n.

## Output Format
boolean true if prime, false otherwise.

## Constraints
-2^31 <= n <= 2^31 - 1

## Examples
### Example 1
**Input:**
```text
{"n": 17}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Any number less than or equal to 1 is not prime
</details>

<details>
<summary>Hint 2</summary>
Check divisors up to square root of n (i * i <= n)
</details>

<details>
<summary>Hint 3</summary>
Increment division loops by 2 after checking for even numbers
</details>


