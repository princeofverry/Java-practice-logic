# 054 - Frekuensi Karakter Array

## Difficulty
Easy

## Problem Description
Count frequency of lowercase letters 'a' through 'z' in string s. Return as an integer array of size 26. Ignore other characters (uppercase, spaces, punctuation). Null returns array of 26 zeros.

## Input Format
String s.

## Output Format
int[] frequency of size 26.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"s": "cab"}
```
**Output:**
```text
[1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
```

## Hints
<details>
<summary>Hint 1</summary>
Create an array of size 26
</details>

<details>
<summary>Hint 2</summary>
Map character to index: index = char - 'a'
</details>

<details>
<summary>Hint 3</summary>
Increment matching index slot for valid lowercase characters
</details>


