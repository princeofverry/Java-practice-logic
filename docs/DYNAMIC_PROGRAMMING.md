# Dynamic Programming (DP)

Dynamic Programming is an optimization technique used to solve complex problems by breaking them down into simpler subproblems. It is applicable when the problem exhibits two key properties: **Optimal Substructure** and **Overlapping Subproblems**.

---

## Core Properties

*   **Optimal Substructure**: The optimal solution to the problem can be constructed from optimal solutions of its subproblems.
*   **Overlapping Subproblems**: The recursive algorithm solves the same subproblems repeatedly, rather than generating new subproblems.

---

## Memoization vs. Tabulation

| Metric | Top-Down (Memoization) | Bottom-Up (Tabulation) |
| :--- | :--- | :--- |
| **Concept** | Solve recursively, cache results of subproblems | Solve iteratively, fill table from base cases up |
| **Recursion Overhead** | Yes (risk of `StackOverflowError`) | No |
| **Computation** | Only solves subproblems required to reach destination | Computes all subproblems in the state space |
| **Cache Friendliness** | Moderate (linked stack frames, random cache lookups)| High (contiguous arrays, highly optimized by CPU cache) |

---

## Classic DP Implementations

### 1. Fibonacci Sequence (Illustrating Space Optimization)
Find the $N$-th Fibonacci number.

#### Top-Down (Memoization)
*   **Time Complexity**: $O(N)$
*   **Space Complexity**: $O(N)$ (Recursion stack + memoization table)
```java
public int fibMemo(int n, int[] memo) {
    if (n <= 1) return n;
    if (memo[n] != 0) return memo[n];
    return memo[n] = fibMemo(n - 1, memo) + fibMemo(n - 2, memo);
}
```

#### Bottom-Up (Tabulation - Space Optimized)
Instead of keeping a full array of size $N+1$, we only track the last two elements.
*   **Time Complexity**: $O(N)$
*   **Space Complexity**: $O(1)$
```java
public int fibTabulation(int n) {
    if (n <= 1) return n;
    int prev2 = 0, prev1 = 1;
    for (int i = 2; i <= n; i++) {
        int current = prev1 + prev2;
        prev2 = prev1;
        prev1 = current;
    }
    return prev1;
}
```

### 2. 0/1 Knapsack Problem
Given weights and values of items, put them in a knapsack of capacity $W$ to get the maximum total value.

#### Bottom-Up DP with Space Optimization (1D Array)
*   Time Complexity: $O(N \cdot W)$
*   Space Complexity: $O(W)$ (optimized from $O(N \cdot W)$ by iterating backward)
```java
public int knapsack(int W, int[] wt, int[] val, int n) {
    int[] dp = new int[W + 1];
    
    for (int i = 0; i < n; i++) {
        // Iterate backward to avoid using the same item multiple times in the same step
        for (int w = W; w >= wt[i]; w--) {
            dp[w] = Math.max(dp[w], val[i] + dp[w - wt[i]]);
        }
    }
    return dp[W];
}
```

### 3. Longest Common Subsequence (LCS)
Find the length of the longest subsequence present in both strings.
*   Time Complexity: $O(M \cdot N)$
*   Space Complexity: $O(M \cdot N)$ (where $M$ and $N$ are string lengths)
```java
public int lcs(String s1, String s2) {
    int m = s1.length();
    int n = s2.length();
    int[][] dp = new int[m + 1][n + 1];
    
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (s1.charAt(i - 1) == s2.charAt(j - 1)) {
                dp[i][j] = 1 + dp[i - 1][j - 1];
            } else {
                dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
    }
    return dp[m][n];
}
```
