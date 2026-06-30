#!/usr/bin/env python3
import os
import yaml
import json

PROBLEMS = [
    {
        "num": "041",
        "slug": "reverse-number",
        "title": "Reverse Number",
        "difficulty": "easy",
        "pattern": "Math Manipulation",
        "tags": ["math", "logic"],
        "time": "15m",
        "desc": "Reverse the digits of an integer n. Keep the sign intact. E.g. 1234 -> 4321, -123 -> -321. Avoid overflow (if it overflows 32-bit signed integer range, return 0).",
        "input_desc": "int n.",
        "output_desc": "int reversed.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "sol_code": """package exercises.easy.p041_reverse_number;

public class Solution {
    public static int solve(int n) {
        long reversed = 0;
        int temp = Math.abs(n);
        while (temp > 0) {
            reversed = reversed * 10 + (temp % 10);
            temp /= 10;
        }
        if (reversed > Integer.MAX_VALUE) {
            return 0;
        }
        return n < 0 ? (int) -reversed : (int) reversed;
    }
}""",
        "test_code": """package exercises.easy.p041_reverse_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testReverse() {
        assertThat(Solution.solve(1234)).isEqualTo(4321);
        assertThat(Solution.solve(-123)).isEqualTo(-321);
        assertThat(Solution.solve(120)).isEqualTo(21);
        assertThat(Solution.solve(0)).isEqualTo(0);
        assertThat(Solution.solve(1534236469)).isEqualTo(0); // overflow case
    }
}""",
        "main_code": """package exercises.easy.p041_reverse_number;

public class Main {
    public static void main(String[] args) {
        System.out.println("Reversed: " + Solution.solve(-123));
    }
}""",
        "testcase_json": [{"input": {"n": 1234}, "expected": 4321}],
        "hints": ["Extract digits using % 10", "Multiply reversed result by 10 and add the digit", "Use long to detect 32-bit signed integer overflow"]
    },
    {
        "num": "042",
        "slug": "reverse-string",
        "title": "Reverse String",
        "difficulty": "easy",
        "pattern": "String Iteration / Two Pointers",
        "tags": ["strings", "two-pointers"],
        "time": "10m",
        "desc": "Reverse a given string. If the string is null, return null.",
        "input_desc": "String s.",
        "output_desc": "String reversed.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p042_reverse_string;

public class Solution {
    public static String solve(String s) {
        if (s == null) return null;
        char[] chars = s.toCharArray();
        int left = 0, right = chars.length - 1;
        while (left < right) {
            char temp = chars[left];
            chars[left] = chars[right];
            chars[right] = temp;
            left++;
            right--;
        }
        return new String(chars);
    }
}""",
        "test_code": """package exercises.easy.p042_reverse_string;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testReverse() {
        assertThat(Solution.solve("hello")).isEqualTo("olleh");
        assertThat(Solution.solve("a")).isEqualTo("a");
        assertThat(Solution.solve("")).isEqualTo("");
        assertThat(Solution.solve(null)).isNull();
    }
}""",
        "main_code": """package exercises.easy.p042_reverse_string;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("hello"));
    }
}""",
        "testcase_json": [{"input": {"s": "hello"}, "expected": "olleh"}],
        "hints": ["Convert string to a char array first", "Swap characters from outside in using two pointers", "Return new string from the array"]
    },
    {
        "num": "043",
        "slug": "palindrome-string",
        "title": "Palindrome String",
        "difficulty": "easy",
        "pattern": "Two Pointers",
        "tags": ["strings", "two-pointers"],
        "time": "10m",
        "desc": "Check if a string is a palindrome. Treat case-insensitively and ignore non-alphanumeric characters. Null string returns false.",
        "input_desc": "String s.",
        "output_desc": "boolean isPalindrome.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p043_palindrome_string;

public class Solution {
    public static boolean solve(String s) {
        if (s == null) return false;
        int left = 0, right = s.length() - 1;
        while (left < right) {
            char cl = s.charAt(left);
            char cr = s.charAt(right);
            if (!Character.isLetterOrDigit(cl)) {
                left++;
            } else if (!Character.isLetterOrDigit(cr)) {
                right--;
            } else {
                if (Character.toLowerCase(cl) != Character.toLowerCase(cr)) {
                    return false;
                }
                left++;
                right--;
            }
        }
        return true;
    }
}""",
        "test_code": """package exercises.easy.p043_palindrome_string;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPalindrome() {
        assertThat(Solution.solve("A man, a plan, a canal: Panama")).isTrue();
        assertThat(Solution.solve("race a car")).isFalse();
        assertThat(Solution.solve("   ")).isTrue();
        assertThat(Solution.solve(null)).isFalse();
    }
}""",
        "main_code": """package exercises.easy.p043_palindrome_string;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("A man, a plan, a canal: Panama"));
    }
}""",
        "testcase_json": [{"input": {"s": "A man, a plan, a canal: Panama"}, "expected": True}],
        "hints": ["Use two pointers at opposite ends of the string", "Skip non-alphanumeric characters", "Compare lowercase versions of characters"]
    },
    {
        "num": "044",
        "slug": "palindrome-number",
        "title": "Palindrome Number",
        "difficulty": "easy",
        "pattern": "Math Manipulation",
        "tags": ["math"],
        "time": "15m",
        "desc": "Check if an integer is a palindrome without converting it to a string. Negative integers are not palindromes.",
        "input_desc": "int n.",
        "output_desc": "boolean isPalindrome.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "sol_code": """package exercises.easy.p044_palindrome_number;

public class Solution {
    public static boolean solve(int n) {
        if (n < 0) return false;
        if (n < 10) return true;
        
        int temp = n;
        int reversed = 0;
        while (temp > 0) {
            reversed = reversed * 10 + (temp % 10);
            temp /= 10;
        }
        return reversed == n;
    }
}""",
        "test_code": """package exercises.easy.p044_palindrome_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPalindrome() {
        assertThat(Solution.solve(121)).isTrue();
        assertThat(Solution.solve(-121)).isFalse();
        assertThat(Solution.solve(10)).isFalse();
        assertThat(Solution.solve(0)).isTrue();
    }
}""",
        "main_code": """package exercises.easy.p044_palindrome_number;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(121));
    }
}""",
        "testcase_json": [{"input": {"n": 121}, "expected": True}],
        "hints": ["Any negative number is not a palindrome", "Rebuild the number backwards by extracting digits", "Compare reconstructed value with original input value"]
    },
    {
        "num": "045",
        "slug": "armstrong-number",
        "title": "Armstrong Number",
        "difficulty": "easy",
        "pattern": "Math Digit Extraction",
        "tags": ["math"],
        "time": "15m",
        "desc": "Check if a number is an Armstrong number (Narcissistic number), where the sum of its digits raised to the power of the number of digits equals the original number. Negative numbers return false.",
        "input_desc": "int n.",
        "output_desc": "boolean isArmstrong.",
        "constraints": "n <= 10^7",
        "sol_code": """package exercises.easy.p045_armstrong_number;

public class Solution {
    public static boolean solve(int n) {
        if (n < 0) return false;
        
        int temp = n;
        int digits = 0;
        while (temp > 0) {
            digits++;
            temp /= 10;
        }
        
        temp = n;
        long sum = 0;
        while (temp > 0) {
            int digit = temp % 10;
            sum += Math.pow(digit, digits);
            temp /= 10;
        }
        
        return sum == n;
    }
}""",
        "test_code": """package exercises.easy.p045_armstrong_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testArmstrong() {
        assertThat(Solution.solve(153)).isTrue(); // 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153
        assertThat(Solution.solve(370)).isTrue();
        assertThat(Solution.solve(9474)).isTrue(); // 9^4 + 4^4 + 7^4 + 4^4 = 9474
        assertThat(Solution.solve(123)).isFalse();
        assertThat(Solution.solve(-153)).isFalse();
    }
}""",
        "main_code": """package exercises.easy.p045_armstrong_number;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(153));
    }
}""",
        "testcase_json": [{"input": {"n": 153}, "expected": True}],
        "hints": ["Count the number of digits in the integer first", "Raise each digit to that count and sum them up", "Compare the sum to the original number"]
    },
    {
        "num": "046",
        "slug": "gcd",
        "title": "Greatest Common Divisor (GCD)",
        "difficulty": "easy",
        "pattern": "Euclidean Algorithm",
        "tags": ["math", "algorithms"],
        "time": "15m",
        "desc": "Calculate the Greatest Common Divisor (GCD) of two non-negative integers a and b using the Euclidean algorithm.",
        "input_desc": "int a, int b.",
        "output_desc": "int gcd.",
        "constraints": "a, b >= 0",
        "sol_code": """package exercises.easy.p046_gcd;

