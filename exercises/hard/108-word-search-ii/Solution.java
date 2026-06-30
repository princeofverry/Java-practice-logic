package exercises.hard.p108_word_search_ii;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Solution {
  private static class TrieNode {
    TrieNode[] children = new TrieNode[26];
    String word;
  }

  private static TrieNode buildTrie(String[] words) {
    TrieNode root = new TrieNode();
    for (String w : words) {
      TrieNode p = root;
      for (char c : w.toCharArray()) {
        int i = c - 'a';
        if (p.children[i] == null) p.children[i] = new TrieNode();
        p = p.children[i];
      }
      p.word = w;
    }
    return root;
  }

  private static void dfs(char[][] board, int i, int j, TrieNode p, Set<String> res) {
    char c = board[i][j];
    if (c == '#' || p.children[c - 'a'] == null) return;
    p = p.children[c - 'a'];
    if (p.word != null) {
      res.add(p.word);
    }

    board[i][j] = '#';
    if (i > 0) dfs(board, i - 1, j, p, res);
    if (j > 0) dfs(board, i, j - 1, p, res);
    if (i < board.length - 1) dfs(board, i + 1, j, p, res);
    if (j < board[0].length - 1) dfs(board, i, j + 1, p, res);
    board[i][j] = c;
  }

  public static List<String> solve(char[][] board, String[] words) {
    Set<String> res = new HashSet<>();
    if (board == null || words == null || board.length == 0) return new ArrayList<>();
    TrieNode root = buildTrie(words);
    for (int i = 0; i < board.length; i++) {
      for (int j = 0; j < board[0].length; j++) {
        dfs(board, i, j, root, res);
      }
    }
    return new ArrayList<>(res);
  }
}
