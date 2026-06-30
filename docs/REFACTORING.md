# Refactoring: Clean Code & SOLID Principles

Refactoring is the process of restructuring existing computer code without changing its external behavior. It improves readability, reduces complexity, and makes software easier to maintain and extend.

---

## 1. Code Smells to Eliminate
Identify these patterns during review:
*   **Long Methods**: Methods exceeding 20–30 lines are difficult to read and test. Extract them.
*   **Large Classes**: Classes performing multiple roles.
*   **Feature Envy**: A class that makes extensive use of methods or data of some other class.
*   **Long Parameter List**: Methods with more than 3 or 4 parameters. Resolve by introducing Parameter Objects or Records.

---

## 2. SOLID Principles in Java

```text
 S - Single Responsibility Principle (SRP)
 O - Open / Closed Principle (OCP)
 L - Liskov Substitution Principle (LSP)
 I - Interface Segregation Principle (ISP)
 D - Dependency Inversion Principle (DIP)
```

### Single Responsibility Principle (SRP)
*   *Definition*: A class should have one, and only one, reason to change.

#### Before Refactoring
```java
// BUG/SMELL: Violates SRP. This class handles database operations AND reporting.
public class Invoice {
    public void calculateTotal() { /* ... */ }
    public void saveToDatabase() { /* ... */ }
    public void generatePDFReport() { /* ... */ }
}
```

#### After Refactoring
```java
public class Invoice {
    public void calculateTotal() { /* ... */ }
}

public class InvoiceRepository {
    public void save(Invoice invoice) { /* ... */ }
}

public class InvoiceReportGenerator {
    public void generatePDF(Invoice invoice) { /* ... */ }
}
```

### Open/Closed Principle (OCP)
*   *Definition*: Software entities should be open for extension, but closed for modification.

#### Before Refactoring
```java
// SMELL: Adding a new shape type requires modifying this class (violates OCP).
public class AreaCalculator {
    public double calculateArea(Object shape) {
        if (shape instanceof Rectangle r) {
            return r.width * r.height;
        } else if (shape instanceof Circle c) {
            return Math.PI * c.radius * c.radius;
        }
        return 0;
    }
}
```

#### After Refactoring
```java
public interface Shape {
    double calculateArea();
}

public record Rectangle(double width, double height) implements Shape {
    @Override public double calculateArea() { return width * height; }
}

public record Circle(double radius) implements Shape {
    @Override public double calculateArea() { return Math.PI * radius * radius; }
}

public class AreaCalculator {
    public double calculateArea(Shape shape) {
        return shape.calculateArea(); // Open to new shapes without modification!
    }
}
```

### Dependency Inversion Principle (DIP)
*   *Definition*: Depend upon abstractions, not concretions.

#### Before Refactoring
```java
// SMELL: Car is tightly coupled to CombustionEngine. Cannot substitute ElectricEngine easily.
public class Car {
    private CombustionEngine engine = new CombustionEngine();
    
    public void start() {
        engine.ignite();
    }
}
```

#### After Refactoring
```java
public interface Engine {
    void start();
}

public class CombustionEngine implements Engine {
    @Override public void start() { /* ... */ }
}

public class ElectricEngine implements Engine {
    @Override public void start() { /* ... */ }
}

public class Car {
    private final Engine engine;
    
    // Dependency injection
    public Car(Engine engine) {
        this.engine = engine;
    }
    
    public void start() {
        engine.start();
    }
}
```
