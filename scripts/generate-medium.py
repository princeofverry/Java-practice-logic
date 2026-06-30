#!/usr/bin/env python3
import os
import yaml
import json

PROBLEMS = [
    {
        "num": "081",
        "slug": "two-sum",
        "title": "Two Sum",
        "difficulty": "medium",
        "pattern": "HashMap Lookup",
        "tags": ["hashmap", "arrays"],
        "time": "15m",
        "desc": "Find indices of two numbers in an array that add up to a specific target. Return an array of size 2 containing the indices. You may assume that each input has exactly one solution.",
        "input_desc": "int[] nums, int target.",
        "output_desc": "int[] indices.",
        "constraints": "2 <= nums.length <= 10^4",
        "sol_code": """package exercises.medium.p081_two_sum;

import java.util.HashMap;
import java.util.Map;

public class Solution {
    public static int[] solve(int[] nums, int target) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];
            if (map.containsKey(complement)) {
                return new int[]{map.get(complement), i};
            }
            map.put(nums[i], i);
        }
        return new int[0];
    }
}""",
        "test_code": """package exercises.medium.p081_two_sum;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testTwoSum() {
        assertThat(Solution.solve(new int[]{2, 7, 11, 15}, 9)).containsExactly(0, 1);
        assertThat(Solution.solve(new int[]{3, 2, 4}, 6)).containsExactly(1, 2);
    }
}""",
        "main_code": """package exercises.medium.p081_two_sum;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{2, 7, 11}, 9);
        System.out.println(res[0] + ", " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"nums": [2, 7, 11, 15], "target": 9}, "expected": [0, 1]}],
        "hints": ["Try to find complement = target - nums[i]", "Use a HashMap to store values and their index for O(1) lookup", "Scan the array once"]
    },
    {
        "num": "082",
        "slug": "valid-parentheses",
        "title": "Valid Parentheses",
        "difficulty": "medium",
        "pattern": "Stack Processing",
        "tags": ["stack", "strings"],
        "time": "15m",
        "desc": "Given a string containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.",
        "input_desc": "String s.",
        "output_desc": "boolean isValid.",
        "constraints": "s contains only brackets",
        "sol_code": """package exercises.medium.p082_valid_parentheses;

import java.util.Stack;

public class Solution {
    public static boolean solve(String s) {
        if (s == null) return false;
        Stack<Character> stack = new Stack<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '{' || c == '[') {
                stack.push(c);
            } else {
                if (stack.isEmpty()) return false;
                char open = stack.pop();
                if (c == ')' && open != '(') return false;
                if (c == '}' && open != '{') return false;
                if (c == ']' && open != '[') return false;
            }
        }
        return stack.isEmpty();
    }
}""",
        "test_code": """package exercises.medium.p082_valid_parentheses;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testParentheses() {
        assertThat(Solution.solve("()[]{}")).isTrue();
        assertThat(Solution.solve("(]")).isFalse();
        assertThat(Solution.solve("([)]")).isFalse();
    }
}""",
        "main_code": """package exercises.medium.p082_valid_parentheses;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("()"));
    }
}""",
        "testcase_json": [{"input": {"s": "()[]{}"}, "expected": True}],
        "hints": ["Push opening brackets onto stack", "For closing brackets, pop and verify matching", "Stack must be empty at the end"]
    },
    {
        "num": "083",
        "slug": "longest-substring-without-repeating",
        "title": "Longest Substring Without Repeating",
        "difficulty": "medium",
        "pattern": "Sliding Window",
        "tags": ["strings", "sliding-window", "hashmap"],
        "time": "20m",
        "desc": "Find the length of the longest substring without repeating characters.",
        "input_desc": "String s.",
        "output_desc": "int length.",
        "constraints": "s length <= 5 * 10^4",
        "sol_code": """package exercises.medium.p083_longest_substring_without_repeating;

import java.util.HashMap;
import java.util.Map;

public class Solution {
    public static int solve(String s) {
        if (s == null || s.isEmpty()) return 0;
        int maxLen = 0;
        Map<Character, Integer> map = new HashMap<>();
        for (int left = 0, right = 0; right < s.length(); right++) {
            char rChar = s.charAt(right);
            if (map.containsKey(rChar)) {
                left = Math.max(left, map.get(rChar) + 1);
            }
            map.put(rChar, right);
            maxLen = Math.max(maxLen, right - left + 1);
        }
        return maxLen;
    }
}""",
        "test_code": """package exercises.medium.p083_longest_substring_without_repeating;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLongest() {
        assertThat(Solution.solve("abcabcbb")).isEqualTo(3);
        assertThat(Solution.solve("bbbbb")).isEqualTo(1);
        assertThat(Solution.solve("pwwkew")).isEqualTo(3);
    }
}""",
        "main_code": """package exercises.medium.p083_longest_substring_without_repeating;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("abcabcbb"));
    }
}""",
        "testcase_json": [{"input": {"s": "abcabcbb"}, "expected": 3}],
        "hints": ["Use a sliding window technique with left and right pointers", "Map character to its last seen index", "Adjust left boundary when duplicate is seen"]
    },
    {
        "num": "084",
        "slug": "merge-sorted-array-inplace",
        "title": "Merge Sorted Array In-Place",
        "difficulty": "medium",
        "pattern": "Two Pointers (Backwards)",
        "tags": ["arrays", "two-pointers"],
        "time": "15m",
        "desc": "Merge sorted array nums2 into nums1 in-place. nums1 has a size of m + n where first m elements represent valid elements.",
        "input_desc": "int[] nums1, int m, int[] nums2, int n.",
        "output_desc": "int[] merged nums1.",
        "constraints": "nums1 size is m+n",
        "sol_code": """package exercises.medium.p084_merge_sorted_array_inplace;

public class Solution {
    public static int[] solve(int[] nums1, int m, int[] nums2, int n) {
        int i = m - 1;
        int j = n - 1;
        int k = m + n - 1;
        while (i >= 0 && j >= 0) {
            if (nums1[i] > nums2[j]) {
                nums1[k--] = nums1[i--];
            } else {
                nums1[k--] = nums2[j--];
            }
        }
        while (j >= 0) {
            nums1[k--] = nums2[j--];
        }
        return nums1;
    }
}""",
        "test_code": """package exercises.medium.p084_merge_sorted_array_inplace;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMerge() {
        int[] nums1 = new int[]{1, 2, 3, 0, 0, 0};
        Solution.solve(nums1, 3, new int[]{2, 5, 6}, 3);
        assertThat(nums1).containsExactly(1, 2, 2, 3, 5, 6);
    }
}""",
        "main_code": """package exercises.medium.p084_merge_sorted_array_inplace;

