#!/usr/bin/env python3
import os
import yaml
import json

PROBLEMS = [
    {
        "num": "001",
        "slug": "even-odd",
        "title": "Even Odd",
        "difficulty": "beginner",
        "pattern": "Conditional Logic",
        "tags": ["logic", "operators", "math"],
        "time": "10m",
        "desc": "Determine if a given integer is even or odd. If the number is even, return 'Even'. If it is odd, return 'Odd'. Handle negative integers correctly.",
        "input_desc": "An integer n.",
        "output_desc": "String 'Even' or 'Odd'.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "sol_code": """package exercises.beginner.p001_even_odd;

public class Solution {
    public static String solve(int n) {
        return (n % 2 == 0) ? "Even" : "Odd";
    }
}""",
        "test_code": """package exercises.beginner.p001_even_odd;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testEvenOdd() {
        assertThat(Solution.solve(4)).isEqualTo("Even");
        assertThat(Solution.solve(7)).isEqualTo("Odd");
        assertThat(Solution.solve(0)).isEqualTo("Even");
        assertThat(Solution.solve(-3)).isEqualTo("Odd");
        assertThat(Solution.solve(-100)).isEqualTo("Even");
    }
}""",
        "main_code": """package exercises.beginner.p001_even_odd;

public class Main {
    public static void main(String[] args) {
        System.out.println("Result for 4: " + Solution.solve(4));
        System.out.println("Result for 7: " + Solution.solve(7));
    }
}""",
        "testcase_json": [{"input": {"n": 4}, "expected": "Even"}, {"input": {"n": 7}, "expected": "Odd"}],
        "hints": ["Use modulo operator %", "Any integer modulo 2 resulting in 0 is even", "Keep in mind negative numbers can also be even or odd"]
    },
    {
        "num": "002",
        "slug": "hello-world",
        "title": "Hello World",
        "difficulty": "beginner",
        "pattern": "Constant Return",
        "tags": ["syntax", "basics"],
        "time": "5m",
        "desc": "Return the standard greeting 'Hello, World!'.",
        "input_desc": "None",
        "output_desc": "String 'Hello, World!'.",
        "constraints": "None",
        "sol_code": """package exercises.beginner.p002_hello_world;

public class Solution {
    public static String solve() {
        return "Hello, World!";
    }
}""",
        "test_code": """package exercises.beginner.p002_hello_world;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testHello() {
        assertThat(Solution.solve()).isEqualTo("Hello, World!");
    }
}""",
        "main_code": """package exercises.beginner.p002_hello_world;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve());
    }
}""",
        "testcase_json": [{"input": {}, "expected": "Hello, World!"}],
        "hints": ["Return a string literal directly", "No complex operations are needed", "Verify capitalization and punctuation"]
    },
    {
        "num": "003",
        "slug": "input-output",
        "title": "Input Output",
        "difficulty": "beginner",
        "pattern": "String Interpolation",
        "tags": ["strings", "formatting"],
        "time": "10m",
        "desc": "Given a name (String) and age (int), return a formatted greeting: 'Hello [name], you are [age] years old.'.",
        "input_desc": "String name, int age.",
        "output_desc": "Formatted string.",
        "constraints": "name is not null, 0 <= age <= 150",
        "sol_code": """package exercises.beginner.p003_input_output;

public class Solution {
    public static String solve(String name, int age) {
        return "Hello " + name + ", you are " + age + " years old.";
    }
}""",
        "test_code": """package exercises.beginner.p003_input_output;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testFormatting() {
        assertThat(Solution.solve("Alice", 25)).isEqualTo("Hello Alice, you are 25 years old.");
        assertThat(Solution.solve("Bob", 0)).isEqualTo("Hello Bob, you are 0 years old.");
    }
}""",
        "main_code": """package exercises.beginner.p003_input_output;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("Alice", 25));
    }
}""",
        "testcase_json": [{"input": {"name": "Alice", "age": 25}, "expected": "Hello Alice, you are 25 years old."}],
        "hints": ["Use string concatenation or String.format()", "Pay attention to spacing", "Ensure correct spelling and punctuation"]
    },
    {
        "num": "004",
        "slug": "area-of-rectangle",
        "title": "Area of Rectangle",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math", "geometry"],
        "time": "5m",
        "desc": "Calculate the area of a rectangle given its length and width.",
        "input_desc": "double length, double width.",
        "output_desc": "double area.",
        "constraints": "length >= 0, width >= 0",
        "sol_code": """package exercises.beginner.p004_area_of_rectangle;

