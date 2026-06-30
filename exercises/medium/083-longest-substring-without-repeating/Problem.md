# 083 - Longest Substring Without Repeating

## Difficulty
Medium

## Problem Description
Find the length of the longest substring without repeating characters.

## Input Format
String s.

## Output Format
int length.

## Constraints
s length <= 5 * 10^4

## Examples
### Example 1
**Input:**
```text
{"s": "abcabcbb"}
```
**Output:**
```text
3
```

## Hints
<details>
<summary>Hint 1</summary>
Use a sliding window technique with left and right pointers
</details>

<details>
<summary>Hint 2</summary>
Map character to its last seen index
</details>

<details>
<summary>Hint 3</summary>
Adjust left boundary when duplicate is seen
</details>


