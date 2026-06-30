# 096 - Container With Most Water

## Difficulty
Medium

## Problem Description
Find two lines that together with x-axis form a container containing the most water. Return max area.

## Input Format
int[] height.

## Output Format
int maxArea.

## Constraints
2 <= height.length <= 10^5

## Examples
### Example 1
**Input:**
```text
{"height": [1, 8, 6, 2, 5, 4, 8, 3, 7]}
```
**Output:**
```text
49
```

## Hints
<details>
<summary>Hint 1</summary>
Start two pointers at opposite ends of the array
</details>

<details>
<summary>Hint 2</summary>
Calculate area = width * min(height[left], height[right])
</details>

<details>
<summary>Hint 3</summary>
Advance pointer with shorter line length to look for taller lines
</details>