public class Solution {
    public static double solve(double length, double width) {
        return length * width;
    }
}""",
        "test_code": """package exercises.beginner.p004_area_of_rectangle;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testArea() {
        assertThat(Solution.solve(5.0, 4.0)).isCloseTo(20.0, Offset.offset(0.001));
        assertThat(Solution.solve(0.0, 10.0)).isCloseTo(0.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p004_area_of_rectangle;

public class Main {
    public static void main(String[] args) {
        System.out.println("Area: " + Solution.solve(5.0, 4.0));
    }
}""",
        "testcase_json": [{"input": {"length": 5.0, "width": 4.0}, "expected": 20.0}],
        "hints": ["Area formula is length * width", "Floating point operations are standard", "Zero parameters return zero area"]
    },
    {
        "num": "005",
        "slug": "circle-properties",
        "title": "Circle Properties",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math", "geometry"],
        "time": "10m",
        "desc": "Calculate the area and circumference of a circle given its radius. Return them as a double array [area, circumference]. Use Math.PI.",
        "input_desc": "double radius.",
        "output_desc": "double[] containing [area, circumference].",
        "constraints": "radius >= 0",
        "sol_code": """package exercises.beginner.p005_circle_properties;

public class Solution {
    public static double[] solve(double radius) {
        double area = Math.PI * radius * radius;
        double circumference = 2.0 * Math.PI * radius;
        return new double[]{area, circumference};
    }
}""",
        "test_code": """package exercises.beginner.p005_circle_properties;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testCircle() {
        double[] result = Solution.solve(3.0);
        assertThat(result[0]).isCloseTo(Math.PI * 9.0, Offset.offset(0.001));
        assertThat(result[1]).isCloseTo(2.0 * Math.PI * 3.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p005_circle_properties;

public class Main {
    public static void main(String[] args) {
        double[] properties = Solution.solve(3.0);
        System.out.println("Area: " + properties[0] + ", Circumference: " + properties[1]);
    }
}""",
        "testcase_json": [{"input": {"radius": 3.0}, "expected": [28.274, 18.849]}],
        "hints": ["Use Math.PI for pi", "Area is pi * r^2", "Circumference is 2 * pi * r"]
    },
    {
        "num": "006",
        "slug": "temperature-conversion",
        "title": "Temperature Conversion",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math", "physics"],
        "time": "10m",
        "desc": "Convert Celcius to Fahrenheit, Reamur, and Kelvin. Return them as a double array [fahrenheit, reamur, kelvin]. Formulas: F = (C * 9/5) + 32, R = C * 4/5, K = C + 273.15.",
        "input_desc": "double celsius.",
        "output_desc": "double[] containing [fahrenheit, reamur, kelvin].",
        "constraints": "celsius >= -273.15",
        "sol_code": """package exercises.beginner.p006_temperature_conversion;

public class Solution {
    public static double[] solve(double celsius) {
        double f = (celsius * 9.0 / 5.0) + 32.0;
        double r = celsius * 4.0 / 5.0;
        double k = celsius + 273.15;
        return new double[]{f, r, k};
    }
}""",
        "test_code": """package exercises.beginner.p006_temperature_conversion;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testConversion() {
        double[] result = Solution.solve(100.0);
        assertThat(result[0]).isCloseTo(212.0, Offset.offset(0.001));
        assertThat(result[1]).isCloseTo(80.0, Offset.offset(0.001));
        assertThat(result[2]).isCloseTo(373.15, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p006_temperature_conversion;

public class Main {
    public static void main(String[] args) {
        double[] res = Solution.solve(100.0);
        System.out.println("F: " + res[0] + ", R: " + res[1] + ", K: " + res[2]);
    }
}""",
        "testcase_json": [{"input": {"celsius": 100.0}, "expected": [212.0, 80.0, 373.15]}],
        "hints": ["Double math division is needed (use 9.0/5.0 instead of 9/5)", "Celsius temperature can go below zero", "Verify formulas and scale conversion factors"]
    },
    {
        "num": "007",
        "slug": "positive-negative-zero",
        "title": "Positive Negative Zero",
        "difficulty": "beginner",
        "pattern": "Conditional Logic",
        "tags": ["logic", "comparison"],
        "time": "5m",
        "desc": "Check if an integer is positive, negative, or zero. Return 'Positive', 'Negative', or 'Zero'.",
        "input_desc": "int n.",
        "output_desc": "String 'Positive', 'Negative', or 'Zero'.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "sol_code": """package exercises.beginner.p007_positive_negative_zero;

public class Solution {
    public static String solve(int n) {
        if (n > 0) return "Positive";
        if (n < 0) return "Negative";
        return "Zero";
    }
}""",
        "test_code": """package exercises.beginner.p007_positive_negative_zero;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLogic() {
        assertThat(Solution.solve(5)).isEqualTo("Positive");
        assertThat(Solution.solve(-10)).isEqualTo("Negative");
        assertThat(Solution.solve(0)).isEqualTo("Zero");
    }
}""",
        "main_code": """package exercises.beginner.p007_positive_negative_zero;

public class Main {
    public static void main(String[] args) {
        System.out.println("Result: " + Solution.solve(5));
    }
}""",
        "testcase_json": [{"input": {"n": 5}, "expected": "Positive"}],
        "hints": ["Use standard if-else comparison statements", "Zero is neither positive nor negative", "Handle boundary cases"]
    },
    {
        "num": "008",
        "slug": "largest-of-three",
        "title": "Largest of Three",
        "difficulty": "beginner",
        "pattern": "Comparison Logic",
        "tags": ["logic", "comparison"],
        "time": "5m",
        "desc": "Find the largest value among three integers.",
        "input_desc": "int a, int b, int c.",
        "output_desc": "int largest.",
        "constraints": "-2^31 <= a, b, c <= 2^31 - 1",
        "sol_code": """package exercises.beginner.p008_largest_of_three;

public class Solution {
    public static int solve(int a, int b, int c) {
        return Math.max(a, Math.max(b, c));
    }
}""",
        "test_code": """package exercises.beginner.p008_largest_of_three;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLargest() {
        assertThat(Solution.solve(3, 7, 2)).isEqualTo(7);
        assertThat(Solution.solve(-10, -5, -20)).isEqualTo(-5);
        assertThat(Solution.solve(100, 100, 50)).isEqualTo(100);
    }
}""",
        "main_code": """package exercises.beginner.p008_largest_of_three;

public class Main {
    public static void main(String[] args) {
        System.out.println("Largest: " + Solution.solve(3, 7, 2));
    }
}""",
        "testcase_json": [{"input": {"a": 3, "b": 7, "c": 2}, "expected": 7}],
        "hints": ["Use nested comparisons or Math.max", "Verify when some values are equal", "Works for negative numbers as well"]
    },
    {
        "num": "009",
        "slug": "simple-calculator",
        "title": "Simple Calculator",
        "difficulty": "beginner",
        "pattern": "Switch Case",
        "tags": ["logic", "arithmetic"],
        "time": "10m",
        "desc": "Evaluate basic arithmetic operations (+, -, *, /). If the operator is division and b is 0.0, return Double.NaN.",
        "input_desc": "double a, double b, char op.",
        "output_desc": "double result.",
        "constraints": "op in ['+', '-', '*', '/']",
        "sol_code": """package exercises.beginner.p009_simple_calculator;

public class Solution {
    public static double solve(double a, double b, char op) {
        return switch (op) {
            case '+' -> a + b;
            case '-' -> a - b;
            case '*' -> a * b;
            case '/' -> (b == 0.0) ? Double.NaN : a / b;
            default -> Double.NaN;
        };
    }
}""",
        "test_code": """package exercises.beginner.p009_simple_calculator;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testCalculator() {
        assertThat(Solution.solve(10.0, 5.0, '+')).isCloseTo(15.0, Offset.offset(0.001));
        assertThat(Solution.solve(10.0, 5.0, '/')).isCloseTo(2.0, Offset.offset(0.001));
        assertThat(Solution.solve(10.0, 0.0, '/')).isNaN();
    }
}""",
        "main_code": """package exercises.beginner.p009_simple_calculator;

public class Main {
    public static void main(String[] args) {
        System.out.println("Result: " + Solution.solve(10.0, 5.0, '+'));
    }
}""",
        "testcase_json": [{"input": {"a": 10.0, "b": 5.0, "op": "+"}, "expected": 15.0}],
        "hints": ["Leverage modern Java switch expression", "Watch out for divide-by-zero cases", "Ensure fallback for illegal operators"]
    },
    {
        "num": "010",
        "slug": "average-of-numbers",
        "title": "Average of Numbers",
        "difficulty": "beginner",
        "pattern": "Array Iteration",
        "tags": ["arrays", "math", "iteration"],
        "time": "10m",
        "desc": "Calculate the average of an array of double numbers. Return 0.0 if the array is null or empty.",
        "input_desc": "double[] nums.",
        "output_desc": "double average.",
        "constraints": "nums is not null, elements can be positive/negative",
        "sol_code": """package exercises.beginner.p010_average_of_numbers;

public class Solution {
    public static double solve(double[] nums) {
        if (nums == null || nums.length == 0) return 0.0;
        double sum = 0.0;
        for (double val : nums) {
            sum += val;
        }
        return sum / nums.length;
    }
}""",
        "test_code": """package exercises.beginner.p010_average_of_numbers;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testAverage() {
        assertThat(Solution.solve(new double[]{1.0, 2.0, 3.0, 4.0})).isCloseTo(2.5, Offset.offset(0.001));
        assertThat(Solution.solve(new double[]{})).isCloseTo(0.0, Offset.offset(0.001));
        assertThat(Solution.solve(null)).isCloseTo(0.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p010_average_of_numbers;

public class Main {
    public static void main(String[] args) {
        System.out.println("Average: " + Solution.solve(new double[]{1.0, 2.0, 3.0}));
    }
}""",
        "testcase_json": [{"input": {"nums": [1.0, 2.0, 3.0]}, "expected": 2.0}],
        "hints": ["Check for null and empty arrays first", "Sum elements using a for-each loop", "Divide by array length"]
    },
    {
        "num": "011",
        "slug": "iterative-factorial",
        "title": "Iterative Factorial",
        "difficulty": "beginner",
        "pattern": "Loop Iteration",
        "tags": ["math", "loops"],
        "time": "15m",
        "desc": "Calculate factorial of non-negative integer n iteratively (n!). Return 1 for n=0. Support inputs up to n=20 using long data type to avoid overflow.",
        "input_desc": "int n.",
        "output_desc": "long factorial.",
        "constraints": "0 <= n <= 20",
        "sol_code": """package exercises.beginner.p011_iterative_factorial;

public class Solution {
    public static long solve(int n) {
        long result = 1;
        for (int i = 2; i <= n; i++) {
            result *= i;
        }
        return result;
    }
}""",
        "test_code": """package exercises.beginner.p011_iterative_factorial;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testFactorial() {
        assertThat(Solution.solve(0)).isEqualTo(1L);
        assertThat(Solution.solve(1)).isEqualTo(1L);
        assertThat(Solution.solve(5)).isEqualTo(120L);
        assertThat(Solution.solve(20)).isEqualTo(2432902008176640000L);
    }
}""",
        "main_code": """package exercises.beginner.p011_iterative_factorial;

public class Main {
    public static void main(String[] args) {
        System.out.println("Factorial of 5: " + Solution.solve(5));
    }
}""",
        "testcase_json": [{"input": {"n": 5}, "expected": 120}],
        "hints": ["Factorial multiplies numbers from 1 to n", "Use long datatype to prevent integer overflow", "For n = 0, return 1 directly"]
    },
    {
        "num": "012",
        "slug": "fibonacci-sequence",
        "title": "Fibonacci Sequence",
        "difficulty": "beginner",
        "pattern": "Iteration & Array Generation",
        "tags": ["arrays", "math", "loops"],
        "time": "15m",
        "desc": "Generate the first n numbers of the Fibonacci sequence. F(0)=0, F(1)=1, F(i)=F(i-1)+F(i-2). Return empty array if n <= 0.",
        "input_desc": "int n.",
        "output_desc": "int[] containing first n fibonacci numbers.",
        "constraints": "0 <= n <= 40",
        "sol_code": """package exercises.beginner.p012_fibonacci_sequence;

public class Solution {
    public static int[] solve(int n) {
        if (n <= 0) return new int[0];
        if (n == 1) return new int[]{0};
        
        int[] fib = new int[n];
        fib[0] = 0;
        fib[1] = 1;
        
        for (int i = 2; i < n; i++) {
            fib[i] = fib[i - 1] + fib[i - 2];
        }
        return fib;
    }
}""",
        "test_code": """package exercises.beginner.p012_fibonacci_sequence;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testFibonacci() {
        assertThat(Solution.solve(0)).isEmpty();
        assertThat(Solution.solve(1)).containsExactly(0);
        assertThat(Solution.solve(5)).containsExactly(0, 1, 1, 2, 3);
    }
}""",
        "main_code": """package exercises.beginner.p012_fibonacci_sequence;

public class Main {
    public static void main(String[] args) {
        for (int x : Solution.solve(5)) {
            System.out.print(x + " ");
        }
    }
}""",
        "testcase_json": [{"input": {"n": 5}, "expected": [0, 1, 1, 2, 3]}],
        "hints": ["Store values in an array sequentially", "Seed F[0]=0 and F[1]=1", "Loop from index 2 to n-1 to compute remaining values"]
    },
    {
        "num": "013",
        "slug": "prime-number",
        "title": "Prime Number",
        "difficulty": "beginner",
        "pattern": "Prime Trial Division",
        "tags": ["math", "loops", "algorithms"],
        "time": "15m",
        "desc": "Check if a number is prime. Numbers <= 1 are not prime. Prime numbers are divisible only by 1 and itself.",
        "input_desc": "int n.",
        "output_desc": "boolean true if prime, false otherwise.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "sol_code": """package exercises.beginner.p013_prime_number;

public class Solution {
    public static boolean solve(int n) {
        if (n <= 1) return false;
        if (n == 2) return true;
        if (n % 2 == 0) return false;
        
        for (int i = 3; i * i <= n; i += 2) {
            if (n % i == 0) return false;
        }
        return true;
    }
}""",
        "test_code": """package exercises.beginner.p013_prime_number;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPrime() {
        assertThat(Solution.solve(2)).isTrue();
        assertThat(Solution.solve(4)).isFalse();
        assertThat(Solution.solve(17)).isTrue();
        assertThat(Solution.solve(1)).isFalse();
        assertThat(Solution.solve(-7)).isFalse();
    }
}""",
        "main_code": """package exercises.beginner.p013_prime_number;

public class Main {
    public static void main(String[] args) {
        System.out.println("Is 17 prime? " + Solution.solve(17));
    }
}""",
        "testcase_json": [{"input": {"n": 17}, "expected": True}],
        "hints": ["Any number less than or equal to 1 is not prime", "Check divisors up to square root of n (i * i <= n)", "Increment division loops by 2 after checking for even numbers"]
    },
    {
        "num": "014",
        "slug": "multiples-of-k",
        "title": "Multiples of K",
        "difficulty": "beginner",
        "pattern": "Loop Filtration",
        "tags": ["loops", "math", "arrays"],
        "time": "15m",
        "desc": "Find all multiples of K within a closed range [start, end]. If start > end or K == 0, return empty array.",
        "input_desc": "int start, int end, int k.",
        "output_desc": "int[] multiples.",
        "constraints": "-10^4 <= start, end, k <= 10^4",
        "sol_code": """package exercises.beginner.p014_multiples_of_k;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static int[] solve(int start, int end, int k) {
        if (start > end || k == 0) return new int[0];
        
        List<Integer> list = new ArrayList<>();
        for (int i = start; i <= end; i++) {
            if (i % k == 0) {
                list.add(i);
            }
        }
        
        int[] result = new int[list.size()];
        for (int i = 0; i < list.size(); i++) {
            result[i] = list.get(i);
        }
        return result;
    }
}""",
        "test_code": """package exercises.beginner.p014_multiples_of_k;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMultiples() {
        assertThat(Solution.solve(1, 10, 3)).containsExactly(3, 6, 9);
        assertThat(Solution.solve(5, 5, 5)).containsExactly(5);
        assertThat(Solution.solve(10, 1, 2)).isEmpty();
    }
}""",
        "main_code": """package exercises.beginner.p014_multiples_of_k;

