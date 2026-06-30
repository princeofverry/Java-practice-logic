# Java Production Best Practices

Writing production-grade Java requires adhering to patterns that guarantee thread-safety, memory efficiency, and maintainability.

---

## 1. Leverage Immutability

Immutability ensures objects cannot be modified after construction. This guarantees thread-safety and eliminates side effects.

### A. Use Records for Data Carriers
Records are immutable by design (all fields are `final`).
```java
// Good: Fields cannot be reassigned
public record UserConfig(String theme, int timeoutMs) {}
```

### B. Unmodifiable Collections
Do not return references to internal mutable collections. Wrap them or copy them.
```java
public class User {
    private final List<String> roles = new ArrayList<>();
    
    // BAD: Caller can modify the internal list directly
    public List<String> getRolesBad() { return roles; }
    
    // GOOD: Return a read-only view
    public List<String> getRolesGood() { return Collections.unmodifiableList(roles); }
    
    // GOOD (Java 10+): Return an independent copy
    public List<String> getRolesCopy() { return List.copyOf(roles); }
}
```

---

## 2. Proper Variable Scoping
Declare variables in the narrowest possible scope. This keeps memory footprint low and reduces mental overhead when reading code.

```java
// BAD: Variable declared at the beginning of method but used much later
public void process(List<String> inputs) {
    int i = 0; // Out of scope until loop
    // ... 20 lines of other code ...
    for (String input : inputs) {
        System.out.println(i + ": " + input);
        i++;
    }
}

// GOOD: Variable declared exactly where it is needed
public void processGood(List<String> inputs) {
    // ... 20 lines of other code ...
    int i = 0; 
    for (String input : inputs) {
        System.out.println(i + ": " + input);
        i++;
    }
}
```

---

## 3. Streams API: Proper Usage & Pitfalls

### A. Format Stream Pipelines for Readability
Place each intermediate and terminal operation on a new line, aligned vertically.
```java
// Good Formatting
List<String> names = users.stream()
    .filter(User::isActive)
    .map(User::getName)
    .sorted()
    .toList();
```

### B. Avoid Streams with Side Effects
Do not modify external states inside stream operations (like `forEach` or `map`).
```java
// BAD: Modifying external list inside map
List<String> upperNames = new ArrayList<>();
users.stream().map(u -> {
    String name = u.getName().toUpperCase();
    upperNames.add(name); // Side effect!
    return name;
}).collect(Collectors.toList());
```

### C. Streams vs. Traditional Loops
*   **Use Streams** when expressing *what* should be done (declarative transformations, filtering, reductions).
*   **Use Loops** in hot code paths where primitives are heavily modified, or when early termination (`break`, `continue`) is required. Streams do not support early-exit cleanly.

---

## 4. Modern Collections Practices

### A. Factory Methods
Use `List.of()`, `Set.of()`, and `Map.of()` to create small unmodifiable collections.
*   **Warning**: These collections do not allow `null` keys or values. They throw `NullPointerException` on construction.

### B. Pre-Size Collections
If the final capacity of a collection is known in advance, pre-size it to prevent expensive dynamic array copies and rehashing cycles.
```java
// If you know you will insert 10,000 items
int capacity = (int) Math.ceil(10_000 / 0.75); // Accounting for load factor
Map<Integer, User> userMap = new HashMap<>(capacity);
```
