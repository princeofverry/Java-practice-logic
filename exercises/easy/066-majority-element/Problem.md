# 066 - Majority Element

## Difficulty
Easy

## Problem Description
Find the majority element in an array (element that appears more than floor(N/2) times). You may assume that the majority element always exists.

## Input Format
int[] nums.

## Output Format
int majority.

## Constraints
nums is not empty

## Examples
### Example 1
**Input:**
```text
{"nums": [3, 2, 3]}
```
**Output:**
```text
3
```

## Hints
<details>
<summary>Hint 1</summary>
Use Boyer-Moore Voting Algorithm
</details>

<details>
<summary>Hint 2</summary>
Maintain a candidate element and a count
</details>

<details>
<summary>Hint 3</summary>
Increment count for matches, decrement otherwise
</details>


