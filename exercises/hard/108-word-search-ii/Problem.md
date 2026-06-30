# 108 - Word Search II

## Difficulty
Hard

## Problem Description
Given a 2D board of characters and a list of words from a dictionary, find all words on the board. Words can be constructed from sequentially adjacent cells.

## Input Format
char[][] board, String[] words.

## Output Format
List<String> foundWords.

## Constraints
board dimensions <= 12 x 12

## Examples
### Example 1
**Input:**
```text
{"board": [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]], "words": ["oath", "pea", "eat", "rain"]}
```
**Output:**
```text
['oath', 'eat']
```

## Hints
<details>
<summary>Hint 1</summary>
Store dictionary words in a Trie structure
</details>

<details>
<summary>Hint 2</summary>
Do a DFS search from each cell on the board
</details>

<details>
<summary>Hint 3</summary>
Prune search paths if the prefix is not in the Trie
</details>


