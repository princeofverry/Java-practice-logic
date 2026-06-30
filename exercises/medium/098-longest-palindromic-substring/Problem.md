# 098 - Longest Palindromic Substring

## Difficulty
Medium

## Problem Description
Find the longest palindromic substring in a string s.

## Input Format
String s.

## Output Format
String longestPalindrome.

## Constraints
s length <= 1000

## Examples
### Example 1
**Input:**
```text
{"s": "babad"}
```
**Output:**
```text
bab
```

## Hints
<details>
<summary>Hint 1</summary>
Every palindrome has a center index
</details>

<details>
<summary>Hint 2</summary>
Expand outwards checking character equality
</details>

<details>
<summary>Hint 3</summary>
Evaluate odd (expand(i, i)) and even (expand(i, i+1)) centers
</details>