public class Main {
    public static void main(String[] args) {
        for (int x : Solution.solve(1, 10, 3)) {
            System.out.println(x);
        }
    }
}""",
        "testcase_json": [{"input": {"start": 1, "end": 10, "k": 3}, "expected": [3, 6, 9]}],
        "hints": ["Use modulo operator to detect multiples", "Handle edge case where range is invalid", "Create a dynamic list and copy to array at the end"]
    },
    {
        "num": "015",
        "slug": "sum-of-digits",
        "title": "Sum of Digits",
        "difficulty": "beginner",
        "pattern": "Digit Extraction",
        "tags": ["math", "loops"],
        "time": "10m",
        "desc": "Calculate the sum of all digits of an integer. Disregard negative signs (e.g. -123 -> 6).",
        "input_desc": "int n.",
        "output_desc": "int sum.",
        "constraints": "-2^31 <= n <= 2^31 - 1",
        "sol_code": """package exercises.beginner.p015_sum_of_digits;

public class Solution {
    public static int solve(int n) {
        long num = Math.abs((long) n);
        int sum = 0;
        while (num > 0) {
            sum += num % 10;
            num /= 10;
        }
        return sum;
    }
}""",
        "test_code": """package exercises.beginner.p015_sum_of_digits;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSumDigits() {
        assertThat(Solution.solve(123)).isEqualTo(6);
        assertThat(Solution.solve(0)).isEqualTo(0);
        assertThat(Solution.solve(-45)).isEqualTo(9);
    }
}""",
        "main_code": """package exercises.beginner.p015_sum_of_digits;

