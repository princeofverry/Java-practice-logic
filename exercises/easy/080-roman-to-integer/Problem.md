# 080 - Roman to Integer

## Difficulty
Easy

## Problem Description
Convert a Roman numeral string (e.g. 'III', 'LVIII', 'MCMXCIV') to its integer value. Input contains only standard uppercase Roman characters (I, V, X, L, C, D, M).

## Input Format
String s.

## Output Format
int value.

## Constraints
s length >= 1

## Examples
### Example 1
**Input:**
```text
{"s": "MCMXCIV"}
```
**Output:**
```text
1994
```

## Hints
<details>
<summary>Hint 1</summary>
Traverse the string character by character
</details>

<details>
<summary>Hint 2</summary>
Compare current value with next character's value
</details>

<details>
<summary>Hint 3</summary>
If next character's value is larger, subtract current value; otherwise add it
</details>


