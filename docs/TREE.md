# Tree Data Structures

Trees are hierarchical, non-linear structures consisting of nodes connected by edges. This guide details Binary Trees, Binary Search Trees (BST), AVL Trees, Segment Trees, and Tries.

---

## 1. Binary Tree Traversals

```text
       1
      / \
     2   3
    / \
   4   5
```

### Recursive Traversals
*   **Pre-order** (Root, Left, Right): `1, 2, 4, 5, 3`
*   **In-order** (Left, Root, Right): `4, 2, 5, 1, 3` (Yields sorted order in a BST)
*   **Post-order** (Left, Right, Root): `4, 5, 2, 3, 1`

### Iterative Traversals

```java
public class TreeNode {
    public int val;
    public TreeNode left, right;
    public TreeNode(int val) { this.val = val; }
}
```

#### Iterative In-order Traversal
*   **Time Complexity**: $O(N)$
*   **Space Complexity**: $O(H)$ where $H$ is the height of the tree.
```java
public List<Integer> inorderTraversal(TreeNode root) {
    List<Integer> result = new ArrayList<>();
    Deque<TreeNode> stack = new ArrayDeque<>();
    TreeNode curr = root;
    
    while (curr != null || !stack.isEmpty()) {
        while (curr != null) {
            stack.push(curr);
            curr = curr.left;
        }
        curr = stack.pop();
        result.add(curr.val);
        curr = curr.right;
    }
    return result;
}
```

#### Level-order Traversal (BFS)
*   **Time Complexity**: $O(N)$
*   **Space Complexity**: $O(W)$ where $W$ is the maximum width of the tree.
```java
public List<List<Integer>> levelOrder(TreeNode root) {
    List<List<Integer>> result = new ArrayList<>();
    if (root == null) return result;
    
    Queue<TreeNode> queue = new ArrayDeque<>();
    queue.offer(root);
    
    while (!queue.isEmpty()) {
        int levelSize = queue.size();
        List<Integer> currentLevel = new ArrayList<>();
        
        for (int i = 0; i < levelSize; i++) {
            TreeNode node = queue.poll();
            currentLevel.add(node.val);
            if (node.left != null) queue.offer(node.left);
            if (node.right != null) queue.offer(node.right);
        }
        result.add(currentLevel);
    }
    return result;
}
```

---

## 2. Self-Balancing Trees: AVL Trees
An AVL tree is a self-balancing Binary Search Tree where the height difference (balance factor) between left and right subtrees cannot exceed 1.

$$\text{Balance Factor} = \text{height}(\text{left}) - \text{height}(\text{right}) \in \{-1, 0, 1\}$$

When balance is violated, rotations are performed:
1.  **Single Left Rotation (LL)**: Right-heavy subtree.
2.  **Single Right Rotation (RR)**: Left-heavy subtree.
3.  **Left-Right Rotation (LR)**: Left-heavy, right-skewed subtree.
4.  **Right-Left Rotation (RL)**: Right-heavy, left-skewed subtree.

### Single Right Rotation (RR) Diagram
```text
      3 (unbalanced)               2
     /                            / \
    2                            1   3
   /
  1
```

---

## 3. Segment Tree
A Segment Tree is a heap-like structure useful for answering interval/range queries (e.g., sum, min, max) and performing point updates in $O(\log N)$ time.

```java
public class SegmentTree {
    private final int[] tree;
    private final int n;
    
    public SegmentTree(int[] nums) {
        n = nums.length;
        tree = new int[4 * n];
        build(nums, 0, 0, n - 1);
    }
    
    private void build(int[] nums, int node, int start, int end) {
        if (start == end) {
            tree[node] = nums[start];
            return;
        }
        int mid = start + (end - start) / 2;
        build(nums, 2 * node + 1, start, mid);
        build(nums, 2 * node + 2, mid + 1, end);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2]; // Range Sum Query
    }
    
    public void update(int index, int val) {
        update(0, 0, n - 1, index, val);
    }
    
    private void update(int node, int start, int end, int index, int val) {
        if (start == end) {
            tree[node] = val;
            return;
        }
        int mid = start + (end - start) / 2;
        if (index <= mid) update(2 * node + 1, start, mid, index, val);
        else update(2 * node + 2, mid + 1, end, index, val);
        tree[node] = tree[2 * node + 1] + tree[2 * node + 2];
    }
    
    public int query(int L, int R) {
        return query(0, 0, n - 1, L, R);
    }
    
    private int query(int node, int start, int end, int L, int R) {
        if (R < start || end < L) return 0; // Completely outside range
        if (L <= start && end <= R) return tree[node]; // Completely inside range
        
        int mid = start + (end - start) / 2;
        int leftSum = query(2 * node + 1, start, mid, L, R);
        int rightSum = query(2 * node + 2, mid + 1, end, L, R);
        return leftSum + rightSum;
    }
}
```

---

## 4. Trie (Prefix Tree)
A specialized tree used for retrieval of keys in dataset of strings. Fast prefix lookups.

```java
public class Trie {
    private static class TrieNode {
        private final TrieNode[] children = new TrieNode[26];
        private boolean isEndOfWord = false;
    }
    
    private final TrieNode root = new TrieNode();
    
    public void insert(String word) {
        TrieNode curr = root;
        for (char c : word.toCharArray()) {
            int idx = c - 'a';
            if (curr.children[idx] == null) {
                curr.children[idx] = new TrieNode();
            }
            curr = curr.children[idx];
        }
        curr.isEndOfWord = true;
    }
    
    public boolean search(String word) {
        TrieNode node = getPrefixNode(word);
        return node != null && node.isEndOfWord;
    }
    
    public boolean startsWith(String prefix) {
        return getPrefixNode(prefix) != null;
    }
    
    private TrieNode getPrefixNode(String str) {
        TrieNode curr = root;
        for (char c : str.toCharArray()) {
            int idx = c - 'a';
            if (curr.children[idx] == null) return null;
            curr = curr.children[idx];
        }
        return curr;
    }
}
```
