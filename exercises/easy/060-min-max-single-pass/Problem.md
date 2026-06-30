# 060 - Min Max Single Pass

## Difficulty
Easy

## Problem Description
Find the minimum and maximum value of an array in a single loop traversal. Return [min, max] as an integer array of size 2. Return empty array if input is null or empty.

## Input Format
int[] arr.

## Output Format
int[] containing [min, max].

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"arr": [3, 1, 9, 2, 8]}
```
**Output:**
```text
[1, 9]
```

## Hints
<details>
<summary>Hint 1</summary>
Initialize min and max with the first element of the array
</details>

<details>
<summary>Hint 2</summary>
Scan from index 1 to the end
</details>

<details>
<summary>Hint 3</summary>
Update min and max concurrently inside the loop
</details>