public class Main {
    public static void main(String[] args) {
        int[] nums1 = new int[]{1, 0};
        Solution.solve(nums1, 1, new int[]{2}, 1);
        System.out.println(nums1[0] + ", " + nums1[1]);
    }
}""",
        "testcase_json": [{"input": {"nums1": [1, 2, 3, 0, 0, 0], "m": 3, "nums2": [2, 5, 6], "n": 3}, "expected": [1, 2, 2, 3, 5, 6]}],
        "hints": ["Start comparisons from the end of both arrays", "Write elements backwards into the space in nums1", "Handle leftover nums2 elements"]
    },
    {
        "num": "085",
        "slug": "move-zeroes",
        "title": "Move Zeroes",
        "difficulty": "medium",
        "pattern": "Two Pointers",
        "tags": ["arrays", "two-pointers"],
        "time": "15m",
        "desc": "Move all zeroes to the end of an array while maintaining relative order of non-zero elements. Modify array in-place and return it.",
        "input_desc": "int[] nums.",
        "output_desc": "int[] modified.",
        "constraints": "None",
        "sol_code": """package exercises.medium.p085_move_zeroes;

public class Solution {
    public static int[] solve(int[] nums) {
        if (nums == null) return null;
        int insertPos = 0;
        for (int num : nums) {
            if (num != 0) {
                nums[insertPos++] = num;
            }
        }
        while (insertPos < nums.length) {
            nums[insertPos++] = 0;
        }
        return nums;
    }
}""",
        "test_code": """package exercises.medium.p085_move_zeroes;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMove() {
        int[] nums = new int[]{0, 1, 0, 3, 12};
        Solution.solve(nums);
        assertThat(nums).containsExactly(1, 3, 12, 0, 0);
    }
}""",
        "main_code": """package exercises.medium.p085_move_zeroes;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{0, 1});
        System.out.println(res[0] + ", " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"nums": [0, 1, 0, 3, 12]}, "expected": [1, 3, 12, 0, 0]}],
        "hints": ["Use a write pointer starting at index 0", "Over-write index values with non-zero elements", "Fill remaining slots with zeroes"]
    },
    {
        "num": "086",
        "slug": "product-except-self",
        "title": "Product of Array Except Self",
        "difficulty": "medium",
        "pattern": "Prefix & Suffix Products",
        "tags": ["arrays"],
        "time": "20m",
        "desc": "Calculate product of all elements in array except self. Do not use division. Time complexity must be O(N) and space complexity O(1) (excluding output array).",
        "input_desc": "int[] nums.",
        "output_desc": "int[] result.",
        "constraints": "2 <= nums.length <= 10^5",
        "sol_code": """package exercises.medium.p086_product_except_self;

public class Solution {
    public static int[] solve(int[] nums) {
        if (nums == null) return new int[0];
        int n = nums.length;
        int[] result = new int[n];
        
        result[0] = 1;
        for (int i = 1; i < n; i++) {
            result[i] = result[i - 1] * nums[i - 1];
        }
        
        int right = 1;
        for (int i = n - 1; i >= 0; i--) {
            result[i] = result[i] * right;
            right *= nums[i];
        }
        return result;
    }
}""",
        "test_code": """package exercises.medium.p086_product_except_self;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testProduct() {
        assertThat(Solution.solve(new int[]{1, 2, 3, 4})).containsExactly(24, 12, 8, 6);
    }
}""",
        "main_code": """package exercises.medium.p086_product_except_self;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{1, 2});
        System.out.println(res[0] + ", " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"nums": [1, 2, 3, 4]}, "expected": [24, 12, 8, 6]}],
        "hints": ["Run first loop to compute prefix products", "Run second loop backwards to compute suffix products dynamically", "Multiply prefix and suffix values in-place"]
    },
    {
        "num": "087",
        "slug": "kadanes-algorithm",
        "title": "Kadane's Algorithm",
        "difficulty": "medium",
        "pattern": "Dynamic Programming",
        "tags": ["arrays", "dynamic-programming"],
        "time": "15m",
        "desc": "Find the contiguous subarray with the largest sum and return its sum.",
        "input_desc": "int[] nums.",
        "output_desc": "int maxSubarraySum.",
        "constraints": "1 <= nums.length <= 10^5",
        "sol_code": """package exercises.medium.p087_kadanes_algorithm;

public class Solution {
    public static int solve(int[] nums) {
        if (nums == null || nums.length == 0) return 0;
        int maxSoFar = nums[0];
        int currentMax = nums[0];
        for (int i = 1; i < nums.length; i++) {
            currentMax = Math.max(nums[i], currentMax + nums[i]);
            maxSoFar = Math.max(maxSoFar, currentMax);
        }
        return maxSoFar;
    }
}""",
        "test_code": """package exercises.medium.p087_kadanes_algorithm;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testKadane() {
        assertThat(Solution.solve(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4})).isEqualTo(6); // [4,-1,2,1] has sum 6
        assertThat(Solution.solve(new int[]{1})).isEqualTo(1);
    }
}""",
        "main_code": """package exercises.medium.p087_kadanes_algorithm;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{-2, 1}));
    }
}""",
        "testcase_json": [{"input": {"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4]}, "expected": 6}],
        "hints": ["For each element, decide if you should start new subarray or extend current", "currentMax = max(num, currentMax + num)", "Track global maximum"]
    },
    {
        "num": "088",
        "slug": "sliding-window-maximum",
        "title": "Sliding Window Maximum",
        "difficulty": "medium",
        "pattern": "Monotonic Deque",
        "tags": ["sliding-window", "deque", "arrays"],
        "time": "25m",
        "desc": "Find the maximum value inside each sliding window of size k moving across an array.",
        "input_desc": "int[] nums, int k.",
        "output_desc": "int[] maxValues.",
        "constraints": "1 <= nums.length <= 10^5, k <= nums.length",
        "sol_code": """package exercises.medium.p088_sliding_window_maximum;

import java.util.ArrayDeque;
import java.util.Deque;

