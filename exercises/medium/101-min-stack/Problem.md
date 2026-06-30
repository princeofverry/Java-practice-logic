# 101 - Min Stack

## Difficulty
Medium

## Problem Description
Simulate a Stack that retrieves minimum values in O(1) time. operations include push, pop, top, or getMin. values contains arguments. Return array of outputs (pop/push returns 0, top/getMin returns value).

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
{"ops": ["push", "push", "getMin"], "vals": [5, 2, 0]}
```
**Output:**
```text
[0, 0, 2]
```

## Hints
<details>
<summary>Hint 1</summary>
Maintain an auxiliary stack for tracking minimum values
</details>

<details>
<summary>Hint 2</summary>
 auxiliary stack top is updated with min(val, auxiliaryStack[top-1])
</details>

<details>
<summary>Hint 3</summary>
Keep operations aligned in O(1)
</details>


