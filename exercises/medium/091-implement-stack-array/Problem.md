# 091 - Implement Stack using Array

## Difficulty
Medium

## Problem Description
Simulate Stack operations using a flat array wrapper. ops list contains push, pop, or peek. vals list contains arguments (for push only, others have 0). Return array of outputs (pop/peek returns output, push returns 0).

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
{"ops": ["push", "push", "peek"], "vals": [5, 10, 0]}
```
**Output:**
```text
[0, 0, 10]
```

## Hints
<details>
<summary>Hint 1</summary>
Use a top pointer index tracker starting at -1
</details>

<details>
<summary>Hint 2</summary>
For push: increment top and write value to array
</details>

<details>
<summary>Hint 3</summary>
For pop/peek: read value at top and decrement pointer index for pop
</details>


