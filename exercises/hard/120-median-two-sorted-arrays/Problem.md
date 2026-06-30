# 120 - Median of Two Sorted Arrays

## Difficulty
Hard

## Problem Description
Find the median of two sorted arrays nums1 and nums2. Overall run time complexity must be O(log(M+N)). Return double representation.

## Input Format
int[] nums1, int[] nums2.

## Output Format
double median.

## Constraints
nums1 and nums2 are sorted

## Examples
### Example 1
**Input:**
```text
{"nums1": [1, 3], "nums2": [2]}
```
**Output:**
```text
2.0
```

## Hints
<details>
<summary>Hint 1</summary>
Run binary search on partitions of the shorter array nums1
</details>

<details>
<summary>Hint 2</summary>
Partition arrays such that left half count equals right half count
</details>

<details>
<summary>Hint 3</summary>
Ensure left elements are smaller than or equal to right elements
</details>


