# 082 - Valid Parentheses

## Difficulty
Medium

## Problem Description
Given a string containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

## Input Format
String s.

## Output Format
boolean isValid.

## Constraints
s contains only brackets

## Examples
### Example 1
**Input:**
```text
{"s": "()[]{}"}
```
**Output:**
```text
True
```

## Hints
<details>
<summary>Hint 1</summary>
Push opening brackets onto stack
</details>

<details>
<summary>Hint 2</summary>
For closing brackets, pop and verify matching
</details>

<details>
<summary>Hint 3</summary>
Stack must be empty at the end
</details>


