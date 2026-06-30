# 037 - Even Countdown

## Difficulty
Beginner

## Problem Description
Generate a descending array of even numbers starting from N down to 2. If N is odd, start from N-1.

## Input Format
int n.

## Output Format
int[] evenNumbers.

## Constraints
n >= 0

## Examples
### Example 1
**Input:**
```text
{"n": 8}
```
**Output:**
```text
[8, 6, 4, 2]
```

## Hints
<details>
<summary>Hint 1</summary>
Check if N is odd; if so, subtract 1
</details>

<details>
<summary>Hint 2</summary>
Loop downwards with decrement of 2
</details>

<details>
<summary>Hint 3</summary>
Terminate when number falls below 2
</details>