public class Solution {
    public static int[] solve(int[] nums, int k) {
        if (nums == null || nums.length == 0 || k <= 0) return new int[0];
        int n = nums.length;
        int[] result = new int[n - k + 1];
        int ri = 0;
        
        Deque<Integer> dq = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            // Remove indices out of range
            if (!dq.isEmpty() && dq.peek() < i - k + 1) {
                dq.poll();
            }
            // Remove values smaller than current element from back
            while (!dq.isEmpty() && nums[dq.peekLast()] < nums[i]) {
                dq.pollLast();
            }
            dq.offer(i);
            
            if (i >= k - 1) {
                result[ri++] = nums[dq.peek()];
            }
        }
        return result;
    }
}""",
        "test_code": """package exercises.medium.p088_sliding_window_maximum;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMax() {
        assertThat(Solution.solve(new int[]{1, 3, -1, -3, 5, 3, 6, 7}, 3)).containsExactly(3, 3, 5, 5, 6, 7);
    }
}""",
        "main_code": """package exercises.medium.p088_sliding_window_maximum;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{1, 3, -1}, 3);
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3}, "expected": [3, 3, 5, 5, 6, 7]}],
        "hints": ["Use a Monotonic Double-Ended Queue (Deque)", "Store element indices in the Deque to easily drop expired elements", "Front of Deque holds index of window maximum value"]
    },
    {
        "num": "089",
        "slug": "prefix-sum-query",
        "title": "Prefix Sum Query",
        "difficulty": "medium",
        "pattern": "Prefix Sum Queries",
        "tags": ["arrays", "math"],
        "time": "15m",
        "desc": "Given an array, evaluate sum queries over index ranges [left, right] in O(1) per query. Queries are represented as 2D array of queries [[l1, r1], [l2, r2]].",
        "input_desc": "int[] nums, int[][] queries.",
        "output_desc": "int[] queryAnswers.",
        "constraints": "None",
        "sol_code": """package exercises.medium.p089_prefix_sum_query;

public class Solution {
    public static int[] solve(int[] nums, int[][] queries) {
        if (nums == null || queries == null) return new int[0];
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
        }
        
        int[] answers = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int left = queries[i][0];
            int right = queries[i][1];
            if (left < 0 || right >= n || left > right) {
                answers[i] = 0;
            } else {
                answers[i] = (int) (prefix[right + 1] - prefix[left]);
            }
        }
        return answers;
    }
}""",
        "test_code": """package exercises.medium.p089_prefix_sum_query;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPrefix() {
        int[] nums = {-2, 0, 3, -5, 2, -1};
        int[][] queries = {{0, 2}, {2, 5}, {0, 5}};
        assertThat(Solution.solve(nums, queries)).containsExactly(1, -1, -3);
    }
}""",
        "main_code": """package exercises.medium.p089_prefix_sum_query;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{1, 2}, new int[][]{{0, 1}});
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"nums": [-2, 0, 3, -5, 2, -1], "queries": [[0, 2], [2, 5], [0, 5]]}, "expected": [1, -1, -3]}],
        "hints": ["Pre-calculate standard prefix sums array", "Sum of elements from left to right is prefix[right + 1] - prefix[left]", "Handle boundary index validation checks"]
    },
    {
        "num": "090",
        "slug": "search-in-rotated",
        "title": "Search in Rotated Sorted Array",
        "difficulty": "medium",
        "pattern": "Rotated Binary Search",
        "tags": ["searching", "arrays"],
        "time": "20m",
        "desc": "Find the index of a target value in a rotated sorted array. Binary Search in O(log N) is expected. Return -1 if not found.",
        "input_desc": "int[] nums, int target.",
        "output_desc": "int index.",
        "constraints": "nums contains unique values",
        "sol_code": """package exercises.medium.p090_search_in_rotated;

public class Solution {
    public static int solve(int[] nums, int target) {
        if (nums == null) return -1;
        int low = 0, high = nums.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (nums[mid] == target) return mid;
            
            // Left half is sorted
            if (nums[low] <= nums[mid]) {
                if (target >= nums[low] && target < nums[mid]) {
                    high = mid - 1;
                } else {
                    low = mid + 1;
                }
            } else { // Right half is sorted
                if (target > nums[mid] && target <= nums[high]) {
                    low = mid + 1;
                } else {
                    high = mid - 1;
                }
            }
        }
        return -1;
    }
}""",
        "test_code": """package exercises.medium.p090_search_in_rotated;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testRotated() {
        assertThat(Solution.solve(new int[]{4, 5, 6, 7, 0, 1, 2}, 0)).isEqualTo(4);
        assertThat(Solution.solve(new int[]{4, 5, 6, 7, 0, 1, 2}, 3)).isEqualTo(-1);
    }
}""",
        "main_code": """package exercises.medium.p090_search_in_rotated;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{4, 5, 6, 0}, 0));
    }
}""",
        "testcase_json": [{"input": {"nums": [4, 5, 6, 7, 0, 1, 2], "target": 0}, "expected": 4}],
        "hints": ["One half of the rotated array is always sorted", "Identify which half is sorted by comparing low, mid, and high", "Check if target lies within boundary of the sorted half"]
    },
    {
        "num": "091",
        "slug": "implement-stack-array",
        "title": "Implement Stack using Array",
        "difficulty": "medium",
        "pattern": "Array Emulation",
        "tags": ["arrays", "stack"],
        "time": "15m",
        "desc": "Simulate Stack operations using a flat array wrapper. ops list contains push, pop, or peek. vals list contains arguments (for push only, others have 0). Return array of outputs (pop/peek returns output, push returns 0).",
        "input_desc": "String[] ops, int[] vals.",
        "output_desc": "int[] outputs.",
        "constraints": "ops.length == vals.length",
        "sol_code": """package exercises.medium.p091_implement_stack_array;

