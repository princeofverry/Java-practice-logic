# Java Collections Framework: Complexity & Usage

Choosing the right collection is critical for both runtime performance and memory efficiency. Below is an architectural analysis of the Java Collections Framework.

---

## Collections Hierarchy & Complexity

```text
               Collection
        ___________|___________
       |           |           |
     List         Set        Queue
       |           |           |
   ArrayList    HashSet    PriorityQueue
  LinkedList   LinkedHashSet   |
               TreeSet       Deque
                               |
                           ArrayDeque
```

| Interface | Implementation | Get / Peek | Add / Insert | Remove | Ordering | Null Allowed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **List** | `ArrayList` | $O(1)$ | $O(1)$ avg, $O(N)$ worst | $O(N)$ | Insertion | Yes |
| **List** | `LinkedList` | $O(N)$ | $O(1)$ | $O(1)$ (if node known) | Insertion | Yes |
| **Set** | `HashSet` | N/A | $O(1)$ | $O(1)$ | None | Yes |
| **Set** | `LinkedHashSet`| N/A | $O(1)$ | $O(1)$ | Insertion | Yes |
| **Set** | `TreeSet` | N/A | $O(\log N)$ | $O(\log N)$ | Sorted | No |
| **Queue**| `PriorityQueue`| $O(1)$ | $O(\log N)$ | $O(\log N)$ | Min/Max Priority| No |
| **Deque**| `ArrayDeque` | $O(1)$ | $O(1)$ avg | $O(1)$ avg | Insertion | No |
| **Map** | `HashMap` | $O(1)$ | $O(1)$ | $O(1)$ | None | Yes (One null key) |
| **Map** | `LinkedHashMap`| $O(1)$ | $O(1)$ | $O(1)$ | Insertion/Access | Yes |
| **Map** | `TreeMap` | $O(\log N)$| $O(\log N)$ | $O(\log N)$ | Key Sorted | No (null keys) |

---

## Architectural Details & Use Cases

### 1. `ArrayList` vs. `LinkedList`
*   **ArrayList**: Backed by a dynamic array. Excellent for memory locality and fast random access. Resizes by $1.5\times$ when capacity is exceeded. Use this as your default list.
*   **LinkedList**: Double-linked list. Each node incurs a memory overhead of 3 references. Avoid LinkedList in production unless you need frequent structural modifications at the ends (and even then, `ArrayDeque` is usually faster).

### 2. `ArrayDeque` (Double-ended Queue)
*   Implements `Deque`. Backed by a circular array.
*   **Recommended**: Use `ArrayDeque` instead of `Stack` (which is legacy, thread-safe, and slow) or `LinkedList` for FIFO queues and LIFO stacks.
*   **Note**: Does not allow null elements (throws `NullPointerException`).

### 3. `PriorityQueue` (Min-Heap / Max-Heap)
*   Binary heap implementation. Unordered traversal.
*   Default is a **Min-Heap** (smallest element at the root).
*   Provide a custom comparator for a Max-Heap or object rankings:
```java
// Max-Heap of Integers
PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());

// Priority Queue of Points ordered by distance to origin
record Point(int x, int y) {}
PriorityQueue<Point> ptQueue = new PriorityQueue<>(
    Comparator.comparingDouble(p -> Math.sqrt(p.x() * p.x() + p.y() * p.y()))
);
```

### 4. `TreeSet` and `TreeMap`
*   Backed by a Red-Black Tree (Self-balancing BST).
*   Guarantees $O(\log N)$ cost for basic operations.
*   Useful for range-query operations: `firstKey()`, `lastKey()`, `higherKey()`, `lowerKey()`, `subMap()`.
```java
TreeMap<Integer, String> treeMap = new TreeMap<>();
treeMap.put(10, "Ten");
treeMap.put(20, "Twenty");

// Get the closest key greater than or equal to 15
Integer ceilingKey = treeMap.ceilingKey(15); // Returns 20
// Get the closest key strictly less than 15
Integer lowerKey = treeMap.lowerKey(15); // Returns 10
```