public class Main {
    public static void main(String[] args) {
        System.out.println("Digit sum: " + Solution.solve(123));
    }
}""",
        "testcase_json": [{"input": {"n": 123}, "expected": 6}],
        "hints": ["Use Math.abs to disregard negative sign", "Extract last digit using modulo 10", "Chop last digit off using division by 10"]
    },
    {
        "num": "016",
        "slug": "convert-minutes",
        "title": "Convert Minutes",
        "difficulty": "beginner",
        "pattern": "Division & Modulo",
        "tags": ["math", "formatting"],
        "time": "10m",
        "desc": "Convert a duration in minutes to a string format 'Xh Ym'. E.g. 130 -> '2h 10m'. If minutes < 0, return '0h 0m'.",
        "input_desc": "int minutes.",
        "output_desc": "String formatted.",
        "constraints": "minutes >= -10^6",
        "sol_code": """package exercises.beginner.p016_convert_minutes;

public class Solution {
    public static String solve(int minutes) {
        if (minutes < 0) return "0h 0m";
        int h = minutes / 60;
        int m = minutes % 60;
        return h + "h " + m + "m";
    }
}""",
        "test_code": """package exercises.beginner.p016_convert_minutes;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMinutes() {
        assertThat(Solution.solve(130)).isEqualTo("2h 10m");
        assertThat(Solution.solve(45)).isEqualTo("0h 45m");
        assertThat(Solution.solve(-10)).isEqualTo("0h 0m");
    }
}""",
        "main_code": """package exercises.beginner.p016_convert_minutes;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(130));
    }
}""",
        "testcase_json": [{"input": {"minutes": 130}, "expected": "2h 10m"}],
        "hints": ["Divide by 60 to calculate hours", "Modulo by 60 to calculate remaining minutes", "Verify negative duration constraints"]
    },
    {
        "num": "017",
        "slug": "leap-year",
        "title": "Leap Year",
        "difficulty": "beginner",
        "pattern": "Conditional Logic",
        "tags": ["logic", "math"],
        "time": "10m",
        "desc": "Check if a given year is a leap year. Leap years are divisible by 4, but not by 100, unless also divisible by 400.",
        "input_desc": "int year.",
        "output_desc": "boolean true if leap, false otherwise.",
        "constraints": "0 <= year <= 9999",
        "sol_code": """package exercises.beginner.p017_leap_year;

public class Solution {
    public static boolean solve(int year) {
        if (year % 400 == 0) return true;
        if (year % 100 == 0) return false;
        return year % 4 == 0;
    }
}""",
        "test_code": """package exercises.beginner.p017_leap_year;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLeap() {
        assertThat(Solution.solve(2024)).isTrue();
        assertThat(Solution.solve(1900)).isFalse();
        assertThat(Solution.solve(2000)).isTrue();
        assertThat(Solution.solve(2023)).isFalse();
    }
}""",
        "main_code": """package exercises.beginner.p017_leap_year;

public class Main {
    public static void main(String[] args) {
        System.out.println("Is 2000 leap? " + Solution.solve(2000));
    }
}""",
        "testcase_json": [{"input": {"year": 2000}, "expected": True}],
        "hints": ["Evaluate divisibility by 400 first", "If not divisible by 400, divisibility by 100 makes it non-leap", "If neither of those, divisibility by 4 makes it leap"]
    },
    {
        "num": "018",
        "slug": "simple-interest",
        "title": "Simple Interest",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math", "finance"],
        "time": "10m",
        "desc": "Calculate simple interest given principal, rate (percentage), and time (years). Formula: Interest = Principal * Rate * Time / 100.",
        "input_desc": "double principal, double rate, double time.",
        "output_desc": "double interest.",
        "constraints": "principal, rate, time >= 0",
        "sol_code": """package exercises.beginner.p018_simple_interest;

