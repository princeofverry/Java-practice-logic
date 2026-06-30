# Java 21 Developer & DSA Cheatsheet

This cheatsheet highlights modern Java 21 features and common API patterns essential for solving coding challenges and writing clean code.

---

## Modern Java 21 Features

### 1. Records
Records are immutable data carriers that automatically generate constructor, getters, `equals()`, `hashCode()`, and `toString()`. Highly useful for representing node tuples, coordinates, or state objects in DSA.
```java
// Definition
public record Point(int x, int y) {}

// Usage
Point p1 = new Point(10, 20);
System.out.println(p1.x()); // 10 (Accessors do not use get prefix)
```

### 2. Pattern Matching for `instanceof` and `switch`
Reduces boilerplate casting and enables clean conditional branches.
```java
// instanceof Pattern Matching
public void process(Object obj) {
    if (obj instanceof String s) {
        System.out.println("String of length: " + s.length());
    } else if (obj instanceof Point(int x, int y)) { // Record destructuring
        System.out.println("Point at: " + x + ", " + y);
    }
}

// Switch Pattern Matching
public String getTypeName(Object obj) {
    return switch (obj) {
        case Integer i -> "Integer: " + i;
        case String s  -> "String of length " + s.length();
        case Point p   -> "Point coordinate: " + p.x() + "," + p.y();
        case null      -> "Null reference";
        default        -> "Unknown type";
    };
}
```

### 3. Sequenced Collections
Java 21 introduces a unified contract for collections with a defined encounter order.
*   **Interfaces**: `SequencedCollection`, `SequencedSet`, `SequencedMap`.

```java
List<String> list = new ArrayList<>(List.of("A", "B", "C"));

// New methods
String first = list.getFirst(); // "A"
String last = list.getLast();   // "C"

list.addFirst("Z"); // ["Z", "A", "B", "C"]
list.addLast("Y");  // ["Z", "A", "B", "C", "Y"]

List<String> reversed = list.reversed(); // View of elements in reverse order
```

### 4. Text Blocks
Write multi-line strings without escaping newlines or quotes. Ideal for representing matrices, JSON payloads, or ASCII graphs.
```java
String grid = """
    . . * . .
    . * * * .
    . . * . .
    """;
```

---

## Essential DSA Operations

### String Operations
```java
String s = "Hello World";
char c = s.charAt(0); // 'H'
char[] chars = s.toCharArray(); // Convert to char array

// Substring (Start inclusive, End exclusive)
String sub = s.substring(0, 5); // "Hello"

// Builder for mutable operations
StringBuilder sb = new StringBuilder();
sb.append("A").append(1).reverse();
String result = sb.toString();
```

### Comparator and Sorting
```java
// Sort 2D Array by first column ascending, then second column descending
int[][] intervals = {{1, 3}, {2, 6}, {8, 10}, {15, 18}};
Arrays.sort(intervals, (a, b) -> {
    if (a[0] != b[0]) return Integer.compare(a[0], b[0]);
    return Integer.compare(b[1], a[1]);
});

// Using Comparator utility methods
List<Point> points = new ArrayList<>();
points.sort(Comparator.comparingInt(Point::x).thenComparingInt(Point::y));
```

### Type Conversions
```java
// List of Integers to primitive int[]
List<Integer> list = List.of(1, 2, 3);
int[] arr = list.stream().mapToInt(Integer::intValue).toArray();

// Primitive int[] to List of Integers
int[] nums = {1, 2, 3};
List<Integer> listNums = Arrays.stream(nums).boxed().toList();
```