public class Solution {
    public static int solve(int a, int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }
}""",
        "test_code": """package exercises.easy.p046_gcd;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testGcd() {
        assertThat(Solution.solve(48, 18)).isEqualTo(6);
        assertThat(Solution.solve(56, 15)).isEqualTo(1);
        assertThat(Solution.solve(0, 5)).isEqualTo(5);
        assertThat(Solution.solve(10, 0)).isEqualTo(10);
    }
}""",
        "main_code": """package exercises.easy.p046_gcd;

public class Main {
    public static void main(String[] args) {
        System.out.println("GCD of 48 and 18 is: " + Solution.solve(48, 18));
    }
}""",
        "testcase_json": [{"input": {"a": 48, "b": 18}, "expected": 6}],
        "hints": ["Use the Euclidean algorithm: gcd(a, b) = gcd(b, a % b)", "Loop until b becomes 0", "Return a as the final result"]
    },
    {
        "num": "047",
        "slug": "lcm",
        "title": "Least Common Multiple (LCM)",
        "difficulty": "easy",
        "pattern": "GCD derivation",
        "tags": ["math"],
        "time": "15m",
        "desc": "Calculate the Least Common Multiple (LCM) of two non-negative integers a and b. Formula: LCM(a, b) = (a * b) / GCD(a, b). Return 0 if either is 0.",
        "input_desc": "int a, int b.",
        "output_desc": "int lcm.",
        "constraints": "a, b >= 0",
        "sol_code": """package exercises.easy.p047_lcm;

public class Solution {
    private static int gcd(int a, int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }
    
    public static int solve(int a, int b) {
        if (a == 0 || b == 0) return 0;
        // Avoid overflow in product before division
        long product = (long) a * b;
        return (int) (product / gcd(a, b));
    }
}""",
        "test_code": """package exercises.easy.p047_lcm;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLcm() {
        assertThat(Solution.solve(12, 18)).isEqualTo(36);
        assertThat(Solution.solve(5, 7)).isEqualTo(35);
        assertThat(Solution.solve(0, 10)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.easy.p047_lcm;

public class Main {
    public static void main(String[] args) {
        System.out.println("LCM: " + Solution.solve(12, 18));
    }
}""",
        "testcase_json": [{"input": {"a": 12, "b": 18}, "expected": 36}],
        "hints": ["Find the Greatest Common Divisor (GCD) of a and b first", "Compute LCM = (a * b) / GCD(a, b)", "Cast to long to prevent overflow during multiplication"]
    },
    {
        "num": "048",
        "slug": "bubble-sort",
        "title": "Bubble Sort",
        "difficulty": "easy",
        "pattern": "Bubble Sort / In-place Swap",
        "tags": ["sorting", "arrays"],
        "time": "15m",
        "desc": "Sort an array of integers in ascending order using Bubble Sort. If null, return null.",
        "input_desc": "int[] arr.",
        "output_desc": "int[] sorted.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p048_bubble_sort;

public class Solution {
    public static int[] solve(int[] arr) {
        if (arr == null) return null;
        int n = arr.length;
        boolean swapped;
        for (int i = 0; i < n - 1; i++) {
            swapped = false;
            for (int j = 0; j < n - i - 1; j++) {
                if (arr[j] > arr[j + 1]) {
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                    swapped = true;
                }
            }
            if (!swapped) break; // Array is sorted early
        }
        return arr;
    }
}""",
        "test_code": """package exercises.easy.p048_bubble_sort;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSort() {
        assertThat(Solution.solve(new int[]{5, 1, 4, 2, 8})).containsExactly(1, 2, 4, 5, 8);
        assertThat(Solution.solve(new int[]{})).isEmpty();
        assertThat(Solution.solve(null)).isNull();
    }
}""",
        "main_code": """package exercises.easy.p048_bubble_sort;

public class Main {
    public static void main(String[] args) {
        int[] sorted = Solution.solve(new int[]{5, 1, 4, 2, 8});
        for (int x : sorted) System.out.print(x + " ");
    }
}""",
        "testcase_json": [{"input": {"arr": [5, 1, 4, 2, 8]}, "expected": [1, 2, 4, 5, 8]}],
        "hints": ["Compare adjacent elements and swap if out of order", "Optimize by tracking if any swap occurred in a pass", "Break early if no swaps occurred"]
    },
    {
        "num": "049",
        "slug": "selection-sort",
        "title": "Selection Sort",
        "difficulty": "easy",
        "pattern": "Selection Sort / Minimum Selection",
        "tags": ["sorting", "arrays"],
        "time": "15m",
        "desc": "Sort an array of integers in ascending order using Selection Sort. If null, return null.",
        "input_desc": "int[] arr.",
        "output_desc": "int[] sorted.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p049_selection_sort;

public class Solution {
    public static int[] solve(int[] arr) {
        if (arr == null) return null;
        int n = arr.length;
        for (int i = 0; i < n - 1; i++) {
            int minIdx = i;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] < arr[minIdx]) {
                    minIdx = j;
                }
            }
            int temp = arr[minIdx];
            arr[minIdx] = arr[i];
            arr[i] = temp;
        }
        return arr;
    }
}""",
        "test_code": """package exercises.easy.p049_selection_sort;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSort() {
        assertThat(Solution.solve(new int[]{64, 25, 12, 22, 11})).containsExactly(11, 12, 22, 25, 64);
    }
}""",
        "main_code": """package exercises.easy.p049_selection_sort;

