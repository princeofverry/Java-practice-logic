# 084 - Merge Sorted Array In-Place

## Difficulty
Medium

## Problem Description
Merge sorted array nums2 into nums1 in-place. nums1 has a size of m + n where first m elements represent valid elements.

## Input Format
int[] nums1, int m, int[] nums2, int n.

## Output Format
int[] merged nums1.

## Constraints
nums1 size is m+n

## Examples
### Example 1
**Input:**
```text
{"nums1": [1, 2, 3, 0, 0, 0], "m": 3, "nums2": [2, 5, 6], "n": 3}
```
**Output:**
```text
[1, 2, 2, 3, 5, 6]
```

## Hints
<details>
<summary>Hint 1</summary>
Start comparisons from the end of both arrays
</details>

<details>
<summary>Hint 2</summary>
Write elements backwards into the space in nums1
</details>

<details>
<summary>Hint 3</summary>
Handle leftover nums2 elements
</details>


