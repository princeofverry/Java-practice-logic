# 012 - Fibonacci Sequence

## Difficulty
Beginner

## Problem Description
Generate the first n numbers of the Fibonacci sequence. F(0)=0, F(1)=1, F(i)=F(i-1)+F(i-2). Return empty array if n <= 0.

## Input Format
int n.

## Output Format
int[] containing first n fibonacci numbers.

## Constraints
0 <= n <= 40

## Examples
### Example 1
**Input:**
```text
{"n": 5}
```
**Output:**
```text
[0, 1, 1, 2, 3]
```

## Hints
<details>
<summary>Hint 1</summary>
Store values in an array sequentially
</details>

<details>
<summary>Hint 2</summary>
Seed F[0]=0 and F[1]=1
</details>

<details>
<summary>Hint 3</summary>
Loop from index 2 to n-1 to compute remaining values
</details>


