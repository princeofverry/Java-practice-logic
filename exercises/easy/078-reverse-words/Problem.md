# 078 - Reverse Words

## Difficulty
Easy

## Problem Description
Reverse the order of words in a sentence. Ignore multiple spaces between words, trimming ends. E.g. 'the sky is blue' -> 'blue is sky the'. Return empty string if null.

## Input Format
String s.

## Output Format
String reversed.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"s": "the sky is blue"}
```
**Output:**
```text
blue is sky the
```

## Hints
<details>
<summary>Hint 1</summary>
Trim and split the string using regex \\s+
</details>

<details>
<summary>Hint 2</summary>
Iterate split tokens array backwards
</details>

<details>
<summary>Hint 3</summary>
Append words to StringBuilder separated by space
</details>