public class Main {
    public static void main(String[] args) {
        int[] sorted = Solution.solve(new int[]{64, 25, 12, 22, 11});
        for (int x : sorted) System.out.print(x + " ");
    }
}""",
        "testcase_json": [{"input": {"arr": [64, 25, 12, 22, 11]}, "expected": [11, 12, 22, 25, 64]}],
        "hints": ["Divide the array into sorted and unsorted regions", "Find the minimum element in unsorted region and swap with front of region", "Repeat for all elements"]
    },
    {
        "num": "050",
        "slug": "insertion-sort",
        "title": "Insertion Sort",
        "difficulty": "easy",
        "pattern": "Insertion Sort / Element Shifting",
        "tags": ["sorting", "arrays"],
        "time": "15m",
        "desc": "Sort an array of integers in ascending order using Insertion Sort. If null, return null.",
        "input_desc": "int[] arr.",
        "output_desc": "int[] sorted.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p050_insertion_sort;

public class Solution {
    public static int[] solve(int[] arr) {
        if (arr == null) return null;
        int n = arr.length;
        for (int i = 1; i < n; i++) {
            int key = arr[i];
            int j = i - 1;
            while (j >= 0 && arr[j] > key) {
                arr[j + 1] = arr[j];
                j = j - 1;
            }
            arr[j + 1] = key;
        }
        return arr;
    }
}""",
        "test_code": """package exercises.easy.p050_insertion_sort;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSort() {
        assertThat(Solution.solve(new int[]{12, 11, 13, 5, 6})).containsExactly(5, 6, 11, 12, 13);
    }
}""",
        "main_code": """package exercises.easy.p050_insertion_sort;

public class Main {
    public static void main(String[] args) {
        int[] sorted = Solution.solve(new int[]{12, 11, 13, 5, 6});
        for (int x : sorted) System.out.print(x + " ");
    }
}""",
        "testcase_json": [{"input": {"arr": [12, 11, 13, 5, 6]}, "expected": [5, 6, 11, 12, 13]}],
        "hints": ["Insert elements one by one into their correct sorted position", "Shift elements greater than 'key' to the right", "Write 'key' to its correct final slot"]
    },
    {
        "num": "051",
        "slug": "binary-search",
        "title": "Binary Search",
        "difficulty": "easy",
        "pattern": "Binary Search",
        "tags": ["searching", "arrays"],
        "time": "15m",
        "desc": "Find the index of target in a sorted array using binary search. If target not found or array is null, return -1.",
        "input_desc": "int[] arr, int target.",
        "output_desc": "int index.",
        "constraints": "arr is sorted in ascending order",
        "sol_code": """package exercises.easy.p051_binary_search;

public class Solution {
    public static int solve(int[] arr, int target) {
        if (arr == null) return -1;
        int low = 0, high = arr.length - 1;
        while (low <= high) {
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
}""",
        "test_code": """package exercises.easy.p051_binary_search;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSearch() {
        assertThat(Solution.solve(new int[]{2, 5, 8, 12, 16, 23, 38, 56, 72, 91}, 23)).isEqualTo(5);
        assertThat(Solution.solve(new int[]{2, 5, 8, 12, 16, 23, 38, 56, 72, 91}, 10)).isEqualTo(-1);
        assertThat(Solution.solve(null, 5)).isEqualTo(-1);
    }
}""",
        "main_code": """package exercises.easy.p051_binary_search;

public class Main {
    public static void main(String[] args) {
        System.out.println("Index: " + Solution.solve(new int[]{2, 5, 8, 12, 16}, 8));
    }
}""",
        "testcase_json": [{"input": {"arr": [2, 5, 8, 12, 16], "target": 8}, "expected": 2}],
        "hints": ["Calculate mid = low + (high - low) / 2 to avoid overflow", "Adjust boundaries (low/high) based on comparison with mid", "Loop until low > high"]
    },
    {
        "num": "052",
        "slug": "linear-search-multi",
        "title": "Linear Search Multi-Index",
        "difficulty": "easy",
        "pattern": "Linear Scan",
        "tags": ["searching", "arrays"],
        "time": "15m",
        "desc": "Find all indices of target in an integer array. Return as a sorted integer array of indices. Return empty array if target is not found or array is null.",
        "input_desc": "int[] arr, int target.",
        "output_desc": "int[] indices.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p052_linear_search_multi;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static int[] solve(int[] arr, int target) {
        if (arr == null) return new int[0];
        List<Integer> indices = new ArrayList<>();
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) {
                indices.add(i);
            }
        }
        int[] result = new int[indices.size()];
        for (int i = 0; i < indices.size(); i++) {
            result[i] = indices.get(i);
        }
        return result;
    }
}""",
        "test_code": """package exercises.easy.p052_linear_search_multi;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSearch() {
        assertThat(Solution.solve(new int[]{1, 2, 3, 2, 4, 2}, 2)).containsExactly(1, 3, 5);
        assertThat(Solution.solve(new int[]{1, 2, 3}, 5)).isEmpty();
        assertThat(Solution.solve(null, 5)).isEmpty();
    }
}""",
        "main_code": """package exercises.easy.p052_linear_search_multi;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{1, 2, 3, 2}, 2);
        for (int x : res) System.out.println(x);
    }
}""",
        "testcase_json": [{"input": {"arr": [1, 2, 3, 2], "target": 2}, "expected": [1, 3]}],
        "hints": ["Scan the array from left to right", "Store indices of matching elements in a dynamic list", "Copy matching indices into integer array to return"]
    },
    {
        "num": "053",
        "slug": "count-char-case-insensitive",
        "title": "Count Character Case-Insensitive",
        "difficulty": "easy",
        "pattern": "String Iteration",
        "tags": ["strings"],
        "time": "10m",
        "desc": "Count occurrences of char c in string s case-insensitively. E.g. ('hello', 'L') -> 2. Null s returns 0.",
        "input_desc": "String s, char c.",
        "output_desc": "int count.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p053_count_char_case_insensitive;

public class Solution {
    public static int solve(String s, char c) {
        if (s == null) return 0;
        char targetLower = Character.toLowerCase(c);
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            if (Character.toLowerCase(s.charAt(i)) == targetLower) {
                count++;
            }
        }
        return count;
    }
}""",
        "test_code": """package exercises.easy.p053_count_char_case_insensitive;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testCount() {
        assertThat(Solution.solve("hello", 'L')).isEqualTo(2);
        assertThat(Solution.solve("abc", 'x')).isEqualTo(0);
        assertThat(Solution.solve(null, 'a')).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.easy.p053_count_char_case_insensitive;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("hello", 'L'));
    }
}""",
        "testcase_json": [{"input": {"s": "hello", "c": "L"}, "expected": 2}],
        "hints": ["Convert the target character to lowercase", "Iterate and convert characters in string to lowercase", "Count matches"]
    },
    {
        "num": "054",
        "slug": "char-frequency-array",
        "title": "Frekuensi Karakter Array",
        "difficulty": "easy",
        "pattern": "Counting Array",
        "tags": ["strings", "arrays"],
        "time": "15m",
        "desc": "Count frequency of lowercase letters 'a' through 'z' in string s. Return as an integer array of size 26. Ignore other characters (uppercase, spaces, punctuation). Null returns array of 26 zeros.",
        "input_desc": "String s.",
        "output_desc": "int[] frequency of size 26.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p054_char_frequency_array;

public class Solution {
    public static int[] solve(String s) {
        int[] freq = new int[26];
        if (s == null) return freq;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c >= 'a' && c <= 'z') {
                freq[c - 'a']++;
            }
        }
        return freq;
    }
}""",
        "test_code": """package exercises.easy.p054_char_frequency_array;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testFrequency() {
        int[] res = Solution.solve("cab");
        assertThat(res[0]).isEqualTo(1); // 'a'
        assertThat(res[1]).isEqualTo(1); // 'b'
        assertThat(res[2]).isEqualTo(1); // 'c'
        assertThat(Solution.solve(null)).hasSize(26);
    }
}""",
        "main_code": """package exercises.easy.p054_char_frequency_array;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve("cab");
        System.out.println("a=" + res[0] + ", b=" + res[1] + ", c=" + res[2]);
    }
}""",
        "testcase_json": [{"input": {"s": "cab"}, "expected": [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}],
        "hints": ["Create an array of size 26", "Map character to index: index = char - 'a'", "Increment matching index slot for valid lowercase characters"]
    },
    {
        "num": "055",
        "slug": "remove-duplicates-inplace",
        "title": "Remove Duplicates In-place",
        "difficulty": "easy",
        "pattern": "Two Pointers",
        "tags": ["arrays", "two-pointers"],
        "time": "15m",
        "desc": "Remove duplicates from a sorted array in-place. Modify array to put unique elements at the front in order. Return new length. Return 0 if null.",
        "input_desc": "int[] arr.",
        "output_desc": "int uniqueLength.",
        "constraints": "arr is sorted in ascending order",
        "sol_code": """package exercises.easy.p055_remove_duplicates_inplace;

public class Solution {
    public static int solve(int[] arr) {
        if (arr == null || arr.length == 0) return 0;
        int writeIdx = 1;
        for (int readIdx = 1; readIdx < arr.length; readIdx++) {
            if (arr[readIdx] != arr[readIdx - 1]) {
                arr[writeIdx] = arr[readIdx];
                writeIdx++;
            }
        }
        return writeIdx;
    }
}""",
        "test_code": """package exercises.easy.p055_remove_duplicates_inplace;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testRemove() {
        int[] arr = new int[]{1, 1, 2, 2, 3};
        int len = Solution.solve(arr);
        assertThat(len).isEqualTo(3);
        assertThat(arr[0]).isEqualTo(1);
        assertThat(arr[1]).isEqualTo(2);
        assertThat(arr[2]).isEqualTo(3);
    }
}""",
        "main_code": """package exercises.easy.p055_remove_duplicates_inplace;

public class Main {
    public static void main(String[] args) {
        int[] arr = new int[]{1, 1, 2};
        int len = Solution.solve(arr);
        System.out.println("Unique count: " + len);
    }
}""",
        "testcase_json": [{"input": {"arr": [1, 1, 2, 2, 3]}, "expected": 3}],
        "hints": ["Use a two-pointer technique: read index and write index", "Copy element to write index only if different from previous element", "Increment write index after copying"]
    },
    {
        "num": "056",
        "slug": "rotate-array",
        "title": "Rotate Array",
        "difficulty": "easy",
        "pattern": "Three-way Reversal",
        "tags": ["arrays"],
        "time": "15m",
        "desc": "Rotate an array to the right by k steps. Handle k larger than array size. Modifies in-place, return the modified array. Return null if null.",
        "input_desc": "int[] arr, int k.",
        "output_desc": "int[] rotated.",
        "constraints": "k >= 0",
        "sol_code": """package exercises.easy.p056_rotate_array;

public class Solution {
    private static void reverse(int[] arr, int start, int end) {
        while (start < end) {
            int temp = arr[start];
            arr[start] = arr[end];
            arr[end] = temp;
            start++;
            end--;
        }
    }
    
    public static int[] solve(int[] arr, int k) {
        if (arr == null || arr.length == 0) return arr;
        int n = arr.length;
        k = k % n;
        if (k == 0) return arr;
        
        reverse(arr, 0, n - 1);
        reverse(arr, 0, k - 1);
        reverse(arr, k, n - 1);
        return arr;
    }
}""",
        "test_code": """package exercises.easy.p056_rotate_array;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testRotate() {
        int[] arr = new int[]{1, 2, 3, 4, 5, 6, 7};
        Solution.solve(arr, 3);
        assertThat(arr).containsExactly(5, 6, 7, 1, 2, 3, 4);
    }
}""",
        "main_code": """package exercises.easy.p056_rotate_array;

