# 093 - Group Anagrams

## Difficulty
Medium

## Problem Description
Group word anagrams together into sublists. E.g. ['eat', 'tea', 'tan', 'ate', 'nat', 'bat'] -> [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']].

## Input Format
String[] strs.

## Output Format
List<List<String>> grouped.

## Constraints
strs is not null

## Examples
### Example 1
**Input:**
```text
{"strs": ["eat", "tea", "tan", "ate", "nat", "bat"]}
```
**Output:**
```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

## Hints
<details>
<summary>Hint 1</summary>
Sort character array of each string to use as HashMap key
</details>

<details>
<summary>Hint 2</summary>
All anagram strings will map to the exact same sorted key
</details>

<details>
<summary>Hint 3</summary>
Return values of HashMap as grouped list
</details>


