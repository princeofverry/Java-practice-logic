# Greedy Algorithms

A greedy algorithm builds a solution piece-by-piece, choosing the next piece that offers the most immediate, local benefit. While not always leading to a global optimum, it provides optimal solutions for problems exhibiting the **Greedy Choice Property** and **Optimal Substructure**.

---

## 1. Core Principles

*   **Greedy Choice Property**: A globally optimal solution can be arrived at by making locally optimal (greedy) choices.
*   **Optimal Substructure**: The optimal solution to the problem contains optimal solutions to its subproblems.

---

## 2. Fractional Knapsack Problem
Unlike the 0/1 Knapsack where items cannot be broken, in Fractional Knapsack we can take fractions of items.
*   **Greedy Strategy**: Sort items by value-to-weight ratio in descending order.

```java
public class FractionalKnapsack {
    public static class Item {
        int weight;
        int value;
        double ratio;
        
        public Item(int weight, int value) {
            this.weight = weight;
            this.value = value;
            this.ratio = (double) value / weight;
        }
    }
    
    public double getMaxValue(int[] weights, int[] values, int capacity) {
        int n = weights.length;
        Item[] items = new Item[n];
        for (int i = 0; i < n; i++) {
            items[i] = new Item(weights[i], values[i]);
        }
        
        // Sort items by ratio descending
        Arrays.sort(items, (a, b) -> Double.compare(b.ratio, a.ratio));
        
        double totalValue = 0.0;
        for (Item item : items) {
            if (capacity - item.weight >= 0) {
                // Take the whole item
                capacity -= item.weight;
                totalValue += item.value;
            } else {
                // Take a fraction of the item
                totalValue += item.value * ((double) capacity / item.weight);
                break; // Knapsack is full
            }
        }
        return totalValue;
    }
}
```

---

## 3. Interval Scheduling (Activity Selection)
Select the maximum number of mutually compatible activities.
*   **Greedy Strategy**: Sort activities by their finish times in ascending order. Always select the next activity whose start time is greater than or equal to the finish time of the previously selected activity.

```java
public class IntervalScheduling {
    public record Activity(int start, int finish) {}
    
    public int maxActivities(List<Activity> activities) {
        if (activities.isEmpty()) return 0;
        
        // Sort activities by finish time ascending
        activities.sort(Comparator.comparingInt(Activity::finish));
        
        int count = 1;
        Activity prev = activities.getFirst();
        
        for (int i = 1; i < activities.size(); i++) {
            Activity curr = activities.get(i);
            if (curr.start() >= prev.finish()) {
                count++;
                prev = curr; // Update the last active activity
            }
        }
        return count;
    }
}
```