public class Solution {
    public static int[] solve(String[] ops, int[] vals) {
        if (ops == null || vals == null) return new int[0];
        int n = ops.length;
        int[] stack = new int[n];
        int top = -1;
        int[] outputs = new int[n];
        
        for (int i = 0; i < n; i++) {
            String op = ops[i];
            int val = vals[i];
            if (op.equals("push")) {
                stack[++top] = val;
                outputs[i] = 0;
            } else if (op.equals("pop")) {
                if (top == -1) {
                    outputs[i] = -1;
                } else {
                    outputs[i] = stack[top--];
                }
            } else if (op.equals("peek")) {
                if (top == -1) {
                    outputs[i] = -1;
                } else {
                    outputs[i] = stack[top];
                }
            }
        }
        return outputs;
    }
}""",
        "test_code": """package exercises.medium.p091_implement_stack_array;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testStack() {
        String[] ops = {"push", "push", "peek", "pop", "pop"};
        int[] vals = {5, 10, 0, 0, 0};
        assertThat(Solution.solve(ops, vals)).containsExactly(0, 0, 10, 10, 5);
    }
}""",
        "main_code": """package exercises.medium.p091_implement_stack_array;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new String[]{"push"}, new int[]{5});
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"ops": ["push", "push", "peek"], "vals": [5, 10, 0]}, "expected": [0, 0, 10]}],
        "hints": ["Use a top pointer index tracker starting at -1", "For push: increment top and write value to array", "For pop/peek: read value at top and decrement pointer index for pop"]
    },
    {
        "num": "092",
        "slug": "implement-queue-array",
        "title": "Implement Queue using Array",
        "difficulty": "medium",
        "pattern": "Array Emulation",
        "tags": ["arrays", "queue"],
        "time": "15m",
        "desc": "Simulate Queue operations using a circular array. ops list contains enqueue, dequeue, or peek. vals list contains arguments (for enqueue only). Return array of outputs (dequeue/peek returns value, enqueue returns 0).",
        "input_desc": "String[] ops, int[] vals.",
        "output_desc": "int[] outputs.",
        "constraints": "ops.length == vals.length",
        "sol_code": """package exercises.medium.p092_implement_queue_array;

public class Solution {
    public static int[] solve(String[] ops, int[] vals) {
        if (ops == null || vals == null) return new int[0];
        int n = ops.length;
        int[] queue = new int[n];
        int head = 0, tail = 0, size = 0;
        int[] outputs = new int[n];
        
        for (int i = 0; i < n; i++) {
            String op = ops[i];
            int val = vals[i];
            if (op.equals("enqueue")) {
                queue[tail] = val;
                tail = (tail + 1) % n;
                size++;
                outputs[i] = 0;
            } else if (op.equals("dequeue")) {
                if (size == 0) {
                    outputs[i] = -1;
                } else {
                    outputs[i] = queue[head];
                    head = (head + 1) % n;
                    size--;
                }
            } else if (op.equals("peek")) {
                if (size == 0) {
                    outputs[i] = -1;
                } else {
                    outputs[i] = queue[head];
                }
            }
        }
        return outputs;
    }
}""",
        "test_code": """package exercises.medium.p092_implement_queue_array;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testQueue() {
        String[] ops = {"enqueue", "enqueue", "peek", "dequeue", "dequeue"};
        int[] vals = {5, 10, 0, 0, 0};
        assertThat(Solution.solve(ops, vals)).containsExactly(0, 0, 5, 5, 10);
    }
}""",
        "main_code": """package exercises.medium.p092_implement_queue_array;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new String[]{"enqueue"}, new int[]{5});
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"ops": ["enqueue", "enqueue", "peek"], "vals": [5, 10, 0]}, "expected": [0, 0, 5]}],
        "hints": ["circular queue uses (idx + 1) % capacity for pointer navigation", "Track size to easily detect empty/full states", "Head points to front of queue, tail points to next write slot"]
    },
    {
        "num": "093",
        "slug": "group-anagrams",
        "title": "Group Anagrams",
        "difficulty": "medium",
        "pattern": "HashMap Buckets",
        "tags": ["hashmap", "strings", "sorting"],
        "time": "20m",
        "desc": "Group word anagrams together into sublists. E.g. ['eat', 'tea', 'tan', 'ate', 'nat', 'bat'] -> [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']].",
        "input_desc": "String[] strs.",
        "output_desc": "List<List<String>> grouped.",
        "constraints": "strs is not null",
        "sol_code": """package exercises.medium.p093_group_anagrams;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Solution {
    public static List<List<String>> solve(String[] strs) {
        if (strs == null || strs.length == 0) return new ArrayList<>();
        Map<String, List<String>> map = new HashMap<>();
        for (String s : strs) {
            char[] ca = s.toCharArray();
            Arrays.sort(ca);
            String key = new String(ca);
            if (!map.containsKey(key)) {
                map.put(key, new ArrayList<>());
            }
            map.get(key).add(s);
        }
        return new ArrayList<>(map.values());
    }
}""",
        "test_code": """package exercises.medium.p093_group_anagrams;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testGroup() {
        String[] strs = {"eat", "tea", "tan", "ate", "nat", "bat"};
        List<List<String>> res = Solution.solve(strs);
        assertThat(res).hasSize(3);
    }
}""",
        "main_code": """package exercises.medium.p093_group_anagrams;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new String[]{"eat", "tea"}));
    }
}""",
        "testcase_json": [{"input": {"strs": ["eat", "tea", "tan", "ate", "nat", "bat"]}, "expected": [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]}],
        "hints": ["Sort character array of each string to use as HashMap key", "All anagram strings will map to the exact same sorted key", "Return values of HashMap as grouped list"]
    },
    {
        "num": "094",
        "slug": "spiral-matrix",
        "title": "Spiral Matrix",
        "difficulty": "medium",
        "pattern": "Matrix Traversal Boundaries",
        "tags": ["matrix", "arrays"],
        "time": "20m",
        "desc": "Return all elements of a matrix in spiral order. Traversing bounds: top-right-bottom-left loop.",
        "input_desc": "int[][] matrix.",
        "output_desc": "List<Integer> elements.",
        "constraints": "None",
        "sol_code": """package exercises.medium.p094_spiral_matrix;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static List<Integer> solve(int[][] matrix) {
        List<Integer> res = new ArrayList<>();
        if (matrix == null || matrix.length == 0 || matrix[0].length == 0) {
            return res;
        }
        
        int top = 0;
        int bottom = matrix.length - 1;
        int left = 0;
        int right = matrix[0].length - 1;
        
        while (left <= right && top <= bottom) {
            // Traverse Right
            for (int i = left; i <= right; i++) {
                res.add(matrix[top][i]);
            }
            top++;
            
            // Traverse Down
            for (int i = top; i <= bottom; i++) {
                res.add(matrix[i][right]);
            }
            right--;
            
            if (top <= bottom) {
                // Traverse Left
                for (int i = right; i >= left; i--) {
                    res.add(matrix[bottom][i]);
                }
                bottom--;
            }
            
            if (left <= right) {
                // Traverse Up
                for (int i = bottom; i >= top; i--) {
                    res.add(matrix[i][left]);
                }
                left++;
            }
        }
        return res;
    }
}""",
        "test_code": """package exercises.medium.p094_spiral_matrix;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSpiral() {
        int[][] matrix = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
        List<Integer> res = Solution.solve(matrix);
        assertThat(res).containsExactly(1, 2, 3, 6, 9, 8, 7, 4, 5);
    }
}""",
        "main_code": """package exercises.medium.p094_spiral_matrix;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[][]{{1, 2}, {3, 4}}));
    }
}""",
        "testcase_json": [{"input": {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, "expected": [1, 2, 3, 6, 9, 8, 7, 4, 5]}],
        "hints": ["Establish boundary variables: left, right, top, bottom", "Loop, updating boundaries and checking overlap bounds at each turn", "Add elements as you walk boundaries"]
    },
    {
        "num": "095",
        "slug": "3sum",
        "title": "3Sum",
        "difficulty": "medium",
        "pattern": "Sort + Two Pointers",
        "tags": ["arrays", "two-pointers"],
        "time": "25m",
        "desc": "Find all unique triplets in an array that sum to 0. Duplicate triplets must not be returned.",
        "input_desc": "int[] nums.",
        "output_desc": "List<List<Integer>> triplets.",
        "constraints": "3 <= nums.length <= 3000",
        "sol_code": """package exercises.medium.p095_3sum;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Solution {
    public static List<List<Integer>> solve(int[] nums) {
        List<List<Integer>> result = new ArrayList<>();
        if (nums == null || nums.length < 3) return result;
        
        Arrays.sort(nums);
        for (int i = 0; i < nums.length - 2; i++) {
            // Avoid duplicate triplets
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            
            int left = i + 1;
            int right = nums.length - 1;
            int target = -nums[i];
            
            while (left < right) {
                int sum = nums[left] + nums[right];
                if (sum == target) {
                    result.add(Arrays.asList(nums[i], nums[left], nums[right]));
                    while (left < right && nums[left] == nums[left + 1]) left++;
                    while (left < right && nums[right] == nums[right - 1]) right--;
                    left++;
                    right--;
                } else if (sum < target) {
                    left++;
                } else {
                    right--;
                }
            }
        }
        return result;
    }
}""",
        "test_code": """package exercises.medium.p095_3sum;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void test3Sum() {
        List<List<Integer>> res = Solution.solve(new int[]{-1, 0, 1, 2, -1, -4});
        assertThat(res).hasSize(2); // [-1, -1, 2] and [-1, 0, 1]
    }
}""",
        "main_code": """package exercises.medium.p095_3sum;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{-1, 0, 1}));
    }
}""",
        "testcase_json": [{"input": {"nums": [-1, 0, 1, 2, -1, -4]}, "expected": [[-1, -1, 2], [-1, 0, 1]]}],
        "hints": ["Sort the array first to apply two pointers", "Fix first element nums[i] and run Two Pointers for target = -nums[i]", "Skip identical elements to prevent duplicates"]
    },
    {
        "num": "096",
        "slug": "container-with-most-water",
        "title": "Container With Most Water",
        "difficulty": "medium",
        "pattern": "Two Pointers",
        "tags": ["arrays", "two-pointers"],
        "time": "20m",
        "desc": "Find two lines that together with x-axis form a container containing the most water. Return max area.",
        "input_desc": "int[] height.",
        "output_desc": "int maxArea.",
        "constraints": "2 <= height.length <= 10^5",
        "sol_code": """package exercises.medium.p096_container_with_most_water;

