# 114 - Coin Change Problem

## Difficulty
Hard

## Problem Description
Determine the minimum number of coins needed to make up a target amount. If the amount cannot be made up, return -1.

## Input Format
int[] coins, int amount.

## Output Format
int minCoins.

## Constraints
0 <= amount <= 10^4

## Examples
### Example 1
**Input:**
```text
{"coins": [1, 2, 5], "amount": 11}
```
**Output:**
```text
3
```

## Hints
<details>
<summary>Hint 1</summary>
Create dp array of size amount + 1, populated with default large values
</details>

<details>
<summary>Hint 2</summary>
Seed dp[0] = 0
</details>

<details>
<summary>Hint 3</summary>
Compute dp[i] = min(dp[i], dp[i - coin] + 1) for each coin option
</details>


