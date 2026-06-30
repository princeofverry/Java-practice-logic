# 014 - Multiples of K

## Difficulty
Beginner

## Problem Description
Find all multiples of K within a closed range [start, end]. If start > end or K == 0, return empty array.

## Input Format
int start, int end, int k.

## Output Format
int[] multiples.

## Constraints
-10^4 <= start, end, k <= 10^4

## Examples
### Example 1
**Input:**
```text
{"start": 1, "end": 10, "k": 3}
```
**Output:**
```text
[3, 6, 9]
```

## Hints
<details>
<summary>Hint 1</summary>
Use modulo operator to detect multiples
</details>

<details>
<summary>Hint 2</summary>
Handle edge case where range is invalid
</details>

<details>
<summary>Hint 3</summary>
Create a dynamic list and copy to array at the end
</details>


