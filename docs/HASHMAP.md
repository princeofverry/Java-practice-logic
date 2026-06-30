# HashMap Internals and Collision Resolution

A Map is a data structure mapping keys to values. A HashMap uses a **hash function** to compute an index into an array of buckets, from which the desired value can be found.

---

## 1. Hashing & Index Calculation

A hash function transforms a key into a 32-bit signed integer. 

```text
 Key (String) "apple" -> Hash Function -> hash = 93029210 -> Index = hash % capacity
```

### Java's Bit-Spread Utility
In `java.util.HashMap`, the hash code is processed to prevent clustering in the lower bits:
```java
static final int hash(Object key) {
    int h;
    return (key == null) ? 0 : (h = key.hashCode()) ^ (h >>> 16);
}
```
The result is mapped to the table size using a bitwise AND (since capacity is always a power of two, $2^n$):
$$\text{index} = \text{hash} \ \& \ (\text{capacity} - 1)$$

---

## 2. Collision Resolution Strategies

When two keys produce the same bucket index, a collision occurs.

### Strategy A: Separate Chaining (Closed Addressing)
Each bucket index points to a linked list of entries. If a list gets too long, lookup degrades to $O(N)$.
*   **Java's Optimization (Treeification)**: In `java.util.HashMap`, if a bucket exceeds **8** elements and the total table capacity is at least **64**, the linked list is converted into a Self-Balancing Red-Black Tree. This limits worst-case search time to $O(\log N)$.
*   If the bucket size drops below **6** during resizing, the tree is converted back to a linked list (untreeification).

```text
 Bucket Array
 +---+      +-------------+     +-------------+
 | 0 | ---> | KeyA : ValA | --->| KeyB : ValB | -> Null
 +---+      +-------------+     +-------------+
 | 1 | ---> Null
 +---+
```

### Strategy B: Open Addressing (Closed Hashing)
All entry elements are stored directly in the bucket array. If a collision occurs, we probe other buckets according to a sequence.
*   **Linear Probing**: Inspect the next adjacent bucket: $h(k, i) = (h'(k) + i) \pmod m$. Introduces primary clustering.
*   **Quadratic Probing**: Inspect bucket step sizes quadratic to $i$: $h(k, i) = (h'(k) + c_1 i + c_2 i^2) \pmod m$. Reduces primary clustering.
*   **Double Hashing**: Inspect using a second hash function: $h(k, i) = (h_1(k) + i \cdot h_2(k)) \pmod m$. Extremely effective.

---

## 3. Simplified HashMap Implementation (Separate Chaining)

```java
public class MyHashMap<K, V> {
    private static class Entry<K, V> {
        K key;
        V value;
        Entry<K, V> next;
        Entry(K key, V value) { this.key = key; this.value = value; }
    }
    
    private Entry<K, V>[] table;
    private int size;
    private static final int DEFAULT_CAPACITY = 16;
    private static final double LOAD_FACTOR = 0.75;
    
    @SuppressWarnings("unchecked")
    public MyHashMap() {
        table = new Entry[DEFAULT_CAPACITY];
    }
    
    private int getBucketIndex(K key) {
        if (key == null) return 0;
        return Math.abs(key.hashCode()) % table.length;
    }
    
    public void put(K key, V value) {
        int idx = getBucketIndex(key);
        Entry<K, V> head = table[idx];
        
        while (head != null) {
            if ((head.key == null && key == null) || (head.key != null && head.key.equals(key))) {
                head.value = value;
                return;
            }
            head = head.next;
        }
        
        Entry<K, V> newEntry = new Entry<>(key, value);
        newEntry.next = table[idx];
        table[idx] = newEntry;
        size++;
        
        if ((double) size / table.length >= LOAD_FACTOR) {
            resize();
        }
    }
    
    public V get(K key) {
        int idx = getBucketIndex(key);
        Entry<K, V> head = table[idx];
        while (head != null) {
            if ((head.key == null && key == null) || (head.key != null && head.key.equals(key))) {
                return head.value;
            }
            head = head.next;
        }
        return null;
    }
    
    @SuppressWarnings("unchecked")
    private void resize() {
        Entry<K, V>[] oldTable = table;
        table = new Entry[oldTable.length * 2];
        size = 0;
        for (Entry<K, V> head : oldTable) {
            while (head != null) {
                put(head.key, head.value);
                head = head.next;
            }
        }
    }
}
```