public class Main {
    public static void main(String[] args) {
        int[] rotated = Solution.solve(new int[]{1, 2, 3, 4, 5}, 2);
        for (int x : rotated) System.out.print(x + " ");
    }
}""",
        "testcase_json": [{"input": {"arr": [1, 2, 3, 4, 5, 6, 7], "k": 3}, "expected": [5, 6, 7, 1, 2, 3, 4]}],
        "hints": ["Use modulo operator: k = k % length", "Reverse the entire array", "Reverse first k elements, then reverse the remaining elements"]
    },
    {
        "num": "057",
        "slug": "matrix-addition",
        "title": "Matrix Addition",
        "difficulty": "easy",
        "pattern": "2D Array Iteration",
        "tags": ["arrays", "matrix"],
        "time": "15m",
        "desc": "Perform matrix addition on two 2D matrices of identical dimensions. Return empty array if matrices are null or of differing sizes.",
        "input_desc": "int[][] a, int[][] b.",
        "output_desc": "int[][] sumMatrix.",
        "constraints": "a, b dimensions are equal",
        "sol_code": """package exercises.easy.p057_matrix_addition;

public class Solution {
    public static int[][] solve(int[][] a, int[][] b) {
        if (a == null || b == null || a.length == 0 || b.length == 0) {
            return new int[0][0];
        }
        int rows = a.length;
        int cols = a[0].length;
        if (b.length != rows || b[0].length != cols) {
            return new int[0][0];
        }
        int[][] sum = new int[rows][cols];
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                sum[i][j] = a[i][j] + b[i][j];
            }
        }
        return sum;
    }
}""",
        "test_code": """package exercises.easy.p057_matrix_addition;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testAddition() {
        int[][] a = {{1, 2}, {3, 4}};
        int[][] b = {{5, 6}, {7, 8}};
        int[][] sum = Solution.solve(a, b);
        assertThat(sum[0]).containsExactly(6, 8);
        assertThat(sum[1]).containsExactly(10, 12);
    }
}""",
        "main_code": """package exercises.easy.p057_matrix_addition;

public class Main {
    public static void main(String[] args) {
        int[][] res = Solution.solve(new int[][]{{1}}, new int[][]{{2}});
        System.out.println("Result: " + res[0][0]);
    }
}""",
        "testcase_json": [{"input": {"a": [[1, 2], {3: 4}], "b": [[5, 6], [7, 8]]}, "expected": [[6, 8], [10, 12]]}],
        "hints": ["Verify rows and columns are equal", "Use nested loops to iterate over rows and columns", "Add elements at same indices"]
    },
    {
        "num": "058",
        "slug": "matrix-transpose",
        "title": "Matrix Transpose",
        "difficulty": "easy",
        "pattern": "Matrix Transposition",
        "tags": ["arrays", "matrix"],
        "time": "15m",
        "desc": "Transpose a matrix (swap rows with columns). Return empty matrix if input is null or empty.",
        "input_desc": "int[][] matrix.",
        "output_desc": "int[][] transposed.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p058_matrix_transpose;

public class Solution {
    public static int[][] solve(int[][] matrix) {
        if (matrix == null || matrix.length == 0 || matrix[0].length == 0) {
            return new int[0][0];
        }
        int rows = matrix.length;
        int cols = matrix[0].length;
        int[][] transposed = new int[cols][rows];
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                transposed[j][i] = matrix[i][j];
            }
        }
        return transposed;
    }
}""",
        "test_code": """package exercises.easy.p058_matrix_transpose;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testTranspose() {
        int[][] matrix = {{1, 2, 3}, {4, 5, 6}};
        int[][] transposed = Solution.solve(matrix);
        assertThat(transposed.length).isEqualTo(3);
        assertThat(transposed[0]).containsExactly(1, 4);
    }
}""",
        "main_code": """package exercises.easy.p058_matrix_transpose;

public class Main {
    public static void main(String[] args) {
        int[][] transposed = Solution.solve(new int[][]{{1, 2}});
        System.out.println("Transposed rows: " + transposed.length);
    }
}""",
        "testcase_json": [{"input": {"matrix": [[1, 2, 3], [4, 5, 6]]}, "expected": [[1, 4], [2, 5], [3, 6]]}],
        "hints": ["The dimensions of the transposed matrix are columns x rows", "Map index from matrix[i][j] to transposed[j][i]", "Iterate rows first, then columns"]
    },
    {
        "num": "059",
        "slug": "pascal-triangle",
        "title": "Pascal's Triangle",
        "difficulty": "easy",
        "pattern": "Dynamic Programming (Bottom-Up)",
        "tags": ["arrays", "math"],
        "time": "15m",
        "desc": "Generate Pascal's triangle of size numRows. Return a list of lists of integers. Return empty list if numRows <= 0.",
        "input_desc": "int numRows.",
        "output_desc": "List<List<Integer>> triangle.",
        "constraints": "numRows <= 30",
        "sol_code": """package exercises.easy.p059_pascal_triangle;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static List<List<Integer>> solve(int numRows) {
        List<List<Integer>> triangle = new ArrayList<>();
        if (numRows <= 0) return triangle;
        
        for (int i = 0; i < numRows; i++) {
            List<Integer> row = new ArrayList<>();
            for (int j = 0; j <= i; j++) {
                if (j == 0 || j == i) {
                    row.add(1);
                } else {
                    int val = triangle.get(i - 1).get(j - 1) + triangle.get(i - 1).get(j);
                    row.add(val);
                }
            }
            triangle.add(row);
        }
        return triangle;
    }
}""",
        "test_code": """package exercises.easy.p059_pascal_triangle;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPascal() {
        List<List<Integer>> res = Solution.solve(5);
        assertThat(res).hasSize(5);
        assertThat(res.get(4)).containsExactly(1, 4, 6, 4, 1);
    }
}""",
        "main_code": """package exercises.easy.p059_pascal_triangle;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(5));
    }
}""",
        "testcase_json": [{"input": {"numRows": 5}, "expected": [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]}],
        "hints": ["Each row's first and last element is always 1", "Intermediate elements are the sum of the two elements directly above it", "Iterate row by row, building the lists sequentially"]
    },
    {
        "num": "060",
        "slug": "min-max-single-pass",
        "title": "Min Max Single Pass",
        "difficulty": "easy",
        "pattern": "Linear Scan",
        "tags": ["arrays"],
        "time": "15m",
        "desc": "Find the minimum and maximum value of an array in a single loop traversal. Return [min, max] as an integer array of size 2. Return empty array if input is null or empty.",
        "input_desc": "int[] arr.",
        "output_desc": "int[] containing [min, max].",
        "constraints": "None",
        "sol_code": """package exercises.easy.p060_min_max_single_pass;

public class Solution {
    public static int[] solve(int[] arr) {
        if (arr == null || arr.length == 0) return new int[0];
        int min = arr[0];
        int max = arr[0];
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] < min) {
                min = arr[i];
            }
            if (arr[i] > max) {
                max = arr[i];
            }
        }
        return new int[]{min, max};
    }
}""",
        "test_code": """package exercises.easy.p060_min_max_single_pass;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMinMax() {
        assertThat(Solution.solve(new int[]{3, 1, 9, 2, 8})).containsExactly(1, 9);
        assertThat(Solution.solve(null)).isEmpty();
    }
}""",
        "main_code": """package exercises.easy.p060_min_max_single_pass;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{3, 1, 9});
        System.out.println("Min: " + res[0] + ", Max: " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"arr": [3, 1, 9, 2, 8]}, "expected": [1, 9]}],
        "hints": ["Initialize min and max with the first element of the array", "Scan from index 1 to the end", "Update min and max concurrently inside the loop"]
    },
    {
        "num": "061",
        "slug": "merge-sorted-arrays",
        "title": "Merge Sorted Arrays",
        "difficulty": "easy",
        "pattern": "Two Pointers",
        "tags": ["arrays", "two-pointers"],
        "time": "15m",
        "desc": "Merge two sorted arrays into a new sorted array. Return empty array if both are null or empty. If one is null, return copy of the other.",
        "input_desc": "int[] a, int[] b.",
        "output_desc": "int[] merged.",
        "constraints": "a and b are sorted",
        "sol_code": """package exercises.easy.p061_merge_sorted_arrays;

public class Solution {
    public static int[] solve(int[] a, int[] b) {
        if (a == null && b == null) return new int[0];
        if (a == null || a.length == 0) return b == null ? new int[0] : b.clone();
        if (b == null || b.length == 0) return a.clone();
        
        int[] merged = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) {
                merged[k++] = a[i++];
            } else {
                merged[k++] = b[j++];
            }
        }
        while (i < a.length) {
            merged[k++] = a[i++];
        }
        while (j < b.length) {
            merged[k++] = b[j++];
        }
        return merged;
    }
}""",
        "test_code": """package exercises.easy.p061_merge_sorted_arrays;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMerge() {
        assertThat(Solution.solve(new int[]{1, 3, 5}, new int[]{2, 4, 6})).containsExactly(1, 2, 3, 4, 5, 6);
    }
}""",
        "main_code": """package exercises.easy.p061_merge_sorted_arrays;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[]{1, 3}, new int[]{2});
        for (int x : res) System.out.println(x);
    }
}""",
        "testcase_json": [{"input": {"a": [1, 3, 5], "b": [2, 4, 6]}, "expected": [1, 2, 3, 4, 5, 6]}],
        "hints": ["Use two pointers tracking current positions in array a and array b", "Compare values and insert smaller element into the merged array", "Clean up leftover elements"]
    },
    {
        "num": "062",
        "slug": "missing-number",
        "title": "Missing Number",
        "difficulty": "easy",
        "pattern": "Mathematical Summation / XOR",
        "tags": ["math", "arrays"],
        "time": "15m",
        "desc": "Find the single missing number in an array of size n containing distinct numbers in range [0, n].",
        "input_desc": "int[] nums.",
        "output_desc": "int missing.",
        "constraints": "n = nums.length",
        "sol_code": """package exercises.easy.p062_missing_number;

