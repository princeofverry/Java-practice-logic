# 068 - Second Largest

## Difficulty
Easy

## Problem Description
Find the second largest unique value in an array in a single traversal pass. Return Integer.MIN_VALUE if array length < 2 or no second largest exists.

## Input Format
int[] arr.

## Output Format
int secondLargest.

## Constraints
None

## Examples
### Example 1
**Input:**
```text
{"arr": [1, 2, 3]}
```
**Output:**
```text
2
```

## Hints
<details>
<summary>Hint 1</summary>
Initialize 'largest' and 'second' as Integer.MIN_VALUE
</details>

<details>
<summary>Hint 2</summary>
Iterate and update largest and second based on comparisons
</details>

<details>
<summary>Hint 3</summary>
Ensure to ignore duplicate values of largest when updating second
</details>


