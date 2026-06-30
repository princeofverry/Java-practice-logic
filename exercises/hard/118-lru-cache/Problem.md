# 118 - LRU Cache

## Difficulty
Hard

## Problem Description
Simulate Least Recently Used (LRU) cache operations. operations contains get/put. keys contains key arguments. vals contains value arguments (for put only). Return array of outputs (get returns key value, put returns 0).

## Input Format
String[] ops, int[] keys, int[] vals, int capacity.

## Output Format
int[] outputs.

## Constraints
ops.length == keys.length

## Examples
### Example 1
**Input:**
```text
{"ops": ["put", "put", "get"], "keys": [1, 2, 1], "vals": [1, 2, 0], "capacity": 2}
```
**Output:**
```text
[0, 0, 1]
```

## Hints
<details>
<summary>Hint 1</summary>
HashMap maps key to Doubly-Linked List Node for O(1) key check
</details>

<details>
<summary>Hint 2</summary>
Doubly-Linked List orders node usage recency (head is newest, tail is oldest)
</details>

<details>
<summary>Hint 3</summary>
When cache reaches capacity, remove tail.prev node from both list and map
</details>