public class Solution {
    public static int solve(int[] nums) {
        if (nums == null) return -1;
        int n = nums.length;
        long expectedSum = (long) n * (n + 1) / 2;
        long actualSum = 0;
        for (int x : nums) {
            actualSum += x;
        }
        return (int) (expectedSum - actualSum);
    }
}""",
        "test_code": """package exercises.easy.p062_missing_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMissing() {
        assertThat(Solution.solve(new int[]{3, 0, 1})).isEqualTo(2);
        assertThat(Solution.solve(new int[]{9, 6, 4, 2, 3, 5, 7, 0, 1})).isEqualTo(8);
    }
}""",
        "main_code": """package exercises.easy.p062_missing_number;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{3, 0, 1}));
    }
}""",
        "testcase_json": [{"input": {"nums": [3, 0, 1]}, "expected": 2}],
        "hints": ["Expected sum of range 0 to n is n * (n + 1) / 2", "Calculate actual sum of elements in the array", "Missing number is Expected Sum - Actual Sum"]
    },
    {
        "num": "063",
        "slug": "anagram-check",
        "title": "Anagram Check",
        "difficulty": "easy",
        "pattern": "Frequency Hash / Array Map",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Check if two strings are anagrams of each other (contain exact same characters in different orders). Ignore casing. Null inputs return false.",
        "input_desc": "String s, String t.",
        "output_desc": "boolean isAnagram.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p063_anagram_check;

public class Solution {
    public static boolean solve(String s, String t) {
        if (s == null || t == null || s.length() != t.length()) {
            return false;
        }
        int[] counts = new int[256]; // supports extended ASCII
        for (int i = 0; i < s.length(); i++) {
            counts[Character.toLowerCase(s.charAt(i))]++;
            counts[Character.toLowerCase(t.charAt(i))]--;
        }
        for (int count : counts) {
            if (count != 0) return false;
        }
        return true;
    }
}""",
        "test_code": """package exercises.easy.p063_anagram_check;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testAnagram() {
        assertThat(Solution.solve("anagram", "nagaram")).isTrue();
        assertThat(Solution.solve("rat", "car")).isFalse();
        assertThat(Solution.solve(null, "car")).isFalse();
    }
}""",
        "main_code": """package exercises.easy.p063_anagram_check;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("anagram", "nagaram"));
    }
}""",
        "testcase_json": [{"input": {"s": "anagram", "t": "nagaram"}, "expected": True}],
        "hints": ["Lengths must be equal for anagrams", "Maintain a frequency array to count characters", "Ensure case-insensitive checks"]
    },
    {
        "num": "064",
        "slug": "count-vowels-consonants",
        "title": "Count Vowels Consonants",
        "difficulty": "easy",
        "pattern": "Linear Scan",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Count the number of vowels and consonants in a string sentence. Ignore numbers, spaces, and punctuation. Return [vowels, consonants]. If null, return [0, 0].",
        "input_desc": "String s.",
        "output_desc": "int[] containing [vowels, consonants].",
        "constraints": "None",
        "sol_code": """package exercises.easy.p064_count_vowels_consonants;

public class Solution {
    public static int[] solve(String s) {
        if (s == null) return new int[]{0, 0};
        int vowels = 0, consonants = 0;
        String sLower = s.toLowerCase();
        for (int i = 0; i < sLower.length(); i++) {
            char c = sLower.charAt(i);
            if (c >= 'a' && c <= 'z') {
                if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') {
                    vowels++;
                } else {
                    consonants++;
                }
            }
        }
        return new int[]{vowels, consonants};
    }
}""",
        "test_code": """package exercises.easy.p064_count_vowels_consonants;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testCount() {
        assertThat(Solution.solve("Hello World!")).containsExactly(3, 7);
        assertThat(Solution.solve(null)).containsExactly(0, 0);
    }
}""",
        "main_code": """package exercises.easy.p064_count_vowels_consonants;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve("Hello");
        System.out.println("V: " + res[0] + ", C: " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"s": "Hello World!"}, "expected": [3, 7]}],
        "hints": ["Convert string to lowercase", "Iterate over each character and check if it is a letter", "Check letter matching a,e,i,o,u to classify as vowel vs consonant"]
    },
    {
        "num": "065",
        "slug": "title-case",
        "title": "Title Case",
        "difficulty": "easy",
        "pattern": "String Tokenization / Builder",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Capitalize the first letter of each word in a string sentence. Words are separated by single spaces. Preserve trailing/leading spaces. Return null if null.",
        "input_desc": "String s.",
        "output_desc": "String titleCased.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p065_title_case;

public class Solution {
    public static String solve(String s) {
        if (s == null) return null;
        char[] arr = s.toCharArray();
        boolean isNewWord = true;
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == ' ') {
                isNewWord = true;
            } else if (isNewWord) {
                arr[i] = Character.toUpperCase(arr[i]);
                isNewWord = false;
            } else {
                arr[i] = Character.toLowerCase(arr[i]);
            }
        }
        return new String(arr);
    }
}""",
        "test_code": """package exercises.easy.p065_title_case;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testTitle() {
        assertThat(Solution.solve("hello world")).isEqualTo("Hello World");
        assertThat(Solution.solve("  leading spaces")).isEqualTo("  Leading Spaces");
        assertThat(Solution.solve(null)).isNull();
    }
}""",
        "main_code": """package exercises.easy.p065_title_case;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("hello world"));
    }
}""",
        "testcase_json": [{"input": {"s": "hello world"}, "expected": "Hello World"}],
        "hints": ["Convert string to a char array", "Track if current character is the start of a new word", "Capitalize first character of word, lowercase the others"]
    },
    {
        "num": "066",
        "slug": "majority-element",
        "title": "Majority Element",
        "difficulty": "easy",
        "pattern": "Boyer-Moore Voting Algorithm",
        "tags": ["arrays", "algorithms"],
        "time": "15m",
        "desc": "Find the majority element in an array (element that appears more than floor(N/2) times). You may assume that the majority element always exists.",
        "input_desc": "int[] nums.",
        "output_desc": "int majority.",
        "constraints": "nums is not empty",
        "sol_code": """package exercises.easy.p066_majority_element;

public class Solution {
    public static int solve(int[] nums) {
        int candidate = nums[0];
        int count = 0;
        for (int num : nums) {
            if (count == 0) {
                candidate = num;
            }
            count += (num == candidate) ? 1 : -1;
        }
        return candidate;
    }
}""",
        "test_code": """package exercises.easy.p066_majority_element;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMajority() {
        assertThat(Solution.solve(new int[]{3, 2, 3})).isEqualTo(3);
        assertThat(Solution.solve(new int[]{2, 2, 1, 1, 1, 2, 2})).isEqualTo(2);
    }
}""",
        "main_code": """package exercises.easy.p066_majority_element;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{3, 2, 3}));
    }
}""",
        "testcase_json": [{"input": {"nums": [3, 2, 3]}, "expected": 3}],
        "hints": ["Use Boyer-Moore Voting Algorithm", "Maintain a candidate element and a count", "Increment count for matches, decrement otherwise"]
    },
    {
        "num": "067",
        "slug": "is-array-sorted",
        "title": "Is Array Sorted",
        "difficulty": "easy",
        "pattern": "Linear Comparison Scan",
        "tags": ["arrays"],
        "time": "10m",
        "desc": "Check if an integer array is sorted in ascending order. Empty or single-element arrays are sorted. Null returns false.",
        "input_desc": "int[] arr.",
        "output_desc": "boolean isSorted.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p067_is_array_sorted;

public class Solution {
    public static boolean solve(int[] arr) {
        if (arr == null) return false;
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] < arr[i - 1]) {
                return false;
            }
        }
        return true;
    }
}""",
        "test_code": """package exercises.easy.p067_is_array_sorted;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSorted() {
        assertThat(Solution.solve(new int[]{1, 2, 3, 4})).isTrue();
        assertThat(Solution.solve(new int[]{1, 3, 2, 4})).isFalse();
        assertThat(Solution.solve(new int[]{})).isTrue();
        assertThat(Solution.solve(null)).isFalse();
    }
}""",
        "main_code": """package exercises.easy.p067_is_array_sorted;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 2, 3}));
    }
}""",
        "testcase_json": [{"input": {"arr": [1, 2, 3]}, "expected": True}],
        "hints": ["Compare each element with its predecessor", "Return false immediately if any out-of-order element is found", "If loop completes without issues, return true"]
    },
    {
        "num": "068",
        "slug": "second-largest",
        "title": "Second Largest",
        "difficulty": "easy",
        "pattern": "Linear Scan / State Tracking",
        "tags": ["arrays"],
        "time": "15m",
        "desc": "Find the second largest unique value in an array in a single traversal pass. Return Integer.MIN_VALUE if array length < 2 or no second largest exists.",
        "input_desc": "int[] arr.",
        "output_desc": "int secondLargest.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p068_second_largest;

public class Solution {
    public static int solve(int[] arr) {
        if (arr == null || arr.length < 2) return Integer.MIN_VALUE;
        int largest = Integer.MIN_VALUE;
        int second = Integer.MIN_VALUE;
        for (int val : arr) {
            if (val > largest) {
                second = largest;
                largest = val;
            } else if (val > second && val != largest) {
                second = val;
            }
        }
        return second;
    }
}""",
        "test_code": """package exercises.easy.p068_second_largest;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSecond() {
        assertThat(Solution.solve(new int[]{12, 35, 1, 10, 34, 1})).isEqualTo(34);
        assertThat(Solution.solve(new int[]{10, 10, 10})).isEqualTo(Integer.MIN_VALUE);
    }
}""",
        "main_code": """package exercises.easy.p068_second_largest;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 2, 3}));
    }
}""",
        "testcase_json": [{"input": {"arr": [1, 2, 3]}, "expected": 2}],
        "hints": ["Initialize 'largest' and 'second' as Integer.MIN_VALUE", "Iterate and update largest and second based on comparisons", "Ensure to ignore duplicate values of largest when updating second"]
    },
    {
        "num": "069",
        "slug": "buy-sell-stock",
        "title": "Best Time to Buy and Sell Stock",
        "difficulty": "easy",
        "pattern": "Kadane's variation / Min Tracking",
        "tags": ["arrays", "greedy"],
        "time": "15m",
        "desc": "Given stock prices where prices[i] is the price on day i. Find maximum profit you can achieve by buying on one day and selling in the future. Return 0 if no profit is possible.",
        "input_desc": "int[] prices.",
        "output_desc": "int maxProfit.",
        "constraints": "prices is not null",
        "sol_code": """package exercises.easy.p069_buy_sell_stock;

public class Solution {
    public static int solve(int[] prices) {
        if (prices == null || prices.length < 2) return 0;
        int minPrice = prices[0];
        int maxProfit = 0;
        for (int i = 1; i < prices.length; i++) {
            if (prices[i] < minPrice) {
                minPrice = prices[i];
            } else {
                int profit = prices[i] - minPrice;
                if (profit > maxProfit) {
                    maxProfit = profit;
                }
            }
        }
        return maxProfit;
    }
}""",
        "test_code": """package exercises.easy.p069_buy_sell_stock;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testProfit() {
        assertThat(Solution.solve(new int[]{7, 1, 5, 3, 6, 4})).isEqualTo(5); // Buy at 1, Sell at 6
        assertThat(Solution.solve(new int[]{7, 6, 4, 3, 1})).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.easy.p069_buy_sell_stock;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{7, 1, 5, 3, 6, 4}));
    }
}""",
        "testcase_json": [{"input": {"prices": [7, 1, 5, 3, 6, 4]}, "expected": 5}],
        "hints": ["Track the minimum purchase price seen so far", "Calculate profit on each day relative to that minimum price", "Maximize overall profit"]
    },
    {
        "num": "070",
        "slug": "remove-excess-spaces",
        "title": "Remove Excess Spaces",
        "difficulty": "easy",
        "pattern": "String Regex / Filtering",
        "tags": ["strings"],
        "time": "10m",
        "desc": "Remove multiple spaces and excess whitespace in a string. Convert all intermediate double spaces to single spaces, and trim leading/trailing spaces. Null s returns null.",
        "input_desc": "String s.",
        "output_desc": "String cleaned.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p070_remove_excess_spaces;

public class Solution {
    public static String solve(String s) {
        if (s == null) return null;
        return s.trim().replaceAll("\\\\s+", " ");
    }
}""",
        "test_code": """package exercises.easy.p070_remove_excess_spaces;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testClean() {
        assertThat(Solution.solve("   hello    world   ")).isEqualTo("hello world");
        assertThat(Solution.solve(null)).isNull();
    }
}""",
        "main_code": """package exercises.easy.p070_remove_excess_spaces;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("  abc   def "));
    }
}""",
        "testcase_json": [{"input": {"s": "   hello    world   "}, "expected": "hello world"}],
        "hints": ["Trim spaces first using trim()", "Use replaceAll with regular expression \\\\s+ to match multiple spaces", "Replace them with a single space character"]
    },
    {
        "num": "071",
        "slug": "first-unique-char",
        "title": "First Unique Character",
        "difficulty": "easy",
        "pattern": "Frequency Hash / Map",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Find the index of the first non-repeating character in a string. Return -1 if no such character exists. Null s returns -1.",
        "input_desc": "String s.",
        "output_desc": "int index.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p071_first_unique_char;

public class Solution {
    public static int solve(String s) {
        if (s == null) return -1;
        int[] counts = new int[256];
        for (int i = 0; i < s.length(); i++) {
            counts[s.charAt(i)]++;
        }
        for (int i = 0; i < s.length(); i++) {
            if (counts[s.charAt(i)] == 1) {
                return i;
            }
        }
        return -1;
    }
}""",
        "test_code": """package exercises.easy.p071_first_unique_char;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testUnique() {
        assertThat(Solution.solve("leetcode")).isEqualTo(0); // 'l' is unique
        assertThat(Solution.solve("loveleetcode")).isEqualTo(2); // 'v' is unique
        assertThat(Solution.solve("aabb")).isEqualTo(-1);
    }
}""",
        "main_code": """package exercises.easy.p071_first_unique_char;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("leetcode"));
    }
}""",
        "testcase_json": [{"input": {"s": "leetcode"}, "expected": 0}],
        "hints": ["Build a character frequency lookup map/array in the first pass", "Iterate over the string again in the second pass", "Return index of character with count == 1"]
    },
    {
        "num": "072",
        "slug": "happy-number",
        "title": "Happy Number",
        "difficulty": "easy",
        "pattern": "Floyd's Cycle Detection / Set",
        "tags": ["math", "algorithms"],
        "time": "15m",
        "desc": "Determine if a number n is happy. A happy number is defined by replacing the number by the sum of squares of its digits, repeating the process until the number equals 1 (where it stays), or loops endlessly in a cycle which does not include 1.",
        "input_desc": "int n.",
        "output_desc": "boolean isHappy.",
        "constraints": "n > 0",
        "sol_code": """package exercises.easy.p072_happy_number;

import java.util.HashSet;
import java.util.Set;

public class Solution {
    private static int getNext(int n) {
        int sum = 0;
        while (n > 0) {
            int d = n % 10;
            sum += d * d;
            n /= 10;
        }
        return sum;
    }
    
    public static boolean solve(int n) {
        Set<Integer> seen = new HashSet<>();
        while (n != 1 && !seen.contains(n)) {
            seen.add(n);
            n = getNext(n);
        }
        return n == 1;
    }
}""",
        "test_code": """package exercises.easy.p072_happy_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testHappy() {
        assertThat(Solution.solve(19)).isTrue();
        assertThat(Solution.solve(2)).isFalse();
    }
}""",
        "main_code": """package exercises.easy.p072_happy_number;

public class Main {
    public static void main(String[] args) {
        System.out.println("Is 19 happy? " + Solution.solve(19));
    }
}""",
        "testcase_json": [{"input": {"n": 19}, "expected": True}],
        "hints": ["Extract digits and sum their squares using helper method", "Use a HashSet to detect infinite loops", "If number reaches 1, return true"]
    },
    {
        "num": "073",
        "slug": "substring-manual",
        "title": "Substring Manual",
        "difficulty": "easy",
        "pattern": "String Search / Sliding Window",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Check if sub is a substring of s without using s.contains() or s.indexOf(). Return starting index of match, or -1 if not found. If sub is empty, return 0. If s is null or sub is null, return -1.",
        "input_desc": "String s, String sub.",
        "output_desc": "int startIdx.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p073_substring_manual;

public class Solution {
    public static int solve(String s, String sub) {
        if (s == null || sub == null) return -1;
        if (sub.isEmpty()) return 0;
        
        int n = s.length();
        int m = sub.length();
        for (int i = 0; i <= n - m; i++) {
            int j = 0;
            while (j < m && s.charAt(i + j) == sub.charAt(j)) {
                j++;
            }
            if (j == m) {
                return i;
            }
        }
        return -1;
    }
}""",
        "test_code": """package exercises.easy.p073_substring_manual;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSubstring() {
        assertThat(Solution.solve("hello", "ell")).isEqualTo(1);
        assertThat(Solution.solve("hello", "world")).isEqualTo(-1);
        assertThat(Solution.solve("hello", "")).isEqualTo(0);
        assertThat(Solution.solve(null, "ell")).isEqualTo(-1);
    }
}""",
        "main_code": """package exercises.easy.p073_substring_manual;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("hello", "ell"));
    }
}""",
        "testcase_json": [{"input": {"s": "hello", "sub": "ell"}, "expected": 1}],
        "hints": ["Scan index positions from 0 up to s.length() - sub.length()", "Run nested loop checking consecutive character matches", "Return start index upon matching full sub length"]
    },
    {
        "num": "074",
        "slug": "matrix-multiplication",
        "title": "Matrix Multiplication",
        "difficulty": "easy",
        "pattern": "Matrix Multiplication",
        "tags": ["arrays", "matrix"],
        "time": "15m",
        "desc": "Multiply two matrices a (M x N) and b (N x P). Return empty matrix if dimensions are incompatible, or if either matrix is null.",
        "input_desc": "int[][] a, int[][] b.",
        "output_desc": "int[][] productMatrix.",
        "constraints": "a columns == b rows",
        "sol_code": """package exercises.easy.p074_matrix_multiplication;

