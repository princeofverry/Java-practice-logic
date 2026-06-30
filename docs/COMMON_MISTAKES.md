# Common Java Programming & Algorithmic Mistakes

This document details common pitfalls encountered during coding challenges and production development in Java, complete with diagnostic patterns and clean resolutions.

---

## 1. Off-by-One Errors
Off-by-one errors typically occur in loop boundaries or binary search interval updates.

### A. Loop Boundaries
```java
// BUG: Throws ArrayIndexOutOfBoundsException at i = arr.length
int[] arr = {1, 2, 3};
for (int i = 0; i <= arr.length; i++) {
    System.out.println(arr[i]);
}

// FIX: Change operator to <
for (int i = 0; i < arr.length; i++) {
    System.out.println(arr[i]);
}
```

### B. Binary Search Updates
If `high` is updated to `mid` instead of `mid - 1` (or `low` to `mid` instead of `mid + 1`) in a standard binary search, it can cause an infinite loop.
```java
// BUG: Infinite loop when target is not in array
while (low <= high) {
    int mid = low + (high - low) / 2;
    if (arr[mid] == target) return mid;
    else if (arr[mid] < target) low = mid; // Should be mid + 1
    else high = mid;                       // Should be mid - 1
}
```

---

## 2. Integer Overflow
Java `int` is a 32-bit signed two's complement integer with max value $2^{31}-1$ (`2,147,483,647`). Operations exceeding this wrap around to negative numbers without throwing errors.

### A. Midpoint Calculation
```java
int low = 2_000_000_000;
int high = 2_100_000_000;

// BUG: low + high overflows, resulting in negative mid
int mid = (low + high) / 2; 

// FIX: Compute difference first
int midCorrect = low + (high - low) / 2;
```

### B. Accumulation & Multiplication
```java
// BUG: product overflows silently
int product = 100_000 * 100_000; // -727,379,968

// FIX 1: Promote type to long before calculation
long productLong = (long) 100_000 * 100_000;

// FIX 2: Use Math.multiplyExact to throw ArithmeticException on overflow
int safeProduct = Math.multiplyExact(100_000, 100_000);
```

---

## 3. NullPointerExceptions (NPE)
Accessing methods or properties of a `null` reference.

### A. Unboxing Null wrappers
```java
Map<String, Integer> map = new HashMap<>();
// BUG: If key is not present, map.get returns null. Unboxing to primitive int throws NPE.
int val = map.get("non-existent"); 

// FIX: Use getOrDefault or check for null
int valCorrect = map.getOrDefault("non-existent", 0);
```

### B. Guard Clauses
Check arguments early at the entry of methods.
```java
public void process(String data) {
    // FIX: Guard clause
    if (data == null || data.isEmpty()) return;
    
    System.out.println(data.toLowerCase());
}
```

---

## 4. `ConcurrentModificationException`
Occurs when modifying a collection structurally while iterating over it via an iterator (including implicit iterators like for-each loops).

```java
List<String> list = new ArrayList<>(List.of("A", "B", "C"));

// BUG: Throws ConcurrentModificationException
for (String val : list) {
    if (val.equals("B")) {
        list.remove(val); 
    }
}
```

### Correct Resolution Strategies

#### Option 1: Use `Iterator.remove()`
```java
Iterator<String> iterator = list.iterator();
while (iterator.hasNext()) {
    String val = iterator.next();
    if (val.equals("B")) {
        iterator.remove(); // Safe modification
    }
}
```

#### Option 2: Use `Collection.removeIf()` (Recommended)
```java
list.removeIf(val -> val.equals("B")); // Internally uses safe iterator
```

#### Option 3: Copy-on-Write Collections
For concurrent multi-threaded read/write environments, use `CopyOnWriteArrayList` which operates on a fresh clone of the underlying array. Note: expensive for writes.
```java
List<String> safeList = new CopyOnWriteArrayList<>(List.of("A", "B", "C"));
for (String val : safeList) {
    if (val.equals("B")) {
        safeList.remove(val); // Safe, does not throw exception
    }
}
```
