# 077 - Star Diamond

## Difficulty
Easy

## Problem Description
Build a star diamond pattern of size N (height is 2*N - 1). E.g. N=2 -> [' *', '***', ' *']. Return empty list if N <= 0.

## Input Format
int n.

## Output Format
List<String> rows.

## Constraints
n <= 30

## Examples
### Example 1
**Input:**
```text
{"n": 2}
```
**Output:**
```text
[' *', '***', ' *']
```

## Hints
<details>
<summary>Hint 1</summary>
Generate top triangle including center row first
</details>

<details>
<summary>Hint 2</summary>
Generate bottom triangle by counting downwards
</details>

<details>
<summary>Hint 3</summary>
Maintain index mappings to calculate spaces and stars
</details>