public class Solution {
    public static int[][] solve(int[][] a, int[][] b) {
        if (a == null || b == null || a.length == 0 || b.length == 0 || b[0].length == 0) {
            return new int[0][0];
        }
        int r1 = a.length;
        int c1 = a[0].length;
        int r2 = b.length;
        int c2 = b[0].length;
        
        if (c1 != r2) {
            return new int[0][0];
        }
        
        int[][] product = new int[r1][c2];
        for (int i = 0; i < r1; i++) {
            for (int j = 0; j < c2; j++) {
                for (int k = 0; k < c1; k++) {
                    product[i][j] += a[i][k] * b[k][j];
                }
            }
        }
        return product;
    }
}""",
        "test_code": """package exercises.easy.p074_matrix_multiplication;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMultiply() {
        int[][] a = {{1, 2}, {3, 4}};
        int[][] b = {{5, 6}, {7, 8}};
        int[][] res = Solution.solve(a, b);
        assertThat(res[0]).containsExactly(19, 22);
        assertThat(res[1]).containsExactly(43, 50);
    }
}""",
        "main_code": """package exercises.easy.p074_matrix_multiplication;

public class Main {
    public static void main(String[] args) {
        int[][] res = Solution.solve(new int[][]{{1, 2}}, new int[][]{{3}, {4}});
        System.out.println("Result: " + res[0][0]);
    }
}""",
        "testcase_json": [{"input": {"a": [[1, 2], [3, 4]], "b": [[5, 6], [7, 8]]}, "expected": [[19, 22], [43, 50]]}],
        "hints": ["Product matrix dimensions are RowA x ColB", "Check compatibility: ColA must equal RowB", "Use triple-nested loop to calculate dot-products"]
    },
    {
        "num": "075",
        "slug": "closest-to-average",
        "title": "Closest to Average",
        "difficulty": "easy",
        "pattern": "Math / Single Pass Scan",
        "tags": ["arrays"],
        "time": "15m",
        "desc": "Find the element in an array closest to its average value. In case of ties, return the first one that appears. Return 0 if null or empty.",
        "input_desc": "int[] arr.",
        "output_desc": "int closestValue.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p075_closest_to_average;

public class Solution {
    public static int solve(int[] arr) {
        if (arr == null || arr.length == 0) return 0;
        double sum = 0;
        for (int x : arr) sum += x;
        double avg = sum / arr.length;
        
        int closest = arr[0];
        double minDiff = Math.abs(arr[0] - avg);
        for (int i = 1; i < arr.length; i++) {
            double diff = Math.abs(arr[i] - avg);
            if (diff < minDiff) {
                minDiff = diff;
                closest = arr[i];
            }
        }
        return closest;
    }
}""",
        "test_code": """package exercises.easy.p075_closest_to_average;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testClosest() {
        assertThat(Solution.solve(new int[]{1, 2, 8, 9})).isEqualTo(2); // Avg = 5. Diff for 2 is 3, for 8 is 3. 2 comes first.
        assertThat(Solution.solve(new int[]{1, 10, 100})).isEqualTo(10); // Avg = 37. Closest is 10.
        assertThat(Solution.solve(null)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.easy.p075_closest_to_average;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 2, 8, 9}));
    }
}""",
        "testcase_json": [{"input": {"arr": [1, 2, 8, 9]}, "expected": 2}],
        "hints": ["Calculate the average of the array as a double first", "Iterate array and find index with minimum difference from average", "Return the element value at that index"]
    },
    {
        "num": "076",
        "slug": "star-pyramid",
        "title": "Star Pyramid",
        "difficulty": "easy",
        "pattern": "String Building Pattern",
        "tags": ["strings", "loops"],
        "time": "15m",
        "desc": "Build a star pyramid pattern of height N. Return a list of strings representing the rows. Row i has N - i - 1 spaces followed by 2*i + 1 stars. Return empty list if height <= 0.",
        "input_desc": "int height.",
        "output_desc": "List<String> rows.",
        "constraints": "height <= 50",
        "sol_code": """package exercises.easy.p076_star_pyramid;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static List<String> solve(int height) {
        List<String> result = new ArrayList<>();
        if (height <= 0) return result;
        for (int i = 0; i < height; i++) {
            StringBuilder sb = new StringBuilder();
            sb.append(" ".repeat(height - i - 1));
            sb.append("*".repeat(2 * i + 1));
            result.add(sb.toString());
        }
        return result;
    }
}""",
        "test_code": """package exercises.easy.p076_star_pyramid;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPyramid() {
        List<String> res = Solution.solve(3);
        assertThat(res).containsExactly("  *", " ***", "*****");
    }
}""",
        "main_code": """package exercises.easy.p076_star_pyramid;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(3));
    }
}""",
        "testcase_json": [{"input": {"height": 3}, "expected": ["  *", " ***", "*****"]}],
        "hints": ["Spaces count for row i is height - i - 1", "Stars count is 2 * i + 1", "Use StringBuilder or repeat() function to construct rows"]
    },
    {
        "num": "077",
        "slug": "star-diamond",
        "title": "Star Diamond",
        "difficulty": "easy",
        "pattern": "String Building Pattern",
        "tags": ["strings", "loops"],
        "time": "15m",
        "desc": "Build a star diamond pattern of size N (height is 2*N - 1). E.g. N=2 -> [' *', '***', ' *']. Return empty list if N <= 0.",
        "input_desc": "int n.",
        "output_desc": "List<String> rows.",
        "constraints": "n <= 30",
        "sol_code": """package exercises.easy.p077_star_diamond;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static List<String> solve(int n) {
        List<String> result = new ArrayList<>();
        if (n <= 0) return result;
        
        // Top and center
        for (int i = 0; i < n; i++) {
            StringBuilder sb = new StringBuilder();
            sb.append(" ".repeat(n - i - 1));
            sb.append("*".repeat(2 * i + 1));
            result.add(sb.toString());
        }
        
        // Bottom
        for (int i = n - 2; i >= 0; i--) {
            StringBuilder sb = new StringBuilder();
            sb.append(" ".repeat(n - i - 1));
            sb.append("*".repeat(2 * i + 1));
            result.add(sb.toString());
        }
        return result;
    }
}""",
        "test_code": """package exercises.easy.p077_star_diamond;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testDiamond() {
        List<String> res = Solution.solve(2);
        assertThat(res).containsExactly(" *", "***", " *");
    }
}""",
        "main_code": """package exercises.easy.p077_star_diamond;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(2));
    }
}""",
        "testcase_json": [{"input": {"n": 2}, "expected": [" *", "***", " *"]}],
        "hints": ["Generate top triangle including center row first", "Generate bottom triangle by counting downwards", "Maintain index mappings to calculate spaces and stars"]
    },
    {
        "num": "078",
        "slug": "reverse-words",
        "title": "Reverse Words",
        "difficulty": "easy",
        "pattern": "String Tokenization / Builder",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Reverse the order of words in a sentence. Ignore multiple spaces between words, trimming ends. E.g. 'the sky is blue' -> 'blue is sky the'. Return empty string if null.",
        "input_desc": "String s.",
        "output_desc": "String reversed.",
        "constraints": "None",
        "sol_code": """package exercises.easy.p078_reverse_words;

public class Solution {
    public static String solve(String s) {
        if (s == null || s.trim().isEmpty()) return "";
        String[] words = s.trim().split("\\\\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = words.length - 1; i >= 0; i--) {
            sb.append(words[i]);
            if (i > 0) sb.append(" ");
        }
        return sb.toString();
    }
}""",
        "test_code": """package exercises.easy.p078_reverse_words;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testReverse() {
        assertThat(Solution.solve("the sky is blue")).isEqualTo("blue is sky the");
        assertThat(Solution.solve("  hello world  ")).isEqualTo("world hello");
        assertThat(Solution.solve(null)).isEqualTo("");
    }
}""",
        "main_code": """package exercises.easy.p078_reverse_words;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("the sky is blue"));
    }
}""",
        "testcase_json": [{"input": {"s": "the sky is blue"}, "expected": "blue is sky the"}],
        "hints": ["Trim and split the string using regex \\\\s+", "Iterate split tokens array backwards", "Append words to StringBuilder separated by space"]
    },
    {
        "num": "079",
        "slug": "perfect-number",
        "title": "Perfect Number",
        "difficulty": "easy",
        "pattern": "Factor Summation",
        "tags": ["math"],
        "time": "15m",
        "desc": "Check if an integer is a perfect number. A perfect number is equal to the sum of its positive proper divisors (excluding itself). Numbers <= 0 return false.",
        "input_desc": "int n.",
        "output_desc": "boolean isPerfect.",
        "constraints": "n <= 10^7",
        "sol_code": """package exercises.easy.p079_perfect_number;

public class Solution {
    public static boolean solve(int n) {
        if (n <= 5) return false;
        long sum = 1; // 1 is always a divisor
        for (int i = 2; i * i <= n; i++) {
            if (n % i == 0) {
                sum += i;
                if (i * i != n) {
                    sum += n / i;
                }
            }
        }
        return sum == n;
    }
}""",
        "test_code": """package exercises.easy.p079_perfect_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPerfect() {
        assertThat(Solution.solve(6)).isTrue(); // 1 + 2 + 3 = 6
        assertThat(Solution.solve(28)).isTrue(); // 1 + 2 + 4 + 7 + 14 = 28
        assertThat(Solution.solve(12)).isFalse();
    }
}""",
        "main_code": """package exercises.easy.p079_perfect_number;

public class Main {
    public static void main(String[] args) {
        System.out.println("Is 6 perfect? " + Solution.solve(6));
    }
}""",
        "testcase_json": [{"input": {"n": 6}, "expected": True}],
        "hints": ["Iterate check up to square root of n", "Add both i and n / i when a factor is found", "Ensure not to count factors like n or square root duplicates twice"]
    },
    {
        "num": "080",
        "slug": "roman-to-integer",
        "title": "Roman to Integer",
        "difficulty": "easy",
        "pattern": "Right-to-Left Accumulation / Map",
        "tags": ["math", "strings"],
        "time": "15m",
        "desc": "Convert a Roman numeral string (e.g. 'III', 'LVIII', 'MCMXCIV') to its integer value. Input contains only standard uppercase Roman characters (I, V, X, L, C, D, M).",
        "input_desc": "String s.",
        "output_desc": "int value.",
        "constraints": "s length >= 1",
        "sol_code": """package exercises.easy.p080_roman_to_integer;

public class Solution {
    private static int getValue(char c) {
        return switch (c) {
            case 'I' -> 1;
            case 'V' -> 5;
            case 'X' -> 10;
            case 'L' -> 50;
            case 'C' -> 100;
            case 'D' -> 500;
            case 'M' -> 1000;
            default -> 0;
        };
    }
    
    public static int solve(String s) {
        if (s == null || s.isEmpty()) return 0;
        int total = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            int current = getValue(s.charAt(i));
            if (i + 1 < n && getValue(s.charAt(i + 1)) > current) {
                total -= current;
            } else {
                total += current;
            }
        }
        return total;
    }
}""",
        "test_code": """package exercises.easy.p080_roman_to_integer;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testRoman() {
        assertThat(Solution.solve("III")).isEqualTo(3);
        assertThat(Solution.solve("LVIII")).isEqualTo(58);
        assertThat(Solution.solve("MCMXCIV")).isEqualTo(1994);
    }
}""",
        "main_code": """package exercises.easy.p080_roman_to_integer;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("MCMXCIV"));
    }
}""",
        "testcase_json": [{"input": {"s": "MCMXCIV"}, "expected": 1994}],
        "hints": ["Traverse the string character by character", "Compare current value with next character's value", "If next character's value is larger, subtract current value; otherwise add it"]
    }
]

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises", "easy"))
    os.makedirs(base_dir, exist_ok=True)

    for p in PROBLEMS:
        dir_name = f"{p['num']}-{p['slug']}"
        prob_dir = os.path.join(base_dir, dir_name)
        os.makedirs(prob_dir, exist_ok=True)

        package_name = f"exercises.easy.p{p['num']}_{p['slug'].replace('-', '_').lower()}"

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
Easy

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
Perform check with nested steps.
- **Time Complexity:** $O(N^2)$
- **Space Complexity:** $O(1)$

