# Two-Pointer Technique

The two-pointer technique uses two indices (pointers) to traverse a linear data structure concurrently. It optimizes search space traversal and cycle detection.

---

## Pointer Configurations

```text
 Opposite Direction:                 Same Direction (Fast/Slow):
   [ L ->           <- R ]             [ S/F ->               ]
```

---

## 1. Opposite Direction Pointers
Commonly used on sorted arrays. One pointer starts at the beginning (`left = 0`) and the other at the end (`right = length - 1`). They move towards each other based on comparison criteria.

### Problem A: Two Sum II (Sorted Array)
Find two numbers that add up to a target.
```java
public int[] twoSumSorted(int[] numbers, int target) {
    int left = 0;
    int right = numbers.length - 1;
    
    while (left < right) {
        int sum = numbers[left] + numbers[right];
        if (sum == target) {
            return new int[]{left + 1, right + 1}; // 1-based index
        } else if (sum < target) {
            left++;
        } else {
            right--;
        }
    }
    return new int[]{-1, -1};
}
```

### Problem B: Container With Most Water
Find two lines that together with the x-axis form a container, such that the container contains the most water.
```java
public int maxArea(int[] height) {
    int maxVal = 0;
    int left = 0;
    int right = height.length - 1;
    
    while (left < right) {
        int width = right - left;
        int currentHeight = Math.min(height[left], height[right]);
        maxVal = Math.max(maxVal, width * currentHeight);
        
        // Move the pointer pointing to the shorter line to seek taller boundaries
        if (height[left] < height[right]) {
            left++;
        } else {
            right--;
        }
    }
    return maxVal;
}
```

---

## 2. Same Direction Pointers (Fast & Slow)
Pointers move in the same direction at different speeds. Used to detect cycles or find specific nodes.

### Problem: Linked List Cycle (Floyd's Tortoise and Hare)
Detect if a linked list has a cycle.
```java
public class ListNode {
    int val;
    ListNode next;
    ListNode(int x) { val = x; next = null; }
}

public boolean hasCycle(ListNode head) {
    if (head == null) return false;
    ListNode slow = head;
    ListNode fast = head;
    
    while (fast != null && fast.next != null) {
        slow = slow.next;        // Move 1 step
        fast = fast.next.next;   // Move 2 steps
        if (slow == fast) {
            return true;         // Cycle detected
        }
    }
    return false;
}
```

---

## 3. Interval Merging
Pointers are used to track and merge active interval segments.

### Problem: Merge Intervals
Given an array of intervals, merge all overlapping intervals.
```java
public int[][] merge(int[][] intervals) {
    if (intervals.length <= 1) return intervals;
    
    // Sort intervals by start value
    Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
    
    List<int[]> merged = new ArrayList<>();
    int[] currentInterval = intervals[0];
    merged.add(currentInterval);
    
    for (int[] interval : intervals) {
        int currentEnd = currentInterval[1];
        int nextStart = interval[0];
        int nextEnd = interval[1];
        
        if (currentEnd >= nextStart) { // Overlapping
            currentInterval[1] = Math.max(currentEnd, nextEnd);
        } else {
            currentInterval = interval;
            merged.add(currentInterval);
        }
    }
    
    return merged.toArray(new int[merged.size()][]);
}
```