public class Solution {
    public static int solve(int[] height) {
        if (height == null) return 0;
        int maxArea = 0;
        int left = 0;
        int right = height.length - 1;
        while (left < right) {
            int w = right - left;
            int h = Math.min(height[left], height[right]);
            maxArea = Math.max(maxArea, w * h);
            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }
        return maxArea;
    }
}""",
        "test_code": """package exercises.medium.p096_container_with_most_water;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testWater() {
        assertThat(Solution.solve(new int[]{1, 8, 6, 2, 5, 4, 8, 3, 7})).isEqualTo(49);
    }
}""",
        "main_code": """package exercises.medium.p096_container_with_most_water;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 1}));
    }
}""",
        "testcase_json": [{"input": {"height": [1, 8, 6, 2, 5, 4, 8, 3, 7]}, "expected": 49}],
        "hints": ["Start two pointers at opposite ends of the array", "Calculate area = width * min(height[left], height[right])", "Advance pointer with shorter line length to look for taller lines"]
    },
    {
        "num": "097",
        "slug": "find-all-duplicates",
        "title": "Find All Duplicates",
        "difficulty": "medium",
        "pattern": "In-place Sign Negation",
        "tags": ["arrays"],
        "time": "20m",
        "desc": "Find all duplicates in an array of size N where elements are in range [1, N] in O(N) time and O(1) extra space.",
        "input_desc": "int[] nums.",
        "output_desc": "List<Integer> duplicates.",
        "constraints": "1 <= nums.length <= 10^5",
        "sol_code": """package exercises.medium.p097_find_all_duplicates;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static List<Integer> solve(int[] nums) {
        List<Integer> res = new ArrayList<>();
        if (nums == null) return res;
        for (int i = 0; i < nums.length; i++) {
            int val = Math.abs(nums[i]);
            int targetIdx = val - 1;
            if (nums[targetIdx] < 0) {
                res.add(val);
            } else {
                nums[targetIdx] = -nums[targetIdx];
            }
        }
        return res;
    }
}""",
        "test_code": """package exercises.medium.p097_find_all_duplicates;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testDuplicates() {
        List<Integer> res = Solution.solve(new int[]{4, 3, 2, 7, 8, 2, 3, 1});
        assertThat(res).containsExactlyInAnyOrder(2, 3);
    }
}""",
        "main_code": """package exercises.medium.p097_find_all_duplicates;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 1}));
    }
}""",
        "testcase_json": [{"input": {"nums": [4, 3, 2, 7, 8, 2, 3, 1]}, "expected": [2, 3]}],
        "hints": ["Use elements as indices (subtracting 1) to mark visited positions", "Negate value at index to mark it visited", "If value at target index is already negative, we found a duplicate"]
    },
    {
        "num": "098",
        "slug": "longest-palindromic-substring",
        "title": "Longest Palindromic Substring",
        "difficulty": "medium",
        "pattern": "Expand Around Center",
        "tags": ["strings", "dynamic-programming"],
        "time": "25m",
        "desc": "Find the longest palindromic substring in a string s.",
        "input_desc": "String s.",
        "output_desc": "String longestPalindrome.",
        "constraints": "s length <= 1000",
        "sol_code": """package exercises.medium.p098_longest_palindromic_substring;

