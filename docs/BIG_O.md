# Time and Space Complexity (Big-O) Cheatsheet

Understanding Big-O notation is essential for designing high-performance systems and passing technical interviews. It allows us to mathematically analyze how execution time and memory usage scale with input size.

---

## Growth Rates Comparison

```text
 Complexity     | Label       | Scalability with N = 10^6  | Example Operations
 ---------------|-------------|-----------------------------|----------------------------------------
  O(1)          | Constant    | Instant (~1 operation)      | Array index lookup, HashMap get/put
  O(log N)      | Logarithmic | Extremely fast (~20 ops)    | Binary Search, BST search
  O(N)          | Linear      | Fast (1M ops, ~1-10ms)      | Linear scan, single loop
  O(N log N)    | Linearithmic| Good (~20M ops, ~50ms)      | Merge Sort, Quick Sort, sorting collections
  O(N^2)        | Quadratic   | Slow (1T ops, minutes/hours)| Nested loops, Bubble/Selection Sort
  O(2^N)        | Exponential | Unfeasible for large N      | Recursive Fibonacci, generating subsets
  O(N!)         | Factorial   | Unfeasible for N > 12       | Generating permutations
```

---

## Data Structure Operations Complexity

| Data Structure | Access (Avg/Worst) | Search (Avg/Worst) | Insertion (Avg/Worst) | Deletion (Avg/Worst) | Space Complexity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Array** | $O(1) / O(1)$ | $O(N) / O(N)$ | $O(N) / O(N)$ | $O(N) / O(N)$ | $O(N)$ |
| **Linked List** | $O(N) / O(N)$ | $O(N) / O(N)$ | $O(1) / O(1)$ | $O(1) / O(1)$ | $O(N)$ |
| **Hash Table** | $O(1) / O(N)$ | $O(1) / O(N)$ | $O(1) / O(N)$ | $O(1) / O(N)$ | $O(N)$ |
| **BST** (Balanced) | $O(\log N) / O(\log N)$ | $O(\log N) / O(\log N)$ | $O(\log N) / O(\log N)$ | $O(\log N) / O(\log N)$ | $O(N)$ |
| **BST** (Skewed) | $O(N) / O(N)$ | $O(N) / O(N)$ | $O(N) / O(N)$ | $O(N) / O(N)$ | $O(N)$ |

---

## Big-O Java Code Examples

### 1. Constant Time: $O(1)$
No matter how large `arr` is, index access takes the same amount of time.
```java
public int getFirstElement(int[] arr) {
    if (arr == null || arr.length == 0) return -1;
    return arr[0];
}
```

### 2. Logarithmic Time: $O(\log N)$
The search space is halved in each step.
```java
public int binarySearch(int[] arr, int target) {
    int low = 0, high = arr.length - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2; // Prevents overflow
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}
```

### 3. Linear Time: $O(N)$
Iterations scale linearly with input size $N$.
```java
public int findMax(int[] arr) {
    int max = Integer.MIN_VALUE;
    for (int num : arr) {
        max = Math.max(max, num);
    }
    return max;
}
```

### 4. Linearithmic Time: $O(N \log N)$
Common in divide-and-conquer algorithms that perform work at each level.
```java
// Example: Java's Arrays.sort() for primitives (Dual-Pivot Quicksort: O(N log N) avg)
public void sortArray(int[] arr) {
    java.util.Arrays.sort(arr);
}
```

### 5. Quadratic Time: $O(N^2)$
Nested loops traversing the input.
```java
public void printAllPairs(int[] arr) {
    for (int i = 0; i < arr.length; i++) {
        for (int j = 0; j < arr.length; j++) {
            System.out.println(arr[i] + ", " + arr[j]);
        }
    }
}
```

### 6. Exponential Time: $O(2^N)$
Recursion tree doubles in size at each level.
```java
public int fibonacci(int n) {
    if (n <= 1) return n;
    return fibonacci(n - 1) + fibonacci(n - 2);
}
```

---

## Amortized Complexity
Amortized analysis calculates the average cost of an operation over a sequence of operations. 
*   **Example: `ArrayList.add()`**
    *   Most insertions are $O(1)$ because space is pre-allocated.
    *   When the internal array is full, it expands by $1.5\times$, copying all $N$ elements ($O(N)$ write cost).
    *   Over $N$ insertions, the cost is $O(N)$ total, meaning the *amortized* cost per insertion is $O(1)$.
