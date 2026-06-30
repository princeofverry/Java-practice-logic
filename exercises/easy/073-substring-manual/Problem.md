# 073 - Substring Manual

## Difficulty
Easy

## Problem Description
Check if sub is a substring of s without using s.contains() or s.indexOf(). Return starting index of match, or -1 if not found. If sub is empty, return 0. If s is null or sub is null, return -1.

## Input Format
String s, String sub.

## Output Format
int startIdx.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"s": "hello", "sub": "ell"}
```
**Output:**
```text
1
```

## Hints
<details>
<summary>Hint 1</summary>
Scan index positions from 0 up to s.length() - sub.length()
</details>

<details>
<summary>Hint 2</summary>
Run nested loop checking consecutive character matches
</details>

<details>
<summary>Hint 3</summary>
Return start index upon matching full sub length
</details>


