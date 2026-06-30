# 070 - Remove Excess Spaces

## Difficulty
Easy

## Problem Description
Remove multiple spaces and excess whitespace in a string. Convert all intermediate double spaces to single spaces, and trim leading/trailing spaces. Null s returns null.

## Input Format
String s.

## Output Format
String cleaned.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"s": "   hello    world   "}
```
**Output:**
```text
hello world
```

## Hints
<details>
<summary>Hint 1</summary>
Trim spaces first using trim()
</details>

<details>
<summary>Hint 2</summary>
Use replaceAll with regular expression \\s+ to match multiple spaces
</details>

<details>
<summary>Hint 3</summary>
Replace them with a single space character
</details>


