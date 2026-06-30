# Searching Algorithms

Searching is a fundamental operation in computer science. Selecting the optimal searching algorithm depends heavily on the ordering and properties of the input dataset.

---

## Algorithm Comparison

| Algorithm | Best Time | Average Time | Worst Time | Space Complexity | Requirements |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Linear Search** | $O(1)$ | $O(N)$ | $O(N)$ | $O(1)$ | None (Unsorted) |
| **Binary Search** | $O(1)$ | $O(\log N)$ | $O(\log N)$ | $O(1)$ | Sorted Data |
| **Ternary Search**| $O(1)$ | $O(\log_3 N)$ | $O(\log_3 N)$| $O(1)$ | Unimodal Function / Sorted |

---

## 1. Linear Search
Traverses the dataset sequentially from start to end.
```java
public int linearSearch(int[] arr, int target) {
    for (int i = 0; i < arr.length; i++) {
        if (arr[i] == target) return i;
    }
    return -1;
}
```

---

## 2. Binary Search
An elegant divide-and-conquer algorithm that operates on a sorted array by repeatedly halving the search space.

```text
 Sorted Array: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], Target = 23
 Step 1: L=0, H=9. Mid=4 (Val=16). 16 < 23 -> L = Mid + 1 = 5
 Step 2: L=5, H=9. Mid=7 (Val=56). 56 > 23 -> H = Mid - 1 = 6
 Step 3: L=5, H=6. Mid=5 (Val=23). 23 == 23 -> Match found!
```

### Standard Iterative Implementation
```java
public int binarySearch(int[] arr, int target) {
    int low = 0;
    int high = arr.length - 1;
    
    while (low <= high) {
        // Prevents integer overflow: (low + high) / 2 can overflow if sum > 2^31 - 1
        int mid = low + (high - low) / 2;
        
        if (arr[mid] == target) {
            return mid;
        } else if (arr[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return -1;
}
```

### Find Leftmost (First) Occurrence
Finds the lowest index where target appears. Used for lower-bound checks.
```java
public int binarySearchLeftmost(int[] arr, int target) {
    int low = 0, high = arr.length - 1;
    int result = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] == target) {
            result = mid;
            high = mid - 1; // Keep searching left
        } else if (arr[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return result;
}
```

---

## 3. Ternary Search
Divides the search space into three equal parts instead of two. Primarily used to find the maximum or minimum of a unimodal function (a function that strictly increases then strictly decreases, or vice-versa).

```java
// Finding peak/maximum in a unimodal array (increasing then decreasing)
public int ternarySearchPeak(int[] arr) {
    int low = 0, high = arr.length - 1;
    
    while (low <= high) {
        if (high - low < 3) {
            // Brute force final elements to avoid edge cases
            int maxIdx = low;
            for (int i = low + 1; i <= high; i++) {
                if (arr[i] > arr[maxIdx]) maxIdx = i;
            }
            return maxIdx;
        }
        
        int mid1 = low + (high - low) / 3;
        int mid2 = high - (high - low) / 3;
        
        if (arr[mid1] < arr[mid2]) {
            low = mid1; // Peak cannot be left of mid1
        } else {
            high = mid2; // Peak cannot be right of mid2
        }
    }
    return low;
}
```
