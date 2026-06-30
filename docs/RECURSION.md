# Recursion, Stack Frames, and Tail Recursion

Recursion is a computational method where a function calls itself directly or indirectly. Every recursive algorithm relies on a **Base Case** (to terminate execution) and a **Recursive Step** (to move closer to the base case).

---

## 1. The JVM Stack Frame & Recursion

When a Java method is invoked, a **Stack Frame** is allocated on the thread's call stack. The frame contains:
*   Local variables.
*   Parameters.
*   Return address.
*   Operand stack.

During deep recursion, if the number of allocated stack frames exceeds the memory allocated for the thread's call stack, the JVM throws a `StackOverflowError`. You can configure stack size using the `-Xss` VM option (e.g., `-Xss1m`).

### Recursion Stack Trace Simulation: `factorial(3)`

```text
 Call Stack Growth (Push)                  Stack Frame Wind Down (Pop)
 +-----------------------------+           +-----------------------------+
 | factorial(1) -> returns 1   | [Top]     | factorial(1) -> returns 1   | [Pops]
 +-----------------------------+           +-----------------------------+
 | factorial(2) -> 2 * fact(1) |           | factorial(2) -> 2 * 1 = 2   |
 +-----------------------------+           +-----------------------------+
 | factorial(3) -> 3 * fact(2) |           | factorial(3) -> 3 * 2 = 6   |
 +-----------------------------+           +-----------------------------+
 | main()                      | [Bottom]  | main()                      |
 +-----------------------------+           +-----------------------------+
```

---

## 2. Tail Recursion

A recursive function is **tail-recursive** if the recursive call is the final action performed by the function. No operations (such as multiplication or addition) can occur after the recursive call returns.

### Java and Tail Call Optimization (TCO)
*   **Crucial Fact**: The JVM does **not** natively support Tail Call Optimization (TCO) due to security requirements (which rely on complete stack traces for access control check verification).
*   Even if you write tail-recursive code in Java, it will still consume stack frames and can throw `StackOverflowError` if too deep. However, tail-recursive structures are easy to convert to iterative loops.

### Non-Tail vs. Tail-Recursive Implementations

#### Non-Tail-Recursive Factorial (Requires computation after call returns)
```java
public int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1); // Multiplication occurs AFTER factorial returns
}
```

#### Tail-Recursive Factorial (Result is accumulated in a parameter)
```java
public int factorialTail(int n, int accumulator) {
    if (n <= 1) return accumulator;
    return factorialTail(n - 1, n * accumulator); // Pure tail call
}
```

---

## 3. Classic Recursion Problems

### Tower of Hanoi
A classic mathematical puzzle where we transfer $N$ disks from source rod to destination rod using an auxiliary rod.
*   **Time Complexity**: $O(2^N)$
*   **Space Complexity**: $O(N)$ (recursion stack depth)

```java
public void solveHanoi(int n, char fromRod, char toRod, char auxRod) {
    if (n == 0) return;
    
    // Move n-1 disks from source to auxiliary
    solveHanoi(n - 1, fromRod, auxRod, toRod);
    
    // Move the nth disk from source to destination
    System.out.println("Move disk " + n + " from " + fromRod + " to " + toRod);
    
    // Move n-1 disks from auxiliary to destination
    solveHanoi(n - 1, auxRod, toRod, fromRod);
}
```

### Backtracking: Generating All Subsets (Power Set)
Generating all possible combinations of an array.
```java
public List<List<Integer>> subsets(int[] nums) {
    List<List<Integer>> result = new ArrayList<>();
    backtrack(result, new ArrayList<>(), nums, 0);
    return result;
}

private void backtrack(List<List<Integer>> list, List<Integer> tempList, int[] nums, int start) {
    list.add(new ArrayList<>(tempList)); // Deep copy current state
    for (int i = start; i < nums.length; i++) {
        tempList.add(nums[i]); // Choose
        backtrack(list, tempList, nums, i + 1); // Explore
        tempList.remove(tempList.size() - 1); // Unchoose (Backtrack)
    }
}
```