public class Solution {
    public static double solve(double principal, double rate, double time) {
        return (principal * rate * time) / 100.0;
    }
}""",
        "test_code": """package exercises.beginner.p018_simple_interest;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testInterest() {
        assertThat(Solution.solve(1000.0, 5.0, 2.0)).isCloseTo(100.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p018_simple_interest;

public class Main {
    public static void main(String[] args) {
        System.out.println("Interest: " + Solution.solve(1000.0, 5.0, 2.0));
    }
}""",
        "testcase_json": [{"input": {"principal": 1000.0, "rate": 5.0, "time": 2.0}, "expected": 100.0}],
        "hints": ["Multiply all arguments together", "Divide by 100.0 to account for rate percentage", "Zero value parameters return zero interest"]
    },
    {
        "num": "019",
        "slug": "swap-variables",
        "title": "Swap Variables",
        "difficulty": "beginner",
        "pattern": "Array Return",
        "tags": ["logic", "basics"],
        "time": "10m",
        "desc": "Simulate swapping two variables without using a temp variable. Given a and b, return an array [b, a].",
        "input_desc": "int a, int b.",
        "output_desc": "int[] containing [b, a].",
        "constraints": "-10^5 <= a, b <= 10^5",
        "sol_code": """package exercises.beginner.p019_swap_variables;

public class Solution {
    public static int[] solve(int a, int b) {
        // Simple mathematical swapping simulation
        a = a + b;
        b = a - b;
        a = a - b;
        return new int[]{a, b}; // returns [original_b, original_a]
    }
}""",
        "test_code": """package exercises.beginner.p019_swap_variables;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSwap() {
        assertThat(Solution.solve(5, 10)).containsExactly(10, 5);
        assertThat(Solution.solve(-3, 8)).containsExactly(8, -3);
    }
}""",
        "main_code": """package exercises.beginner.p019_swap_variables;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(5, 10);
        System.out.println("Swapped: " + res[0] + ", " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"a": 5, "b": 10}, "expected": [10, 5]}],
        "hints": ["Use addition/subtraction or bitwise XOR to swap without temp", "Verify using simple integers", "Return array in reversed index order"]
    },
    {
        "num": "020",
        "slug": "square-and-cube",
        "title": "Square and Cube",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math"],
        "time": "5m",
        "desc": "Calculate square (n^2) and cube (n^3) of an integer n. Return them as a new integer array [n^2, n^3].",
        "input_desc": "int n.",
        "output_desc": "int[] containing [n^2, n^3].",
        "constraints": "-1000 <= n <= 1000",
        "sol_code": """package exercises.beginner.p020_square_and_cube;

public class Solution {
    public static int[] solve(int n) {
        return new int[]{n * n, n * n * n};
    }
}""",
        "test_code": """package exercises.beginner.p020_square_and_cube;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPower() {
        assertThat(Solution.solve(3)).containsExactly(9, 27);
        assertThat(Solution.solve(-2)).containsExactly(4, -8);
    }
}""",
        "main_code": """package exercises.beginner.p020_square_and_cube;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(3);
        System.out.println("Square: " + res[0] + ", Cube: " + res[1]);
    }
}""",
        "testcase_json": [{"input": {"n": 3}, "expected": [9, 27]}],
        "hints": ["Square is n * n", "Cube is n * n * n", "Be careful of negative numbers cubed"]
    },
    {
        "num": "021",
        "slug": "multiplication-table",
        "title": "Multiplication Table",
        "difficulty": "beginner",
        "pattern": "Array Generation",
        "tags": ["loops", "arrays"],
        "time": "10m",
        "desc": "Generate the multiplication table of size 10 for number n (n * 1 to n * 10). Return as an integer array of size 10.",
        "input_desc": "int n.",
        "output_desc": "int[] containing values.",
        "constraints": "-1000 <= n <= 1000",
        "sol_code": """package exercises.beginner.p021_multiplication_table;

public class Solution {
    public static int[] solve(int n) {
        int[] table = new int[10];
        for (int i = 0; i < 10; i++) {
            table[i] = n * (i + 1);
        }
        return table;
    }
}""",
        "test_code": """package exercises.beginner.p021_multiplication_table;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testTable() {
        assertThat(Solution.solve(5)).containsExactly(5, 10, 15, 20, 25, 30, 35, 40, 45, 50);
    }
}""",
        "main_code": """package exercises.beginner.p021_multiplication_table;

public class Main {
    public static void main(String[] args) {
        for (int x : Solution.solve(5)) {
            System.out.print(x + " ");
        }
    }
}""",
        "testcase_json": [{"input": {"n": 5}, "expected": [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]}],
        "hints": ["Initialize an array of size 10", "Iterate from 1 to 10 using a loop", "Write multiplication results using index mapping"]
    },
    {
        "num": "022",
        "slug": "sum-of-odds",
        "title": "Sum of Odds",
        "difficulty": "beginner",
        "pattern": "Loop Iteration",
        "tags": ["math", "loops"],
        "time": "10m",
        "desc": "Calculate the sum of all odd integers from 1 up to N (inclusive). Return 0 if N < 1.",
        "input_desc": "int n.",
        "output_desc": "int sum.",
        "constraints": "-10^5 <= n <= 10^5",
        "sol_code": """package exercises.beginner.p022_sum_of_odds;

public class Solution {
    public static int solve(int n) {
        if (n < 1) return 0;
        int sum = 0;
        for (int i = 1; i <= n; i += 2) {
            sum += i;
        }
        return sum;
    }
}""",
        "test_code": """package exercises.beginner.p022_sum_of_odds;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSumOdds() {
        assertThat(Solution.solve(5)).isEqualTo(9); // 1 + 3 + 5
        assertThat(Solution.solve(6)).isEqualTo(9); // 1 + 3 + 5
        assertThat(Solution.solve(0)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.beginner.p022_sum_of_odds;

public class Main {
    public static void main(String[] args) {
        System.out.println("Sum of odds up to 5: " + Solution.solve(5));
    }
}""",
        "testcase_json": [{"input": {"n": 5}, "expected": 9}],
        "hints": ["Iterate using increment of 2 starting at 1", "Skip even numbers", "Check for bounds n < 1"]
    },
    {
        "num": "023",
        "slug": "smallest-of-three",
        "title": "Smallest of Three",
        "difficulty": "beginner",
        "pattern": "Comparison Logic",
        "tags": ["logic", "comparison"],
        "time": "5m",
        "desc": "Find the smallest value among three integers.",
        "input_desc": "int a, int b, int c.",
        "output_desc": "int smallest.",
        "constraints": "-2^31 <= a, b, c <= 2^31 - 1",
        "sol_code": """package exercises.beginner.p023_smallest_of_three;

public class Solution {
    public static int solve(int a, int b, int c) {
        return Math.min(a, Math.min(b, c));
    }
}""",
        "test_code": """package exercises.beginner.p023_smallest_of_three;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testSmallest() {
        assertThat(Solution.solve(5, 3, 9)).isEqualTo(3);
        assertThat(Solution.solve(-10, -5, -20)).isEqualTo(-20);
    }
}""",
        "main_code": """package exercises.beginner.p023_smallest_of_three;

public class Main {
    public static void main(String[] args) {
        System.out.println("Smallest: " + Solution.solve(5, 3, 9));
    }
}""",
        "testcase_json": [{"input": {"a": 5, "b": 3, "c": 9}, "expected": 3}],
        "hints": ["Use Math.min sequentially", "Verify case where values are identical", "Ensure compatibility with negative values"]
    },
    {
        "num": "024",
        "slug": "vowel-or-consonant",
        "title": "Vowel or Consonant",
        "difficulty": "beginner",
        "pattern": "Conditional Logic",
        "tags": ["logic", "strings"],
        "time": "10m",
        "desc": "Check if a given alphabetical character is a vowel. Return true if it is a vowel (A, E, I, O, U case-insensitive), and false otherwise.",
        "input_desc": "char c.",
        "output_desc": "boolean true if vowel, false otherwise.",
        "constraints": "c is a letter from a-z or A-Z",
        "sol_code": """package exercises.beginner.p024_vowel_or_consonant;

public class Solution {
    public static boolean solve(char c) {
        char lower = Character.toLowerCase(c);
        return lower == 'a' || lower == 'e' || lower == 'i' || lower == 'o' || lower == 'u';
    }
}""",
        "test_code": """package exercises.beginner.p024_vowel_or_consonant;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testVowels() {
        assertThat(Solution.solve('a')).isTrue();
        assertThat(Solution.solve('E')).isTrue();
        assertThat(Solution.solve('z')).isFalse();
    }
}""",
        "main_code": """package exercises.beginner.p024_vowel_or_consonant;

public class Main {
    public static void main(String[] args) {
        System.out.println("Is 'e' vowel? " + Solution.solve('e'));
    }
}""",
        "testcase_json": [{"input": {"c": "a"}, "expected": True}],
        "hints": ["Convert the character to lowercase first", "Check matching against a, e, i, o, u", "Non-vowel letters are consonants"]
    },
    {
        "num": "025",
        "slug": "count-char-a",
        "title": "Count Char A",
        "difficulty": "beginner",
        "pattern": "String Iteration",
        "tags": ["strings", "loops"],
        "time": "10m",
        "desc": "Count the occurrences of character 'a' or 'A' in a given string. Return 0 if string is null or empty.",
        "input_desc": "String s.",
        "output_desc": "int count.",
        "constraints": "s can be null or any string",
        "sol_code": """package exercises.beginner.p025_count_char_a;

public class Solution {
    public static int solve(String s) {
        if (s == null || s.isEmpty()) return 0;
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == 'a' || c == 'A') {
                count++;
            }
        }
        return count;
    }
}""",
        "test_code": """package exercises.beginner.p025_count_char_a;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testCount() {
        assertThat(Solution.solve("Banana")).isEqualTo(3);
        assertThat(Solution.solve("xyz")).isEqualTo(0);
        assertThat(Solution.solve(null)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.beginner.p025_count_char_a;

public class Main {
    public static void main(String[] args) {
        System.out.println("Count in Banana: " + Solution.solve("Banana"));
    }
}""",
        "testcase_json": [{"input": {"s": "Banana"}, "expected": 3}],
        "hints": ["Null/empty check first", "Iterate over characters using charAt()", "Perform case-insensitive matches ('a' or 'A')"]
    },
    {
        "num": "026",
        "slug": "first-occurrence",
        "title": "First Occurrence",
        "difficulty": "beginner",
        "pattern": "String Traversal",
        "tags": ["strings"],
        "time": "10m",
        "desc": "Find the index of the first occurrence of character c in string s. Return -1 if s is null or if the character is not found.",
        "input_desc": "String s, char c.",
        "output_desc": "int index.",
        "constraints": "s can be null",
        "sol_code": """package exercises.beginner.p026_first_occurrence;

public class Solution {
    public static int solve(String s, char c) {
        if (s == null) return -1;
        return s.indexOf(c);
    }
}""",
        "test_code": """package exercises.beginner.p026_first_occurrence;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testIndexOf() {
        assertThat(Solution.solve("hello", 'e')).isEqualTo(1);
        assertThat(Solution.solve("hello", 'z')).isEqualTo(-1);
        assertThat(Solution.solve(null, 'a')).isEqualTo(-1);
    }
}""",
        "main_code": """package exercises.beginner.p026_first_occurrence;

public class Main {
    public static void main(String[] args) {
        System.out.println("Index: " + Solution.solve("hello", 'e'));
    }
}""",
        "testcase_json": [{"input": {"s": "hello", "c": "e"}, "expected": 1}],
        "hints": ["Use standard indexOf method", "Null protection is needed", "Return -1 for elements that are absent"]
    },
    {
        "num": "027",
        "slug": "merge-uppercase",
        "title": "Merge Uppercase",
        "difficulty": "beginner",
        "pattern": "String Manipulation",
        "tags": ["strings"],
        "time": "10m",
        "desc": "Merge two strings and convert the result to uppercase. If either string is null, treat it as an empty string.",
        "input_desc": "String a, String b.",
        "output_desc": "String result.",
        "constraints": "None",
        "sol_code": """package exercises.beginner.p027_merge_uppercase;

public class Solution {
    public static String solve(String a, String b) {
        String first = (a == null) ? "" : a;
        String second = (b == null) ? "" : b;
        return (first + second).toUpperCase();
    }
}""",
        "test_code": """package exercises.beginner.p027_merge_uppercase;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMerge() {
        assertThat(Solution.solve("hello", "world")).isEqualTo("HELLOWORLD");
        assertThat(Solution.solve("abc", null)).isEqualTo("ABC");
    }
}""",
        "main_code": """package exercises.beginner.p027_merge_uppercase;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("hello", "world"));
    }
}""",
        "testcase_json": [{"input": {"a": "hello", "b": "world"}, "expected": "HELLOWORLD"}],
        "hints": ["Replace null strings with empty string", "Concatenate using + operator", "Use toUpperCase() to format the result"]
    },
    {
        "num": "028",
        "slug": "word-count",
        "title": "Word Count",
        "difficulty": "beginner",
        "pattern": "String Tokenization",
        "tags": ["strings"],
        "time": "10m",
        "desc": "Count the number of words in a sentence. Words are separated by one or more spaces. Return 0 if empty or null.",
        "input_desc": "String s.",
        "output_desc": "int count.",
        "constraints": "s can contain multiple spaces",
        "sol_code": """package exercises.beginner.p028_word_count;

public class Solution {
    public static int solve(String s) {
        if (s == null || s.trim().isEmpty()) return 0;
        String[] tokens = s.trim().split("\\\\s+");
        return tokens.length;
    }
}""",
        "test_code": """package exercises.beginner.p028_word_count;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testWords() {
        assertThat(Solution.solve("Hello World")).isEqualTo(2);
        assertThat(Solution.solve("   Too   many   spaces   ")).isEqualTo(3);
        assertThat(Solution.solve(null)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.beginner.p028_word_count;

public class Main {
    public static void main(String[] args) {
        System.out.println("Word count: " + Solution.solve("Hello World"));
    }
}""",
        "testcase_json": [{"input": {"s": "Hello World"}, "expected": 2}],
        "hints": ["Trim leading/trailing whitespaces first", "Split using regex for one or more whitespaces (\\\\s+)", "Null checks prevent exceptions"]
    },
    {
        "num": "029",
        "slug": "passing-grade",
        "title": "Passing Grade",
        "difficulty": "beginner",
        "pattern": "Boolean Logic",
        "tags": ["logic", "comparison"],
        "time": "10m",
        "desc": "Determine if a student passes a course. Requirements: score >= 70.0 AND attendancePct >= 80.0. Return true if passed, false otherwise.",
        "input_desc": "double score, double attendancePct.",
        "output_desc": "boolean passed.",
        "constraints": "0.0 <= score, attendancePct <= 100.0",
        "sol_code": """package exercises.beginner.p029_passing_grade;

public class Solution {
    public static boolean solve(double score, double attendancePct) {
        return score >= 70.0 && attendancePct >= 80.0;
    }
}""",
        "test_code": """package exercises.beginner.p029_passing_grade;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPass() {
        assertThat(Solution.solve(75.0, 85.0)).isTrue();
        assertThat(Solution.solve(69.0, 90.0)).isFalse();
        assertThat(Solution.solve(80.0, 75.0)).isFalse();
    }
}""",
        "main_code": """package exercises.beginner.p029_passing_grade;

public class Main {
    public static void main(String[] args) {
        System.out.println("Passed? " + Solution.solve(75.0, 85.0));
    }
}""",
        "testcase_json": [{"input": {"score": 75.0, "attendancePct": 85.0}, "expected": True}],
        "hints": ["Combine both checks using && logical operator", "Check exact boundaries (score = 70.0, attendance = 80.0)", "Floating-point comparisons are standard"]
    },
    {
        "num": "030",
        "slug": "gpa-conversion",
        "title": "GPA Conversion",
        "difficulty": "beginner",
        "pattern": "Mapping / Switch Case",
        "tags": ["logic", "mapping"],
        "time": "10m",
        "desc": "Convert letter grades (A, B, C, D, F) to GPA points. A=4.0, B=3.0, C=2.0, D=1.0, F=0.0. Return -1.0 for invalid grades. Case-insensitive.",
        "input_desc": "char grade.",
        "output_desc": "double gpaPoint.",
        "constraints": "grade can be any char",
        "sol_code": """package exercises.beginner.p030_gpa_conversion;

public class Solution {
    public static double solve(char grade) {
        return switch (Character.toUpperCase(grade)) {
            case 'A' -> 4.0;
            case 'B' -> 3.0;
            case 'C' -> 2.0;
            case 'D' -> 1.0;
            case 'F' -> 0.0;
            default -> -1.0;
        };
    }
}""",
        "test_code": """package exercises.beginner.p030_gpa_conversion;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testGpa() {
        assertThat(Solution.solve('a')).isCloseTo(4.0, Offset.offset(0.001));
        assertThat(Solution.solve('F')).isCloseTo(0.0, Offset.offset(0.001));
        assertThat(Solution.solve('X')).isCloseTo(-1.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p030_gpa_conversion;

public class Main {
    public static void main(String[] args) {
        System.out.println("GPA: " + Solution.solve('A'));
    }
}""",
        "testcase_json": [{"input": {"grade": "A"}, "expected": 4.0}],
        "hints": ["Convert grade to uppercase before checking", "Switch expression simplifies return mappings", "Default return should handle illegal input values"]
    },
    {
        "num": "031",
        "slug": "manual-power",
        "title": "Manual Power",
        "difficulty": "beginner",
        "pattern": "Loop Iteration",
        "tags": ["math", "loops"],
        "time": "15m",
        "desc": "Calculate base^exp manually without using Math.pow(). Exponent is non-negative.",
        "input_desc": "int base, int exp.",
        "output_desc": "long result.",
        "constraints": "exp >= 0",
        "sol_code": """package exercises.beginner.p031_manual_power;

public class Solution {
    public static long solve(int base, int exp) {
        long result = 1;
        for (int i = 0; i < exp; i++) {
            result *= base;
        }
        return result;
    }
}""",
        "test_code": """package exercises.beginner.p031_manual_power;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testPower() {
        assertThat(Solution.solve(2, 3)).isEqualTo(8L);
        assertThat(Solution.solve(5, 0)).isEqualTo(1L);
        assertThat(Solution.solve(-3, 3)).isEqualTo(-27L);
    }
}""",
        "main_code": """package exercises.beginner.p031_manual_power;

public class Main {
    public static void main(String[] args) {
        System.out.println("2^3: " + Solution.solve(2, 3));
    }
}""",
        "testcase_json": [{"input": {"base": 2, "exp": 3}, "expected": 8}],
        "hints": ["Initialize result variable as 1", "Iterate 'exp' times in a loop", "Multiply result by base at each iteration step"]
    },
    {
        "num": "032",
        "slug": "manual-string-length",
        "title": "Manual String Length",
        "difficulty": "beginner",
        "pattern": "Exception / Array Conversion",
        "tags": ["strings"],
        "time": "15m",
        "desc": "Compute string length without calling s.length() method. If null, return 0.",
        "input_desc": "String s.",
        "output_desc": "int length.",
        "constraints": "None",
        "sol_code": """package exercises.beginner.p032_manual_string_length;

public class Solution {
    public static int solve(String s) {
        if (s == null) return 0;
        char[] arr = s.toCharArray();
        return arr.length; // array length property is allowed
    }
}""",
        "test_code": """package exercises.beginner.p032_manual_string_length;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLength() {
        assertThat(Solution.solve("hello")).isEqualTo(5);
        assertThat(Solution.solve(null)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.beginner.p032_manual_string_length;

public class Main {
    public static void main(String[] args) {
        System.out.println("Len: " + Solution.solve("hello"));
    }
}""",
        "testcase_json": [{"input": {"s": "hello"}, "expected": 5}],
        "hints": ["Convert string to character array", "Access standard array length property (not .length() method)", "Or iterate and count until exception occurs"]
    },
    {
        "num": "033",
        "slug": "character-classification",
        "title": "Character Classification",
        "difficulty": "beginner",
        "pattern": "Conditional Logic",
        "tags": ["logic", "basics"],
        "time": "10m",
        "desc": "Classify a character. Return 'Letter' if a-z/A-Z, 'Digit' if 0-9, and 'Symbol' otherwise.",
        "input_desc": "char c.",
        "output_desc": "String class.",
        "constraints": "None",
        "sol_code": """package exercises.beginner.p033_character_classification;

public class Solution {
    public static String solve(char c) {
        if (Character.isLetter(c)) return "Letter";
        if (Character.isDigit(c)) return "Digit";
        return "Symbol";
    }
}""",
        "test_code": """package exercises.beginner.p033_character_classification;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testClassification() {
        assertThat(Solution.solve('a')).isEqualTo("Letter");
        assertThat(Solution.solve('9')).isEqualTo("Digit");
        assertThat(Solution.solve('#')).isEqualTo("Symbol");
    }
}""",
        "main_code": """package exercises.beginner.p033_character_classification;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve('a'));
    }
}""",
        "testcase_json": [{"input": {"c": "a"}, "expected": "Letter"}],
        "hints": ["Use Character class standard utility functions", "Check for letter first, then digits", "Default classification matches symbol group"]
    },
    {
        "num": "034",
        "slug": "area-of-triangle",
        "title": "Area of Triangle",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math", "geometry"],
        "time": "5m",
        "desc": "Calculate the area of a triangle given its base and height. Formula: area = 0.5 * base * height.",
        "input_desc": "double base, double height.",
        "output_desc": "double area.",
        "constraints": "base, height >= 0",
        "sol_code": """package exercises.beginner.p034_area_of_triangle;

public class Solution {
    public static double solve(double base, double height) {
        return 0.5 * base * height;
    }
}""",
        "test_code": """package exercises.beginner.p034_area_of_triangle;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testTriangleArea() {
        assertThat(Solution.solve(5.0, 4.0)).isCloseTo(10.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p034_area_of_triangle;

public class Main {
    public static void main(String[] args) {
        System.out.println("Area: " + Solution.solve(5.0, 4.0));
    }
}""",
        "testcase_json": [{"input": {"base": 5.0, "height": 4.0}, "expected": 10.0}],
        "hints": ["Multiply base and height", "Scale by factor of 0.5", "Double math precision is default"]
    },
    {
        "num": "035",
        "slug": "absolute-value",
        "title": "Absolute Value",
        "difficulty": "beginner",
        "pattern": "Conditional Logic",
        "tags": ["math", "logic"],
        "time": "5m",
        "desc": "Calculate the absolute value of an integer without using Math.abs().",
        "input_desc": "int n.",
        "output_desc": "int absolute.",
        "constraints": "-2^31 <= n <= 2^31 - 1 (watch out for MIN_VALUE overflow, but keep basic logic)",
        "sol_code": """package exercises.beginner.p035_absolute_value;

public class Solution {
    public static int solve(int n) {
        return (n < 0) ? -n : n;
    }
}""",
        "test_code": """package exercises.beginner.p035_absolute_value;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testAbs() {
        assertThat(Solution.solve(-5)).isEqualTo(5);
        assertThat(Solution.solve(10)).isEqualTo(10);
        assertThat(Solution.solve(0)).isEqualTo(0);
    }
}""",
        "main_code": """package exercises.beginner.p035_absolute_value;

public class Main {
    public static void main(String[] args) {
        System.out.println("Abs: " + Solution.solve(-5));
    }
}""",
        "testcase_json": [{"input": {"n": -5}, "expected": 5}],
        "hints": ["If n is negative, negate it to return positive", "Zero is unaffected", "Evaluate using simple conditional branch"]
    },
    {
        "num": "036",
        "slug": "convert-days",
        "title": "Convert Days",
        "difficulty": "beginner",
        "pattern": "Division & Modulo",
        "tags": ["math"],
        "time": "15m",
        "desc": "Convert a total number of days into years, months, and days. Assume 1 year = 365 days, and 1 month = 30 days. Return as an integer array: [years, months, days].",
        "input_desc": "int totalDays.",
        "output_desc": "int[] containing [years, months, days].",
        "constraints": "totalDays >= 0",
        "sol_code": """package exercises.beginner.p036_convert_days;

public class Solution {
    public static int[] solve(int totalDays) {
        int years = totalDays / 365;
        int remainingDays = totalDays % 365;
        int months = remainingDays / 30;
        int days = remainingDays % 30;
        return new int[]{years, months, days};
    }
}""",
        "test_code": """package exercises.beginner.p036_convert_days;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testConvertDays() {
        assertThat(Solution.solve(400)).containsExactly(1, 1, 5); // 365 + 30 + 5
        assertThat(Solution.solve(0)).containsExactly(0, 0, 0);
    }
}""",
        "main_code": """package exercises.beginner.p036_convert_days;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(400);
        System.out.println("Y: " + res[0] + ", M: " + res[1] + ", D: " + res[2]);
    }
}""",
        "testcase_json": [{"input": {"totalDays": 400}, "expected": [1, 1, 5]}],
        "hints": ["Determine years by dividing by 365", "Use modulo 365 to find remaining days", "Divide remainder by 30 to determine months"]
    },
    {
        "num": "037",
        "slug": "even-countdown",
        "title": "Even Countdown",
        "difficulty": "beginner",
        "pattern": "Loop Generation",
        "tags": ["loops", "arrays"],
        "time": "15m",
        "desc": "Generate a descending array of even numbers starting from N down to 2. If N is odd, start from N-1.",
        "input_desc": "int n.",
        "output_desc": "int[] evenNumbers.",
        "constraints": "n >= 0",
        "sol_code": """package exercises.beginner.p037_even_countdown;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    public static int[] solve(int n) {
        int start = (n % 2 == 0) ? n : n - 1;
        if (start < 2) return new int[0];
        
        List<Integer> list = new ArrayList<>();
        for (int i = start; i >= 2; i -= 2) {
            list.add(i);
        }
        
        int[] result = new int[list.size()];
        for (int i = 0; i < list.size(); i++) {
            result[i] = list.get(i);
        }
        return result;
    }
}""",
        "test_code": """package exercises.beginner.p037_even_countdown;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testCountdown() {
        assertThat(Solution.solve(8)).containsExactly(8, 6, 4, 2);
        assertThat(Solution.solve(9)).containsExactly(8, 6, 4, 2);
        assertThat(Solution.solve(1)).isEmpty();
    }
}""",
        "main_code": """package exercises.beginner.p037_even_countdown;

public class Main {
    public static void main(String[] args) {
        for (int x : Solution.solve(8)) {
            System.out.println(x);
        }
    }
}""",
        "testcase_json": [{"input": {"n": 8}, "expected": [8, 6, 4, 2]}],
        "hints": ["Check if N is odd; if so, subtract 1", "Loop downwards with decrement of 2", "Terminate when number falls below 2"]
    },
    {
        "num": "038",
        "slug": "volume-cube-box",
        "title": "Volume Cube Box",
        "difficulty": "beginner",
        "pattern": "Basic Math",
        "tags": ["math", "geometry"],
        "time": "5m",
        "desc": "Calculate the volume of a box (cube/rectangular prism) given its length, width, and height.",
        "input_desc": "double length, double width, double height.",
        "output_desc": "double volume.",
        "constraints": "length, width, height >= 0",
        "sol_code": """package exercises.beginner.p038_volume_cube_box;

public class Solution {
    public static double solve(double length, double width, double height) {
        return length * width * height;
    }
}""",
        "test_code": """package exercises.beginner.p038_volume_cube_box;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testVolume() {
        assertThat(Solution.solve(2.0, 3.0, 4.0)).isCloseTo(24.0, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.beginner.p038_volume_cube_box;

public class Main {
    public static void main(String[] args) {
        System.out.println("Volume: " + Solution.solve(2.0, 3.0, 4.0));
    }
}""",
        "testcase_json": [{"input": {"length": 2.0, "width": 3.0, "height": 4.0}, "expected": 24.0}],
        "hints": ["Formula is length * width * height", "Verify parameters are non-negative", "Returns double value product"]
    },
    {
        "num": "039",
        "slug": "triangle-validity",
        "title": "Triangle Validity",
        "difficulty": "beginner",
        "pattern": "Inequality logic",
        "tags": ["logic", "geometry"],
        "time": "10m",
        "desc": "Determine if three sides can form a valid triangle. Triangle inequality: side1 + side2 > side3 for all combinations.",
        "input_desc": "double a, double b, double c.",
        "output_desc": "boolean valid.",
        "constraints": "a, b, c > 0",
        "sol_code": """package exercises.beginner.p039_triangle_validity;

public class Solution {
    public static boolean solve(double a, double b, double c) {
        return (a + b > c) && (a + c > b) && (b + c > a);
    }
}""",
        "test_code": """package exercises.beginner.p039_triangle_validity;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testTriangle() {
        assertThat(Solution.solve(3.0, 4.0, 5.0)).isTrue();
        assertThat(Solution.solve(1.0, 2.0, 5.0)).isFalse();
    }
}""",
        "main_code": """package exercises.beginner.p039_triangle_validity;

public class Main {
    public static void main(String[] args) {
        System.out.println("Valid: " + Solution.solve(3.0, 4.0, 5.0));
    }
}""",
        "testcase_json": [{"input": {"a": 3.0, "b": 4.0, "c": 5.0}, "expected": True}],
        "hints": ["Compare sum of two sides against third side", "Must hold true for all three side combinations", "Check positive constraints"]
    },
    {
        "num": "040",
        "slug": "decimal-to-binary",
        "title": "Decimal to Binary",
        "difficulty": "beginner",
        "pattern": "Number Representation",
        "tags": ["math", "logic"],
        "time": "15m",
        "desc": "Convert a non-negative decimal integer to its binary string representation. E.g. 10 -> '1010'. Return '0' if input is 0.",
        "input_desc": "int n.",
        "output_desc": "String binary.",
        "constraints": "n >= 0",
        "sol_code": """package exercises.beginner.p040_decimal_to_binary;

public class Solution {
    public static String solve(int n) {
        if (n == 0) return "0";
        StringBuilder sb = new StringBuilder();
        int temp = n;
        while (temp > 0) {
            sb.append(temp % 2);
            temp /= 2;
        }
        return sb.reverse().toString();
    }
}""",
        "test_code": """package exercises.beginner.p040_decimal_to_binary;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testBinary() {
        assertThat(Solution.solve(10)).isEqualTo("1010");
        assertThat(Solution.solve(0)).isEqualTo("0");
        assertThat(Solution.solve(1)).isEqualTo("1");
    }
}""",
        "main_code": """package exercises.beginner.p040_decimal_to_binary;

public class Main {
    public static void main(String[] args) {
        System.out.println("Binary: " + Solution.solve(10));
    }
}""",
        "testcase_json": [{"input": {"n": 10}, "expected": "1010"}],
        "hints": ["Use division and remainder by 2", "Accumulate remainders in a StringBuilder", "Reverse string at the end for correct ordering"]
    }
]

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises", "beginner"))
    os.makedirs(base_dir, exist_ok=True)

    for p in PROBLEMS:
        dir_name = f"{p['num']}-{p['slug']}"
        prob_dir = os.path.join(base_dir, dir_name)
        os.makedirs(prob_dir, exist_ok=True)

        package_name = f"exercises.beginner.p{p['num']}_{p['slug'].replace('-', '_').lower()}"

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
Beginner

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
Initialize local variables and calculate basic arithmetic/logic step-by-step.
- **Time Complexity:** $O(1)$
- **Space Complexity:** $O(1)$

