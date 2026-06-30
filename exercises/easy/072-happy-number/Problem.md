# 072 - Happy Number

## Difficulty
Easy

## Problem Description
Determine if a number n is happy. A happy number is defined by replacing the number by the sum of squares of its digits, repeating the process until the number equals 1 (where it stays), or loops endlessly in a cycle which does not include 1.

## Input Format
int n.

## Output Format
boolean isHappy.

## Constraints
n > 0

## Examples
### Example 1
**Input:**
```text
{"n": 19}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Extract digits and sum their squares using helper method
</details>

<details>
<summary>Hint 2</summary>
Use a HashSet to detect infinite loops
</details>

<details>
<summary>Hint 3</summary>
If number reaches 1, return true
</details>