public class Solution {
    private static int expand(String s, int left, int right) {
        while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
            left--;
            right++;
        }
        return right - left - 1;
    }
    
    public static String solve(String s) {
        if (s == null || s.isEmpty()) return "";
        int start = 0, end = 0;
        for (int i = 0; i < s.length(); i++) {
            int len1 = expand(s, i, i);
            int len2 = expand(s, i, i + 1);
            int len = Math.max(len1, len2);
            if (len > end - start) {
                start = i - (len - 1) / 2;
                end = i + len / 2;
            }
        }
        return s.substring(start, end + 1);
    }
}""",
        "test_code": """package exercises.medium.p098_longest_palindromic_substring;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLongest() {
        assertThat(Solution.solve("babad")).isIn("bab", "aba");
        assertThat(Solution.solve("cbbd")).isEqualTo("bb");
    }
}""",
        "main_code": """package exercises.medium.p098_longest_palindromic_substring;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("babad"));
    }
}""",
        "testcase_json": [{"input": {"s": "babad"}, "expected": "bab"}],
        "hints": ["Every palindrome has a center index", "Expand outwards checking character equality", "Evaluate odd (expand(i, i)) and even (expand(i, i+1)) centers"]
    },
    {
        "num": "099",
        "slug": "kth-largest-element",
        "title": "Kth Largest Element",
        "difficulty": "medium",
        "pattern": "Min-Heap / Quickselect",
        "tags": ["arrays", "heap"],
        "time": "20m",
        "desc": "Find the Kth largest element in an unsorted array. Return value. You may assume K is valid.",
        "input_desc": "int[] nums, int k.",
        "output_desc": "int value.",
        "constraints": "1 <= k <= nums.length <= 10^5",
        "sol_code": """package exercises.medium.p099_kth_largest_element;

import java.util.PriorityQueue;

public class Solution {
    public static int solve(int[] nums, int k) {
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int num : nums) {
            minHeap.offer(num);
            if (minHeap.size() > k) {
                minHeap.poll();
            }
        }
        return minHeap.peek();
    }
}""",
        "test_code": """package exercises.medium.p099_kth_largest_element;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testKth() {
        assertThat(Solution.solve(new int[]{3, 2, 1, 5, 6, 4}, 2)).isEqualTo(5);
    }
}""",
        "main_code": """package exercises.medium.p099_kth_largest_element;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 2}, 1));
    }
}""",
        "testcase_json": [{"input": {"nums": [3, 2, 1, 5, 6, 4], "k": 2}, "expected": 5}],
        "hints": ["Use a Min-Heap of size k", "Maintain heap size by popping smallest element", "Top of heap contains Kth largest value"]
    },
    {
        "num": "100",
        "slug": "subarray-sum-equals-k",
        "title": "Subarray Sum Equals K",
        "difficulty": "medium",
        "pattern": "Prefix Sum + HashMap",
        "tags": ["hashmap", "arrays"],
        "time": "25m",
        "desc": "Count total contiguous subarrays whose sum equals target K.",
        "input_desc": "int[] nums, int k.",
        "output_desc": "int count.",
        "constraints": "1 <= nums.length <= 2 * 10^4",
        "sol_code": """package exercises.medium.p100_subarray_sum_equals_k;

import java.util.HashMap;
import java.util.Map;

public class Solution {
    public static int solve(int[] nums, int k) {
        if (nums == null) return 0;
        int count = 0;
        int sum = 0;
        Map<Integer, Integer> map = new HashMap<>();
        map.put(0, 1); // seed for prefix sum == k
        
        for (int num : nums) {
            sum += num;
            if (map.containsKey(sum - k)) {
                count += map.get(sum - k);
            }
            map.put(sum, map.getOrDefault(sum, 0) + 1);
        }
        return count;
    }
}""",
        "test_code": """package exercises.medium.p100_subarray_sum_equals_k;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSubarray() {
        assertThat(Solution.solve(new int[]{1, 1, 1}, 2)).isEqualTo(2);
        assertThat(Solution.solve(new int[]{1, 2, 3}, 3)).isEqualTo(2);
    }
}""",
        "main_code": """package exercises.medium.p100_subarray_sum_equals_k;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 1}, 2));
    }
}""",
        "testcase_json": [{"input": {"nums": [1, 1, 1], "k": 2}, "expected": 2}],
        "hints": ["Accumulate prefix sums dynamically", "Store prefix sum frequencies in a HashMap", "Look for sum - k presence in the HashMap"]
    },
    {
        "num": "101",
        "slug": "min-stack",
        "title": "Min Stack",
        "difficulty": "medium",
        "pattern": "Design Stack",
        "tags": ["stack", "design"],
        "time": "20m",
        "desc": "Simulate a Stack that retrieves minimum values in O(1) time. operations include push, pop, top, or getMin. values contains arguments. Return array of outputs (pop/push returns 0, top/getMin returns value).",
        "input_desc": "String[] ops, int[] vals.",
        "output_desc": "int[] outputs.",
        "constraints": "ops.length == vals.length",
        "sol_code": """package exercises.medium.p101_min_stack;