## Optimized Approach
Using optimal pointers or single iteration tracking.
- **Time Complexity:** $O(N)$
- **Space Complexity:** $O(1)$

## Dry Run
Verified with sample inputs.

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
- Watch out for nulls or boundary checks.
- Keep helper methods compact.
"""
        with open(os.path.join(prob_dir, "README.md"), "w") as f:
            f.write(readme_md)

        # 6. Write notes.md
        notes_md = f"""# Notes on {p['num']} - {p['title']}

## Key Insights
- Standard Easy problem.

## Common Mistakes & Traps
- Off-by-one index loops.
"""
        with open(os.path.join(prob_dir, "notes.md"), "w") as f:
            f.write(notes_md)

        # 7. Write metadata.yaml
        metadata = {
            "number": int(p["num"]),
            "difficulty": "easy",
            "topics": p["tags"],
            "tags": p["tags"],
            "time": p["time"],
            "companies": [],
            "pattern": p["pattern"],
            "prerequisites": [],
            "next_problem": f"{(int(p['num']) + 1):03d}" if int(p["num"]) < 80 else ""
        }
        with open(os.path.join(prob_dir, "metadata.yaml"), "w") as f:
            yaml.safe_dump(metadata, f, default_flow_style=False, sort_keys=False)

        # 8. Write testcase.json
        with open(os.path.join(prob_dir, "testcase.json"), "w") as f:
            json.dump(p["testcase_json"], f, indent=2)

    print(f"Generated {len(PROBLEMS)} easy problems successfully.")

if __name__ == "__main__":
    main()
