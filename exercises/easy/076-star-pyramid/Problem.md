# 076 - Star Pyramid

## Difficulty
Easy

## Problem Description
Build a star pyramid pattern of height N. Return a list of strings representing the rows. Row i has N - i - 1 spaces followed by 2*i + 1 stars. Return empty list if height <= 0.

## Input Format
int height.

## Output Format
List<String> rows.

## Constraints
height <= 50

## Examples
### Example 1
**Input:**
```text
{"height": 3}
```
**Output:**
```text
['  *', ' ***', '*****']
```

## Hints
<details>
<summary>Hint 1</summary>
Spaces count for row i is height - i - 1
</details>

<details>
<summary>Hint 2</summary>
Stars count is 2 * i + 1
</details>

<details>
<summary>Hint 3</summary>
Use StringBuilder or repeat() function to construct rows
</details>


