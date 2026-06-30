# 099 - Kth Largest Element

## Difficulty
Medium

## Problem Description
Find the Kth largest element in an unsorted array. Return value. You may assume K is valid.

## Input Format
int[] nums, int k.

## Output Format
int value.

## Constraints
1 <= k <= nums.length <= 10^5

## Examples
### Example 1
**Input:**
```text
{"nums": [3, 2, 1, 5, 6, 4], "k": 2}
```
**Output:**
```text
5
```

## Hints
<details>
<summary>Hint 1</summary>
Use a Min-Heap of size k
</details>

<details>
<summary>Hint 2</summary>
Maintain heap size by popping smallest element
</details>

<details>
<summary>Hint 3</summary>
Top of heap contains Kth largest value
</details>


