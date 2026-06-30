# 044 - Palindrome Number

## Difficulty
Easy

## Problem Description
Check if an integer is a palindrome without converting it to a string. Negative integers are not palindromes.

## Input Format
int n.

## Output Format
boolean isPalindrome.

## Constraints
-2^31 <= n <= 2^31 - 1

## Examples
### Example 1
**Input:**
```text
{"n": 121}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Any negative number is not a palindrome
</details>

<details>
<summary>Hint 2</summary>
Rebuild the number backwards by extracting digits
</details>

<details>
<summary>Hint 3</summary>
Compare reconstructed value with original input value
</details>


