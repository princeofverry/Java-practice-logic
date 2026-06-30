# Stacks, Queues, and Monotonic Variants

Stacks and Queues are restricted linear data structures. Understanding their basic operations along with their advanced monotonic variants is essential for solving complex range query problems.

---

## 1. Core Structures

*   **Stack**: Last-In, First-Out (LIFO). Elements are pushed and popped from the same end.
*   **Queue**: First-In, First-Out (FIFO). Elements are offered at the tail and polled from the head.
*   **Deque**: Double-Ended Queue. Elements can be added or removed from both the front and back.

```text
 LIFO Stack:                       FIFO Queue:
   [ 3 ] -> Pop / Push               Poll <- [ 1 | 2 | 3 ] <- Offer
   [ 2 ]                                      Head       Tail
   [ 1 ]
```

---

## 2. Monotonic Stack
A stack that maintains elements in a strict order (strictly increasing or decreasing) as new elements are added. When a new element violates the order, elements are popped from the stack until the order is restored.

*   **Time Complexity**: $O(N)$ overall (each element is pushed and popped at most once).
*   **Use Cases**: Next Greater Element, Largest Rectangle in Histogram.

### Problem: Next Greater Element (NGE)
Given an array, find the next greater element for each element. If none exists, return -1.

```java
public int[] nextGreaterElement(int[] nums) {
    int n = nums.length;
    int[] result = new int[n];
    Deque<Integer> stack = new ArrayDeque<>(); // Stores indices
    
    for (int i = n - 1; i >= 0; i--) {
        // Pop elements smaller than current element (they cannot be next greater)
        while (!stack.isEmpty() && stack.peek() <= nums[i]) {
            stack.pop();
        }
        
        result[i] = stack.isEmpty() ? -1 : stack.peek();
        stack.push(nums[i]);
    }
    return result;
}
```

---

## 3. Monotonic Queue
Similar to a monotonic stack, but elements can be removed from both ends (conceptually a Deque). It maintains elements in a sorted order.

*   **Time Complexity**: $O(N)$ overall.
*   **Use Cases**: Sliding Window Maximum.

### Problem: Sliding Window Maximum
Given an array and window size $K$, return the max element in each sliding window.

```java
public int[] maxSlidingWindow(int[] nums, int k) {
    if (nums == null || nums.length == 0) return new int[0];
    int n = nums.length;
    int[] result = new int[n - k + 1];
    int ri = 0;
    
    // Store indices, maintaining descending order of element values
    Deque<Integer> deque = new ArrayDeque<>();
    
    for (int i = 0; i < n; i++) {
        // Remove indices that are out of the current window bounds
        if (!deque.isEmpty() && deque.peekFirst() < i - k + 1) {
            deque.pollFirst();
        }
        
        // Remove elements smaller than the current element from the back
        while (!deque.isEmpty() && nums[deque.peekLast()] < nums[i]) {
            deque.pollLast();
        }
        
        deque.offerLast(i);
        
        // Store window maximums once window is fully formed
        if (i >= k - 1) {
            result[ri++] = nums[deque.peekFirst()];
        }
    }
    return result;
}
```