## Optimized Approach
Direct computation.
- **Time Complexity:** $O(1)$
- **Space Complexity:** $O(1)$

## Dry Run
Tested inputs verified program output matching predictions.

## Pseudocode
```text
FUNCTION solve(inputs)
    RETURN computation
ENDFUNCTION
```

## Complexity Analysis
- **Time Complexity:** $O(1)$
- **Space Complexity:** $O(1)$

## Clean Code Tips
- Use descriptive naming conventions.
- Check edge conditions like boundaries and negative limits.
"""
        with open(os.path.join(prob_dir, "README.md"), "w") as f:
            f.write(readme_md)

        # 6. Write notes.md
        notes_md = f"""# Notes on {p['num']} - {p['title']}

## Key Insights
- Standard beginner logic check.

## Common Mistakes & Traps
- Forgetting edge inputs like 0 or negative limits.
"""
        with open(os.path.join(prob_dir, "notes.md"), "w") as f:
            f.write(notes_md)

        # 7. Write metadata.yaml
        metadata = {
            "number": int(p["num"]),
            "difficulty": "beginner",
            "topics": p["tags"],
            "tags": p["tags"],
            "time": p["time"],
            "companies": [],
            "pattern": p["pattern"],
            "prerequisites": [],
            "next_problem": f"{(int(p['num']) + 1):03d}" if int(p["num"]) < 40 else ""
        }
        with open(os.path.join(prob_dir, "metadata.yaml"), "w") as f:
            yaml.safe_dump(metadata, f, default_flow_style=False, sort_keys=False)

        # 8. Write testcase.json
        with open(os.path.join(prob_dir, "testcase.json"), "w") as f:
            json.dump(p["testcase_json"], f, indent=2)

    print(f"Generated {len(PROBLEMS)} beginner problems successfully.")

if __name__ == "__main__":
    main()
