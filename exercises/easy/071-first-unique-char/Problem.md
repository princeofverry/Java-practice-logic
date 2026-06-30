# 071 - First Unique Character

## Difficulty
Easy

## Problem Description
Find the index of the first non-repeating character in a string. Return -1 if no such character exists. Null s returns -1.

## Input Format
String s.

## Output Format
int index.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"s": "leetcode"}
```
**Output:**
```text
0
```

## Hints
<details>
<summary>Hint 1</summary>
Build a character frequency lookup map/array in the first pass
</details>

<details>
<summary>Hint 2</summary>
Iterate over the string again in the second pass
</details>

<details>
<summary>Hint 3</summary>
Return index of character with count == 1
</details>


