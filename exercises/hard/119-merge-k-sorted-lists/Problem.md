# 119 - Merge k Sorted Lists

## Difficulty
Hard

## Problem Description
Merge k sorted integer lists (represented as a 2D integer array matrix) into a single sorted flat array. Time complexity should be O(N log K) using a Priority Queue.

## Input Format
int[][] lists.

## Output Format
int[] merged.

## Constraints
Each list in matrix lists is sorted

## Examples
### Example 1
**Input:**
```text
{"lists": [[1, 4, 5], [1, 3, 4], [2, 6]]}
```
**Output:**
```text
[1, 1, 2, 3, 4, 4, 5, 6]
```

## Hints
<details>
<summary>Hint 1</summary>
Use a PriorityQueue (Min-Heap) to track active heads of lists
</details>

<details>
<summary>Hint 2</summary>
Push first element of each list into Min-Heap
</details>

<details>
<summary>Hint 3</summary>
Pop smallest element, insert into output, and push next element from that same list
</details>


