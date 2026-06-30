# Frequently Asked Questions (FAQ)

This FAQ addresses critical technical concepts across Java development, JVM internals, and algorithms.

---

## Core Java & JVM

### Q1: What is the difference between `==` and `.equals()`?
*   `==` is a comparison operator. For primitives, it compares actual values. For object references, it compares memory addresses (reference equality).
*   `.equals()` is a method defined in `java.lang.Object`. It is intended to be overridden to compare the logical state of two objects (value equality).

---

### Q2: What is the relation contract between `hashCode()` and `equals()`?
If you override `equals()`, you **must** override `hashCode()`.
*   **Contract Rule 1**: If two objects are equal according to `equals(Object)`, they must return the same integer from `hashCode()`.
*   **Contract Rule 2**: If two objects return different hash codes, they are guaranteed to be unequal.
*   **Consequence of violation**: If violated, the object cannot function correctly inside hash-based collections (like `HashMap` or `HashSet`). They might be inserted but become unretrievable.

---

### Q3: Why is `char[]` preferred over `String` for sensitive data like passwords?
*   `String` is immutable. Once created, it remains in the JVM String Pool until garbage collection runs, leaving it vulnerable to memory dump exploits.
*   `char[]` is mutable. Once you are done with the password, you can explicitly overwrite the array with dummy characters (e.g., zeroes) to clear it from memory immediately.

---

### Q4: What are Virtual Threads in Java 21, and how do they differ from Platform Threads?
*   **Platform Threads**: Traditional Java threads mapped $1:1$ to operating system (OS) kernel threads. They are expensive to create, consume substantial memory (approx. $1\text{MB}$ stack size), and switching context incurs high overhead.
*   **Virtual Threads**: Lightweight threads managed by the JVM rather than the OS. Millions of virtual threads can run on a small number of platform carrier threads. When a virtual thread performs a blocking I/O operation, the JVM yields the carrier thread to another virtual thread. This enables high-concurrency scaling for I/O-bound workloads without complex reactive code.

---

## Algorithms & Data Structures

### Q5: Why is `low + (high - low) / 2` preferred in Binary Search?
*   If both `low` and `high` are large positive integers (e.g., close to $2 \times 10^9$), their sum `low + high` can exceed `Integer.MAX_VALUE` ($2^{31}-1$).
*   This causes integer overflow, resulting in a negative value, which leads to an `ArrayIndexOutOfBoundsException` when divided by 2.
*   Using `low + (high - low) / 2` ensures we never exceed the upper boundary.

---

### Q6: What is the difference between `Comparable` and `Comparator`?
*   `Comparable` is implemented by a class to define its **natural ordering** (e.g., `String` implements `Comparable<String>`). It exposes `compareTo(T o)`.
*   `Comparator` is a separate class/lambda used to define **custom ordering** patterns. It exposes `compare(T o1, T o2)`.

---

### Q7: How does Java's Garbage Collector determine if an object can be deleted?
*   It uses **Reachability Analysis**. 
*   The GC starts from a set of root objects called **GC Roots** (e.g., local stack variables, active threads, JNI references, static classes).
*   It traces all object references down the graph. Any object that cannot be reached through a path from any GC Root is deemed unreachable and is marked eligible for reclamation. Java does **not** use reference counting, preventing cycles from causing memory leaks.
