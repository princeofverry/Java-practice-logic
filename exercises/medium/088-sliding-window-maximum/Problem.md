# 088 - Sliding Window Maximum

## Difficulty
Medium

## Problem Description
Find the maximum value inside each sliding window of size k moving across an array.

## Input Format
int[] nums, int k.

## Output Format
int[] maxValues.

## Constraints
1 <= nums.length <= 10^5, k <= nums.length

## Examples
### Example 1
**Input:**
```text
{"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3}
```
**Output:**
```text
[3, 3, 5, 5, 6, 7]
```

## Hints
<details>
<summary>Hint 1</summary>
Use a Monotonic Double-Ended Queue (Deque)
</details>

<details>
<summary>Hint 2</summary>
Store element indices in the Deque to easily drop expired elements
</details>

<details>
<summary>Hint 3</summary>
Front of Deque holds index of window maximum value
</details>


