# Sliding Window Technique

The sliding window technique converts $O(N^2)$ nested loop operations on arrays or strings into $O(N)$ linear time complexity. It works by maintaining a sub-segment (window) of elements and shifting it as we scan the collection.

---

## Window Dynamics

```text
 Unprocessed Array: [ 1, 3, -1, -3, 5, 3, 6, 7 ]
                       L        R
 Window (Size = 3):    [ 3, -1, -3 ]
```

---

## 1. Fixed-Size Sliding Window
The window width remains constant. We initialize the window of size $K$, calculate its initial state, then slide it rightward by adding the new element at the right ($R$) and removing the old element at the left ($L$).

### Code Template
```java
public int fixedWindow(int[] arr, int k) {
    int windowValue = 0;
    // Step 1: Pre-calculate the first window
    for (int i = 0; i < k; i++) {
        windowValue += arr[i];
    }
    int maxVal = windowValue;
    
    // Step 2: Slide the window from index k to end
    for (int r = k; r < arr.length; r++) {
        windowValue += arr[r] - arr[r - k]; // Add right, subtract left
        maxVal = Math.max(maxVal, windowValue);
    }
    return maxVal;
}
```

---

## 2. Variable-Size Sliding Window
The window size dynamically grows or shrinks depending on constraints.
*   **Expansion**: Move the right pointer ($R$) to include more elements.
*   **Contraction**: Move the left pointer ($L$) to satisfy constraints when they are violated.

### Problem A: Longest Substring Without Repeating Characters
Find the length of the longest substring without repeating characters.

```java
public int lengthOfLongestSubstring(String s) {
    int n = s.length();
    int maxLength = 0;
    int l = 0;
    // Map stores character and its last seen index
    Map<Character, Integer> charMap = new HashMap<>();
    
    for (int r = 0; r < n; r++) {
        char rChar = s.charAt(r);
        
        // If character exists in current window, shift left pointer
        if (charMap.containsKey(rChar)) {
            l = Math.max(l, charMap.get(rChar) + 1);
        }
        
        charMap.put(rChar, r);
        maxLength = Math.max(maxLength, r - l + 1);
    }
    return maxLength;
}
```

### Problem B: Minimum Size Subarray Sum
Given an array of positive integers and a target value, find the minimal length of a contiguous subarray of which the sum is $\ge$ target.

```java
public int minSubArrayLen(int target, int[] nums) {
    int n = nums.length;
    int minLength = Integer.MAX_VALUE;
    int currentSum = 0;
    int l = 0;
    
    for (int r = 0; r < n; r++) {
        currentSum += nums[r]; // Expand window
        
        // Contract window as long as condition is met
        while (currentSum >= target) {
            minLength = Math.min(minLength, r - l + 1);
            currentSum -= nums[l];
            l++;
        }
    }
    return minLength == Integer.MAX_VALUE ? 0 : minLength;
}
```
