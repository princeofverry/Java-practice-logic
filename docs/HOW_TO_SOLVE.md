# Algorithmic Problem Solving Framework

This guide outlines the systematic methodology for approaching, dissecting, solving, and verifying algorithmic problems. Use this framework during mock interviews and daily practice to avoid common traps and produce optimal, clean code.

---

## The 4-Phase Solver Framework

```text
+-----------------------+      +-----------------------+      +-----------------------+      +-----------------------+
|  1. Dissect & Clarify | ---> |  2. Design & Match    | ---> |   3. Dry Run Trace    | ---> |  4. Code & Refactor   |
+-----------------------+      +-----------------------+      +-----------------------+      +-----------------------+
```

### Phase 1: Dissect & Clarify
Before writing any code, establish a crystal-clear understanding of the problem domain.
1.  **Define Inputs & Outputs**: What are the types? Can inputs be empty, null, negative, or extremely large?
2.  **Establish Constraints**:
    *   Time constraint (e.g., $O(N \log N)$ or $O(N)$ based on input size $N = 10^5$).
    *   Space constraint (e.g., in-place or $O(1)$ auxiliary space).
3.  **Identify Edge Cases**:
    *   Empty arrays/collections, single-element structures.
    *   Duplicate keys, overflow conditions ($> 2^{31}-1$).
4.  **Draw Diagrams**: Visualize the structures (nodes, indexes, pointers).

### Phase 2: Design & Pattern Match
Develop your approach by mapping the problem attributes to standard algorithmic patterns.
1.  **Formulate Brute Force**: Establish a baseline solution. This guarantees correctness and gives a baseline for time/space complexity.
2.  **Optimize via Pattern Matching**:
    *   Is the array sorted? $\rightarrow$ *Binary Search*, *Two Pointers*.
    *   Are we looking for continuous subarrays? $\rightarrow$ *Sliding Window*.
    *   Does it require top/bottom $K$ elements? $\rightarrow$ *Heap / Priority Queue*.
    *   Does it require checking paths/relations? $\rightarrow$ *Graphs (BFS/DFS)*.
    *   Does it have overlapping subproblems? $\rightarrow$ *Dynamic Programming*.

### Phase 3: Dry Run & Verify
Perform a manual execution trace on paper or in comments using a **Trace Table** before writing the code.
*   Pick a small, representative input.
*   Track pointer changes, indexes, and accumulator values iteration-by-iteration.

#### Dry Run Trace Table Example: Reverse a Linked List
Input: `1 -> 2 -> 3 -> Null`

| Step | Node Checked | `curr` | `prev` | `nextTemp` | Pointer Alteration |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Init | - | `1` | `null` | - | - |
| 1 | `1` | `1` | `null` | `2` | `1.next -> null` |
| 2 | `2` | `2` | `1` | `3` | `2.next -> 1` |
| 3 | `3` | `3` | `2` | `null` | `3.next -> 2` |
| End | `null` | `null` | `3` | - | Returns `prev` (`3`) |

Visual Result: `3 -> 2 -> 1 -> Null`

### Phase 4: Code & Refactor
Translate your verified algorithm into clean, modular Java.
*   **Guard Clauses**: Handle null/empty edge cases first.
*   **Descriptive Naming**: Use names like `left`, `right`, `slow`, `fast`, `hasCycle` instead of `i`, `j`, `temp`.
*   **Avoid Code Smells**: Keep methods short and focused on a single responsibility.
