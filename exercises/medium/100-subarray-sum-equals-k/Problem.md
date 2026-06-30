# 100 - Subarray Sum Equals K

## Difficulty
Medium

## Problem Description
Count total contiguous subarrays whose sum equals target K.

## Input Format
int[] nums, int k.

## Output Format
int count.

## Constraints
1 <= nums.length <= 2 * 10^4

## Examples
### Example 1
**Input:**
```text
{"nums": [1, 1, 1], "k": 2}
```
**Output:**
```text
2
```

## Hints
<details>
<summary>Hint 1</summary>
Accumulate prefix sums dynamically
</details>

<details>
<summary>Hint 2</summary>
Store prefix sum frequencies in a HashMap
</details>

<details>
<summary>Hint 3</summary>
Look for sum - k presence in the HashMap
</details>


