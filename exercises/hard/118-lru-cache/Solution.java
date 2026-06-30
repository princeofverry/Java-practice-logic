package exercises.hard.p118_lru_cache;

import java.util.HashMap;
import java.util.Map;

public class Solution {
  private static class Node {
    int key, value;
    Node prev, next;

    Node(int k, int v) {
      this.key = k;
      this.value = v;
    }
  }

  private static class Cache {
    int cap;
    Map<Integer, Node> map = new HashMap<>();
    Node head, tail;

    Cache(int capacity) {
      this.cap = capacity;
      head = new Node(0, 0);
      tail = new Node(0, 0);
      head.next = tail;
      tail.prev = head;
    }

    int get(int key) {
      if (!map.containsKey(key)) return -1;
      Node node = map.get(key);
      remove(node);
      insertToHead(node);
      return node.value;
    }

    void put(int key, int value) {
      if (map.containsKey(key)) {
        Node node = map.get(key);
        node.value = value;
        remove(node);
        insertToHead(node);
      } else {
        if (map.size() == cap) {
          map.remove(tail.prev.key);
          remove(tail.prev);
        }
        Node node = new Node(key, value);
        map.put(key, node);
        insertToHead(node);
      }
    }

    private void remove(Node node) {
      node.prev.next = node.next;
      node.next.prev = node.prev;
    }

    private void insertToHead(Node node) {
      Node next = head.next;
      head.next = node;
      node.prev = head;
      node.next = next;
      next.prev = node;
    }
  }

  public static int[] solve(String[] ops, int[] keys, int[] vals, int capacity) {
    if (ops == null) return new int[0];
    int n = ops.length;
    int[] outputs = new int[n];
    Cache cache = new Cache(capacity);

    for (int i = 0; i < n; i++) {
      String op = ops[i];
      int key = keys[i];
      int val = vals[i];
      if (op.equals("put")) {
        cache.put(key, val);
        outputs[i] = 0;
      } else if (op.equals("get")) {
        outputs[i] = cache.get(key);
      }
    }
    return outputs;
  }
}