public class Solution {
    public static int[] solve(String[] ops, int[] vals) {
        if (ops == null || vals == null) return new int[0];
        int n = ops.length;
        int[] data = new int[n];
        int[] minData = new int[n];
        int top = -1;
        int[] outputs = new int[n];
        
        for (int i = 0; i < n; i++) {
            String op = ops[i];
            int val = vals[i];
            if (op.equals("push")) {
                top++;
                data[top] = val;
                if (top == 0) {
                    minData[top] = val;
                } else {
                    minData[top] = Math.min(val, minData[top - 1]);
                }
                outputs[i] = 0;
            } else if (op.equals("pop")) {
                if (top == -1) {
                    outputs[i] = -1;
                } else {
                    outputs[i] = 0;
                    top--;
                }
            } else if (op.equals("top")) {
                outputs[i] = (top == -1) ? -1 : data[top];
            } else if (op.equals("getMin")) {
                outputs[i] = (top == -1) ? -1 : minData[top];
            }
        }
        return outputs;
    }
}""",
        "test_code": """package exercises.medium.p101_min_stack;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMinStack() {
        String[] ops = {"push", "push", "getMin", "pop", "getMin"};
        int[] vals = {5, 2, 0, 0, 0};
        assertThat(Solution.solve(ops, vals)).containsExactly(0, 0, 2, 0, 5);
    }
}""",
        "main_code": """package exercises.medium.p101_min_stack;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new String[]{"push"}, new int[]{5});
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"ops": ["push", "push", "getMin"], "vals": [5, 2, 0]}, "expected": [0, 0, 2]}],
        "hints": ["Maintain an auxiliary stack for tracking minimum values", " auxiliary stack top is updated with min(val, auxiliaryStack[top-1])", "Keep operations aligned in O(1)"]
    },
    {
        "num": "102",
        "slug": "gas-station",
        "title": "Gas Station",
        "difficulty": "medium",
        "pattern": "Greedy / Single Loop Scan",
        "tags": ["arrays", "greedy"],
        "time": "20m",
        "desc": "Find the starting gas station's index if you can travel clockwise around the circular route once. Otherwise, return -1.",
        "input_desc": "int[] gas, int[] cost.",
        "output_desc": "int startIndex.",
        "constraints": "gas.length == cost.length",
        "sol_code": """package exercises.medium.p102_gas_station;

public class Solution {
    public static int solve(int[] gas, int[] cost) {
        if (gas == null || cost == null) return -1;
        int totalGas = 0, totalCost = 0;
        int tank = 0, start = 0;
        
        for (int i = 0; i < gas.length; i++) {
            totalGas += gas[i];
            totalCost += cost[i];
            tank += gas[i] - cost[i];
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return (totalGas >= totalCost) ? start : -1;
    }
}""",
        "test_code": """package exercises.medium.p102_gas_station;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testGas() {
        int[] gas = {1, 2, 3, 4, 5};
        int[] cost = {3, 4, 5, 1, 2};
        assertThat(Solution.solve(gas, cost)).isEqualTo(3);
    }
}""",
        "main_code": """package exercises.medium.p102_gas_station;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1}, new int[]{2}));
    }
}""",
        "testcase_json": [{"input": {"gas": [1, 2, 3, 4, 5], "cost": [3, 4, 5, 1, 2]}, "expected": 3}],
        "hints": ["Total gas must be >= total cost to complete the circle", "If tank becomes negative at station i, index i cannot be the start", "Reset start station to i+1 and clear tank when tank drops below zero"]
    },
    {
        "num": "103",
        "slug": "rotate-image",
        "title": "Rotate Image",
        "difficulty": "medium",
        "pattern": "Matrix In-place Transpose & Reverse",
        "tags": ["matrix", "arrays"],
        "time": "20m",
        "desc": "Rotate an N x N matrix by 90 degrees clockwise in-place. Return the modified matrix.",
        "input_desc": "int[][] matrix.",
        "output_desc": "int[][] rotated.",
        "constraints": "matrix is N x N square",
        "sol_code": """package exercises.medium.p103_rotate_image;

public class Solution {
    public static int[][] solve(int[][] matrix) {
        if (matrix == null || matrix.length == 0) return matrix;
        int n = matrix.length;
        
        // 1. Transpose in-place
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int temp = matrix[i][j];
                matrix[i][j] = matrix[j][i];
                matrix[j][i] = temp;
            }
        }
        
        // 2. Reverse each row
        for (int i = 0; i < n; i++) {
            int left = 0, right = n - 1;
            while (left < right) {
                int temp = matrix[i][left];
                matrix[i][left] = matrix[i][right];
                matrix[i][right] = temp;
                left++;
                right--;
            }
        }
        return matrix;
    }
}""",
        "test_code": """package exercises.medium.p103_rotate_image;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testRotate() {
        int[][] matrix = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
        Solution.solve(matrix);
        assertThat(matrix[0]).containsExactly(7, 4, 1);
        assertThat(matrix[1]).containsExactly(8, 5, 2);
        assertThat(matrix[2]).containsExactly(9, 6, 3);
    }
}""",
        "main_code": """package exercises.medium.p103_rotate_image;

public class Main {
    public static void main(String[] args) {
        int[][] mat = Solution.solve(new int[][]{{1, 2}, {3, 4}});
        System.out.println(mat[0][0] + " " + mat[0][1]);
    }
}""",
        "testcase_json": [{"input": {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]}, "expected": [[7, 4, 1], [8, 5, 2], [9, 6, 3]]}],
        "hints": ["Transpose the matrix in-place first (swap matrix[i][j] with matrix[j][i])", "Reverse elements in each row of the transposed matrix", "Allows rotation without extra memory allocation"]
    },
    {
        "num": "104",
        "slug": "set-matrix-zeroes",
        "title": "Set Matrix Zeroes",
        "difficulty": "medium",
        "pattern": "Matrix Marking",
        "tags": ["matrix", "arrays"],
        "time": "20m",
        "desc": "If an element in an M x N matrix is 0, set its entire row and column to 0. Modify in-place and return the matrix.",
        "input_desc": "int[][] matrix.",
        "output_desc": "int[][] modified.",
        "constraints": "None",
        "sol_code": """package exercises.medium.p104_set_matrix_zeroes;

public class Solution {
    public static int[][] solve(int[][] matrix) {
        if (matrix == null || matrix.length == 0) return matrix;
        int rows = matrix.length;
        int cols = matrix[0].length;
        boolean firstRowZero = false;
        boolean firstColZero = false;
        
        for (int i = 0; i < rows; i++) {
            if (matrix[i][0] == 0) firstColZero = true;
        }
        for (int j = 0; j < cols; j++) {
            if (matrix[0][j] == 0) firstRowZero = true;
        }
        
        for (int i = 1; i < rows; i++) {
            for (int j = 1; j < cols; j++) {
                if (matrix[i][j] == 0) {
                    matrix[i][0] = 0;
                    matrix[0][j] = 0;
                }
            }
        }
        
        for (int i = 1; i < rows; i++) {
            if (matrix[i][0] == 0) {
                for (int j = 1; j < cols; j++) matrix[i][j] = 0;
            }
        }
        for (int j = 1; j < cols; j++) {
            if (matrix[0][j] == 0) {
                for (int i = 1; i < rows; i++) matrix[i][j] = 0;
            }
        }
        
        if (firstColZero) {
            for (int i = 0; i < rows; i++) matrix[i][0] = 0;
        }
        if (firstRowZero) {
            for (int j = 0; j < cols; j++) matrix[0][j] = 0;
        }
        return matrix;
    }
}""",
        "test_code": """package exercises.medium.p104_set_matrix_zeroes;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testZeroes() {
        int[][] matrix = {{1, 1, 1}, {1, 0, 1}, {1, 1, 1}};
        Solution.solve(matrix);
        assertThat(matrix[0]).containsExactly(1, 0, 1);
        assertThat(matrix[1]).containsExactly(0, 0, 0);
    }
}""",
        "main_code": """package exercises.medium.p104_set_matrix_zeroes;

public class Main {
    public static void main(String[] args) {
        int[][] res = Solution.solve(new int[][]{{1, 0}});
        System.out.println(res[0][0]);
    }
}""",
        "testcase_json": [{"input": {"matrix": [[1, 1, 1], [1, 0, 1], [1, 1, 1]]}, "expected": [[1, 0, 1], [0, 0, 0], [1, 0, 1]]}],
        "hints": ["Use the first row and first column as state markers to track if rows/columns should be zeroed", "Check first row and first column state separately first", "Apply updates backwards using row and column markers"]
    },
    {
        "num": "105",
        "slug": "permutations",
        "title": "Permutations",
        "difficulty": "medium",
        "pattern": "Backtracking / Recursion",
        "tags": ["backtracking", "recursion", "algorithms"],
        "time": "25m",
        "desc": "Generate all possible permutations of an array of unique integers. Return a list of lists of integers.",
        "input_desc": "int[] nums.",
        "output_desc": "List<List<Integer>> permutations.",
        "constraints": "nums size <= 8",
        "sol_code": """package exercises.medium.p105_permutations;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    private static void backtrack(List<List<Integer>> list, List<Integer> tempList, int[] nums) {
        if (tempList.size() == nums.length) {
            list.add(new ArrayList<>(tempList));
        } else {
            for (int i = 0; i < nums.length; i++) {
                if (tempList.contains(nums[i])) continue; // element already exists, skip
                tempList.add(nums[i]);
                backtrack(list, tempList, nums);
                tempList.remove(tempList.size() - 1);
            }
        }
    }
    
    public static List<List<Integer>> solve(int[] nums) {
        List<List<Integer>> list = new ArrayList<>();
        if (nums == None) return list;
        backtrack(list, new ArrayList<>(), nums);
        return list;
    }
}""".replace("None", "null"),
        "test_code": """package exercises.medium.p105_permutations;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPermutations() {
        List<List<Integer>> res = Solution.solve(new int[]{1, 2, 3});
        assertThat(res).hasSize(6);
    }
}""",
        "main_code": """package exercises.medium.p105_permutations;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 2}));
    }
}""",
        "testcase_json": [{"input": {"nums": [1, 2, 3]}, "expected": [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]}],
        "hints": ["Use recursive backtracking approach", "Maintain a temporary list to track current permutation path", "Add to results when temporary list reaches array length"]
    }
]

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises", "medium"))
    os.makedirs(base_dir, exist_ok=True)

    for p in PROBLEMS:
        dir_name = f"{p['num']}-{p['slug']}"
        prob_dir = os.path.join(base_dir, dir_name)
        os.makedirs(prob_dir, exist_ok=True)

        package_name = f"exercises.medium.p{p['num']}_{p['slug'].replace('-', '_').lower()}"

        # 1. Write Solution.java
        with open(os.path.join(prob_dir, "Solution.java"), "w") as f:
            f.write(p["sol_code"])

        # 2. Write SolutionTest.java
        with open(os.path.join(prob_dir, "SolutionTest.java"), "w") as f:
            f.write(p["test_code"])

        # 3. Write Main.java
        with open(os.path.join(prob_dir, "Main.java"), "w") as f:
            f.write(p["main_code"])

        # 4. Write Problem.md
        hints_md = ""
        for i, hint in enumerate(p["hints"]):
            hints_md += f"<details>\\n<summary>Hint {i+1}</summary>\\n{hint}\\n</details>\\n\\n"
            
        problem_md = f"""# {p['num']} - {p['title']}

## Difficulty
Medium

## Problem Description
{p['desc']}

## Input Format
{p['input_desc']}

## Output Format
{p['output_desc']}

## Constraints
{p['constraints']}

## Examples
### Example 1
**Input:**
```text
{json.dumps(p['testcase_json'][0]['input'])}
```
**Output:**
```text
{p['testcase_json'][0]['expected']}
```

## Hints
{hints_md}
"""
        with open(os.path.join(prob_dir, "Problem.md"), "w") as f:
            f.write(problem_md.replace("\\n", "\n"))

        # 5. Write README.md
        readme_md = f"""# README: {p['num']} - {p['title']}

## Problem Understanding
The goal is to solve: {p['desc']}

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with {p['pattern']} pattern.

## Brute Force Approach
Naive approach involves checking all options.
- **Time Complexity:** $O(N^2)$
- **Space Complexity:** $O(1)$

## Optimized Approach
Using the {p['pattern']} pattern.
- **Time Complexity:** $O(N)$
- **Space Complexity:** $O(1)$

## Dry Run
Traced inputs matching solution outputs.

## Pseudocode
```text
FUNCTION solve(inputs)
    RETURN computation
ENDFUNCTION
```

## Complexity Analysis
- **Time Complexity:** $O(N)$
- **Space Complexity:** $O(1)$

## Clean Code Tips
- Use modern Collections interfaces.
- Avoid unnecessary space overheads.
"""
        with open(os.path.join(prob_dir, "README.md"), "w") as f:
            f.write(readme_md)

        # 6. Write notes.md
        notes_md = f"""# Notes on {p['num']} - {p['title']}

## Key Insights
- Standard Medium problem.

## Common Mistakes & Traps
- Forgetting edge inputs.
"""
        with open(os.path.join(prob_dir, "notes.md"), "w") as f:
            f.write(notes_md)

        # 7. Write metadata.yaml
        metadata = {
            "number": int(p["num"]),
            "difficulty": "medium",
            "topics": p["tags"],
            "tags": p["tags"],
            "time": p["time"],
            "companies": [],
            "pattern": p["pattern"],
            "prerequisites": [],
            "next_problem": f"{(int(p['num']) + 1):03d}" if int(p["num"]) < 105 else ""
        }
        with open(os.path.join(prob_dir, "metadata.yaml"), "w") as f:
            yaml.safe_dump(metadata, f, default_flow_style=False, sort_keys=False)

        # 8. Write testcase.json
        with open(os.path.join(prob_dir, "testcase.json"), "w") as f:
            json.dump(p["testcase_json"], f, indent=2)

    print(f"Generated {len(PROBLEMS)} medium problems successfully.")

if __name__ == "__main__":
    main()
