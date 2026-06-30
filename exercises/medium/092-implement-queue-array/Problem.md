# 092 - Implement Queue using Array

## Difficulty
Medium

## Problem Description
Simulate Queue operations using a circular array. ops list contains enqueue, dequeue, or peek. vals list contains arguments (for enqueue only). Return array of outputs (dequeue/peek returns value, enqueue returns 0).

## Input Format
String[] ops, int[] vals.

## Output Format
int[] outputs.

## Constraints
ops.length == vals.length

## Examples
### Example 1
**Input:**
```text
{"ops": ["enqueue", "enqueue", "peek"], "vals": [5, 10, 0]}
```
**Output:**
```text
[0, 0, 5]
```

## Hints
<details>
<summary>Hint 1</summary>
circular queue uses (idx + 1) % capacity for pointer navigation
</details>

<details>
<summary>Hint 2</summary>
Track size to easily detect empty/full states
</details>

<details>
<summary>Hint 3</summary>
Head points to front of queue, tail points to next write slot
</details>


