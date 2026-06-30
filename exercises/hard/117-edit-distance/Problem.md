# 117 - Edit Distance

## Difficulty
Hard

## Problem Description
Calculate minimum edit distance to convert word1 to word2 using insertion, deletion, or replacement operations.

## Input Format
String word1, String word2.

## Output Format
int minDistance.

## Constraints
word1, word2 lengths <= 500

## Examples
### Example 1
**Input:**
```text
{"word1": "horse", "word2": "ros"}
```
**Output:**
```text
3
```

## Hints
<details>
<summary>Hint 1</summary>
Establish 2D dp grid mapping words indexes
</details>

<details>
<summary>Hint 2</summary>
Subproblem: if char matches, cost is dp[i-1][j-1]
</details>

<details>
<summary>Hint 3</summary>
Otherwise cost is min(replace(i-1, j-1), delete(i-1, j), insert(i, j-1)) + 1
</details>


