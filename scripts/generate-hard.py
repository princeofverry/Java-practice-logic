#!/usr/bin/env python3
import os
import yaml
import json

PROBLEMS = [
    {
        "num": "106",
        "slug": "sudoku-validator",
        "title": "Sudoku Validator",
        "difficulty": "hard",
        "pattern": "Matrix Hashing",
        "tags": ["matrix", "hashmap", "logic"],
        "time": "25m",
        "desc": "Validate a 9x9 Sudoku board. Only the filled cells need to be validated according to the Sudoku rules: each row, each column, and each of the 9 3x3 sub-boxes must contain digits 1-9 without repetition. Empty cells are marked with '.'.",
        "input_desc": "char[][] board.",
        "output_desc": "boolean isValid.",
        "constraints": "board is 9x9",
        "sol_code": """package exercises.hard.p106_sudoku_validator;

import java.util.HashSet;
import java.util.Set;

public class Solution {
    public static boolean solve(char[][] board) {
        if (board == null || board.length != 9 || board[0].length != 9) return false;
        Set<String> seen = new HashSet<>();
        for (int i = 0; i < 9; i++) {
            for (int j = 0; j < 9; j++) {
                char number = board[i][j];
                if (number != '.') {
                    if (!seen.add(number + " in row " + i) ||
                        !seen.add(number + " in col " + j) ||
                        !seen.add(number + " in block " + i / 3 + "-" + j / 3)) {
                        return false;
                    }
                }
            }
        }
        return true;
    }
}""",
        "test_code": """package exercises.hard.p106_sudoku_validator;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testValidator() {
        char[][] board = {
            {'5','3','.','.','7','.','.','.','.'},
            {'6','.','.','1','9','5','.','.','.'},
            {'.','9','8','.','.','.','.','6','.'},
            {'8','.','.','.','6','.','.','.','3'},
            {'4','.','.','8','.','3','.','.','1'},
            {'7','.','.','.','2','.','.','.','6'},
            {'.','6','.','.','.','.','2','8','.'},
            {'.','.','.','4','1','9','.','.','5'},
            {'.','.','.','.','8','.','.','7','9'}
        };
        assertThat(Solution.solve(board)).isTrue();
    }
}""",
        "main_code": """package exercises.hard.p106_sudoku_validator;

public class Main {
    public static void main(String[] args) {
        char[][] board = new char[9][9];
        for(int i=0; i<9; i++) java.util.Arrays.fill(board[i], '.');
        System.out.println(Solution.solve(board));
    }
}""",
        "testcase_json": [{"input": {"board": []}, "expected": True}],
        "hints": ["Use a HashSet to record occurrences", "Create string keys to distinguish rows, columns, and 3x3 blocks", "i / 3 and j / 3 maps coordinate to the correct subgrid"]
    },
    {
        "num": "107",
        "slug": "n-queens",
        "title": "N-Queens Problem",
        "difficulty": "hard",
        "pattern": "Backtracking / Recursion",
        "tags": ["backtracking", "recursion"],
        "time": "30m",
        "desc": "Solve the N-Queens puzzle: place N chess queens on an N x N chessboard so that no two queens attack each other. Return all distinct board configurations. Queen is 'Q' and empty is '.'.",
        "input_desc": "int n.",
        "output_desc": "List<List<String>> configurations.",
        "constraints": "1 <= n <= 9",
        "sol_code": """package exercises.hard.p107_n_queens;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    private static void dfs(int row, int n, int[] queens, List<List<String>> res) {
        if (row == n) {
            res.add(drawBoard(queens, n));
            return;
        }
        for (int col = 0; col < n; col++) {
            if (isValid(row, col, queens)) {
                queens[row] = col;
                dfs(row + 1, n, queens, res);
            }
        }
    }
    
    private static boolean isValid(int row, int col, int[] queens) {
        for (int i = 0; i < row; i++) {
            int otherCol = queens[i];
            if (otherCol == col) return false; // same column
            if (Math.abs(otherCol - col) == Math.abs(i - row)) return false; // diagonal
        }
        return true;
    }
    
    private static List<String> drawBoard(int[] queens, int n) {
        List<String> board = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            char[] row = new char[n];
            java.util.Arrays.fill(row, '.');
            row[queens[i]] = 'Q';
            board.add(new String(row));
        }
        return board;
    }

    public static List<List<String>> solve(int n) {
        List<List<String>> res = new ArrayList<>();
        if (n <= 0) return res;
        dfs(0, n, new int[n], res);
        return res;
    }
}""",
        "test_code": """package exercises.hard.p107_n_queens;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testQueens() {
        List<List<String>> res = Solution.solve(4);
        assertThat(res).hasSize(2);
    }
}""",
        "main_code": """package exercises.hard.p107_n_queens;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(4));
    }
}""",
        "testcase_json": [{"input": {"n": 4}, "expected": [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]}],
        "hints": ["Place queens row by row recursively", "Use a 1D array where index is row and value is column to track positions", "Verify diagonal conflicts by check abs(col1 - col2) == abs(row1 - row2)"]
    },
    {
        "num": "108",
        "slug": "word-search-ii",
        "title": "Word Search II",
        "difficulty": "hard",
        "pattern": "Backtracking + Trie",
        "tags": ["backtracking", "trie", "matrix"],
        "time": "30m",
        "desc": "Given a 2D board of characters and a list of words from a dictionary, find all words on the board. Words can be constructed from sequentially adjacent cells.",
        "input_desc": "char[][] board, String[] words.",
        "output_desc": "List<String> foundWords.",
        "constraints": "board dimensions <= 12 x 12",
        "sol_code": """package exercises.hard.p108_word_search_ii;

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
}""",
        "test_code": """package exercises.hard.p108_word_search_ii;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testWords() {
        char[][] board = {
            {'o','a','a','n'},
            {'e','t','a','e'},
            {'i','h','k','r'},
            {'i','f','l','v'}
        };
        String[] words = {"oath", "pea", "eat", "rain"};
        List<String> res = Solution.solve(board, words);
        assertThat(res).containsExactlyInAnyOrder("oath", "eat");
    }
}""",
        "main_code": """package exercises.hard.p108_word_search_ii;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new char[][]{{'a'}}, new String[]{"a"}));
    }
}""",
        "testcase_json": [{"input": {"board": [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], "words": ["oath", "pea", "eat", "rain"]}, "expected": ["oath", "eat"]}],
        "hints": ["Store dictionary words in a Trie structure", "Do a DFS search from each cell on the board", "Prune search paths if the prefix is not in the Trie"]
    },
    {
        "num": "109",
        "slug": "maze-solver",
        "title": "Maze Solver",
        "difficulty": "hard",
        "pattern": "BFS / Shortest Path",
        "tags": ["graphs", "bfs", "matrix"],
        "time": "25m",
        "desc": "Find the shortest path length from top-left (0,0) to bottom-right (M-1, N-1) in a grid maze. 0 represents open space, 1 represents walls. Return -1 if blocked.",
        "input_desc": "int[][] maze.",
        "output_desc": "int shortestPathLength.",
        "constraints": "maze is M x N",
        "sol_code": """package exercises.hard.p109_maze_solver;

import java.util.LinkedList;
import java.util.Queue;

public class Solution {
    public static int solve(int[][] maze) {
        if (maze == null || maze.length == 0 || maze[0].length == 0 || maze[0][0] == 1) return -1;
        int rows = maze.length;
        int cols = maze[0].length;
        if (maze[rows - 1][cols - 1] == 1) return -1;
        
        int[][] dirs = {{0,1}, {0,-1}, {1,0}, {-1,0}};
        Queue<int[]> q = new LinkedList<>();
        boolean[][] visited = new boolean[rows][cols];
        
        q.offer(new int[]{0, 0, 1});
        visited[0][0] = true;
        
        while (!q.isEmpty()) {
            int[] curr = q.poll();
            int r = curr[0];
            int c = curr[1];
            int dist = curr[2];
            
            if (r == rows - 1 && c == cols - 1) {
                return dist;
            }
            
            for (int[] d : dirs) {
                int nr = r + d[0];
                int nc = c + d[1];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && maze[nr][nc] == 0 && !visited[nr][nc]) {
                    visited[nr][nc] = true;
                    q.offer(new int[]{nr, nc, dist + 1});
                }
            }
        }
        return -1;
    }
}""",
        "test_code": """package exercises.hard.p109_maze_solver;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMaze() {
        int[][] maze = {
            {0, 0, 0},
            {1, 1, 0},
            {0, 0, 0}
        };
        assertThat(Solution.solve(maze)).isEqualTo(5);
    }
}""",
        "main_code": """package exercises.hard.p109_maze_solver;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[][]{{0}}));
    }
}""",
        "testcase_json": [{"input": {"maze": [[0,0,0],[1,1,0],[0,0,0]]}, "expected": 5}],
        "hints": ["Use Breadth-First Search (BFS) to find shortest path in unweighted grid", "Store position (row, col) and current path distance in queue", "Maintain a visited array to avoid cycles"]
    },
    {
        "num": "110",
        "slug": "bfs-graph",
        "title": "BFS Graph Traversal",
        "difficulty": "hard",
        "pattern": "BFS Traversal",
        "tags": ["graphs", "bfs"],
        "time": "20m",
        "desc": "Traverse a graph using Breadth-First Search (BFS) starting from node 'start'. Graph represented by vertices count and edges list [[u1, v1], [u2, v2]]. Return visited node list.",
        "input_desc": "int numVertices, int[][] edges, int start.",
        "output_desc": "List<Integer> visitedNodes.",
        "constraints": "vertices indices 0 to numVertices-1",
        "sol_code": """package exercises.hard.p110_bfs_graph;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class Solution {
    public static List<Integer> solve(int numVertices, int[][] edges, int start) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
        for (int[] edge : edges) {
            adj.get(edge[0]).add(edge[1]);
            adj.get(edge[1]).add(edge[0]); // undirected
        }
        
        List<Integer> visitedOrder = new ArrayList<>();
        boolean[] visited = new boolean[numVertices];
        Queue<Integer> q = new LinkedList<>();
        
        q.offer(start);
        visited[start] = true;
        
        while (!q.isEmpty()) {
            int curr = q.poll();
            visitedOrder.add(curr);
            for (int neighbor : adj.get(curr)) {
                if (!visited[neighbor]) {
                    visited[neighbor] = true;
                    q.offer(neighbor);
                }
            }
        }
        return visitedOrder;
    }
}""",
        "test_code": """package exercises.hard.p110_bfs_graph;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testBFS() {
        int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
        List<Integer> res = Solution.solve(4, edges, 0);
        assertThat(res.get(0)).isEqualTo(0);
        assertThat(res).containsExactlyInAnyOrder(0, 1, 2, 3);
    }
}""",
        "main_code": """package exercises.hard.p110_bfs_graph;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(2, new int[][]{{0, 1}}, 0));
    }
}""",
        "testcase_json": [{"input": {"numVertices": 4, "edges": [[0, 1], [0, 2], [1, 3], [2, 3]], "start": 0}, "expected": [0, 1, 2, 3]}],
        "hints": ["Build adjacency list representation first", "Enqueue start vertex, mark it visited", "Iterate neighbors, enqueueing unvisited ones"]
    },
    {
        "num": "111",
        "slug": "dfs-graph",
        "title": "DFS Graph Traversal",
        "difficulty": "hard",
        "pattern": "DFS Traversal / Recursion",
        "tags": ["graphs", "dfs"],
        "time": "20m",
        "desc": "Traverse a graph using Depth-First Search (DFS) starting from node 'start'. Graph represented by vertices count and edges list [[u1, v1], [u2, v2]]. Return visited node list.",
        "input_desc": "int numVertices, int[][] edges, int start.",
        "output_desc": "List<Integer> visitedNodes.",
        "constraints": "vertices indices 0 to numVertices-1",
        "sol_code": """package exercises.hard.p111_dfs_graph;

import java.util.ArrayList;
import java.util.List;

public class Solution {
    private static void dfs(int curr, List<List<Integer>> adj, boolean[] visited, List<Integer> order) {
        visited[curr] = true;
        order.add(curr);
        for (int neighbor : adj.get(curr)) {
            if (!visited[neighbor]) {
                dfs(neighbor, adj, visited, order);
            }
        }
    }

    public static List<Integer> solve(int numVertices, int[][] edges, int start) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
        for (int[] edge : edges) {
            adj.get(edge[0]).add(edge[1]);
            adj.get(edge[1]).add(edge[0]); // undirected
        }
        
        List<Integer> visitedOrder = new ArrayList<>();
        boolean[] visited = new boolean[numVertices];
        dfs(start, adj, visited, visitedOrder);
        return visitedOrder;
    }
}""",
        "test_code": """package exercises.hard.p111_dfs_graph;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testDFS() {
        int[][] edges = {{0, 1}, {0, 2}, {1, 3}};
        List<Integer> res = Solution.solve(4, edges, 0);
        assertThat(res.get(0)).isEqualTo(0);
        assertThat(res).containsExactlyInAnyOrder(0, 1, 2, 3);
    }
}""",
        "main_code": """package exercises.hard.p111_dfs_graph;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(2, new int[][]{{0, 1}}, 0));
    }
}""",
        "testcase_json": [{"input": {"numVertices": 4, "edges": [[0, 1], [0, 2], [1, 3]], "start": 0}, "expected": [0, 1, 3, 2]}],
        "hints": ["Construct adjacency list representing nodes connections", "Recursively call dfs helper visiting neighbors", "Verify traversal with standard boolean visited array"]
    },
    {
        "num": "112",
        "slug": "dijkstra-algorithm",
        "title": "Dijkstra's Algorithm",
        "difficulty": "hard",
        "pattern": "Shortest Path (Greedy)",
        "tags": ["graphs", "dijkstra", "greedy"],
        "time": "25m",
        "desc": "Calculate shortest distance from source vertex to all other vertices. Graph has weights (edges: [[u, v, weight]]). Return integer array of shortest path costs. Blocked nodes costs default to -1.",
        "input_desc": "int numVertices, int[][] edges, int source.",
        "output_desc": "int[] shortestDistances.",
        "constraints": "weights are positive integers",
        "sol_code": """package exercises.hard.p112_dijkstra_algorithm;

import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

public class Solution {
    private static class Node implements Comparable<Node> {
        int id, dist;
        Node(int id, int dist) { this.id = id; this.dist = dist; }
        public int compareTo(Node o) { return Integer.compare(this.dist, o.dist); }
    }

    public static int[] solve(int numVertices, int[][] edges, int source) {
        List<List<Node>> adj = new ArrayList<>();
        for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
        for (int[] edge : edges) {
            adj.get(edge[0]).add(new Node(edge[1], edge[2]));
            adj.get(edge[1]).add(new Node(edge[0], edge[2])); // undirected
        }
        
        int[] dist = new int[numVertices];
        java.util.Arrays.fill(dist, -1);
        dist[source] = 0;
        
        PriorityQueue<Node> pq = new PriorityQueue<>();
        pq.offer(new Node(source, 0));
        
        while (!pq.isEmpty()) {
            Node curr = pq.poll();
            int u = curr.id;
            int d = curr.dist;
            
            if (d > dist[u] && dist[u] != -1) continue;
            
            for (Node neighbor : adj.get(u)) {
                int v = neighbor.id;
                int weight = neighbor.dist;
                int newDist = d + weight;
                if (dist[v] == -1 || newDist < dist[v]) {
                    dist[v] = newDist;
                    pq.offer(new Node(v, newDist));
                }
            }
        }
        return dist;
    }
}""",
        "test_code": """package exercises.hard.p112_dijkstra_algorithm;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testDijkstra() {
        int[][] edges = {{0, 1, 4}, {0, 2, 1}, {2, 1, 2}, {1, 3, 1}, {2, 3, 5}};
        int[] res = Solution.solve(4, edges, 0);
        assertThat(res).containsExactly(0, 3, 1, 4);
    }
}""",
        "main_code": """package exercises.hard.p112_dijkstra_algorithm;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(2, new int[][]{{0, 1, 5}}, 0);
        System.out.println(res[1]);
    }
}""",
        "testcase_json": [{"input": {"numVertices": 4, "edges": [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5]], "source": 0}, "expected": [0, 3, 1, 4]}],
        "hints": ["Use a PriorityQueue with custom Node class storing vertex and distance", "Initialize distance array with -1 (except source set to 0)", "Relax edges updating distances if shorter path found"]
    },
    {
        "num": "113",
        "slug": "topological-sort",
        "title": "Topological Sort",
        "difficulty": "hard",
        "pattern": "Kahn's Algorithm (BFS)",
        "tags": ["graphs", "topological-sort"],
        "time": "25m",
        "desc": "Perform topological sort on a Directed Acyclic Graph (DAG). Graph has numVertices and edges [[u, v] (directed u -> v)]. Return sorted vertex array order. If cycle detected, return empty array.",
        "input_desc": "int numVertices, int[][] edges.",
        "output_desc": "int[] topoOrder.",
        "constraints": "Graph must be Directed Acyclic Graph",
        "sol_code": """package exercises.hard.p113_topological_sort;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class Solution {
    public static int[] solve(int numVertices, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < numVertices; i++) adj.add(new ArrayList<>());
        int[] inDegree = new int[numVertices];
        
        for (int[] edge : edges) {
            adj.get(edge[0]).add(edge[1]);
            inDegree[edge[1]]++;
        }
        
        Queue<Integer> q = new LinkedList<>();
        for (int i = 0; i < numVertices; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }
        
        int[] order = new int[numVertices];
        int count = 0;
        
        while (!q.isEmpty()) {
            int curr = q.poll();
            order[count++] = curr;
            for (int neighbor : adj.get(curr)) {
                inDegree[neighbor]--;
                if (inDegree[neighbor] == 0) {
                    q.offer(neighbor);
                }
            }
        }
        
        return (count == numVertices) ? order : new int[0];
    }
}""",
        "test_code": """package exercises.hard.p113_topological_sort;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testTopo() {
        int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
        int[] res = Solution.solve(4, edges);
        assertThat(res).containsExactly(0, 1, 2, 3);
    }
}""",
        "main_code": """package exercises.hard.p113_topological_sort;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(2, new int[][]{{0, 1}});
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"numVertices": 4, "edges": [[0, 1], [0, 2], [1, 3], [2, 3]]}, "expected": [0, 1, 2, 3]}],
        "hints": ["Calculate in-degrees of all vertices first", "Enqueue all nodes with in-degree == 0", "Reduce neighbor in-degrees as you poll and track visited count"]
    },
    {
        "num": "114",
        "slug": "coin-change",
        "title": "Coin Change Problem",
        "difficulty": "hard",
        "pattern": "Dynamic Programming (Tabulation)",
        "tags": ["dynamic-programming"],
        "time": "25m",
        "desc": "Determine the minimum number of coins needed to make up a target amount. If the amount cannot be made up, return -1.",
        "input_desc": "int[] coins, int amount.",
        "output_desc": "int minCoins.",
        "constraints": "0 <= amount <= 10^4",
        "sol_code": """package exercises.hard.p114_coin_change;

public class Solution {
    public static int solve(int[] coins, int amount) {
        if (amount < 0) return -1;
        if (amount == 0) return 0;
        int[] dp = new int[amount + 1];
        java.util.Arrays.fill(dp, amount + 1);
        dp[0] = 0;
        
        for (int i = 1; i <= amount; i++) {
            for (int coin : coins) {
                if (coin <= i) {
                    dp[i] = Math.min(dp[i], dp[i - coin] + 1);
                }
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
}""",
        "test_code": """package exercises.hard.p114_coin_change;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testCoins() {
        assertThat(Solution.solve(new int[]{1, 2, 5}, 11)).isEqualTo(3); // 5 + 5 + 1
        assertThat(Solution.solve(new int[]{2}, 3)).isEqualTo(-1);
    }
}""",
        "main_code": """package exercises.hard.p114_coin_change;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1}, 5));
    }
}""",
        "testcase_json": [{"input": {"coins": [1, 2, 5], "amount": 11}, "expected": 3}],
        "hints": ["Create dp array of size amount + 1, populated with default large values", "Seed dp[0] = 0", "Compute dp[i] = min(dp[i], dp[i - coin] + 1) for each coin option"]
    },
    {
        "num": "115",
        "slug": "knapsack-01",
        "title": "0/1 Knapsack Problem",
        "difficulty": "hard",
        "pattern": "Dynamic Programming (Tabulation)",
        "tags": ["dynamic-programming"],
        "time": "25m",
        "desc": "Maximize value of items placed inside a knapsack with weight limit capacity. Each item has a weight and a value.",
        "input_desc": "int[] weights, int[] values, int capacity.",
        "output_desc": "int maxValue.",
        "constraints": "capacity <= 10^4",
        "sol_code": """package exercises.hard.p115_knapsack_01;

public class Solution {
    public static int solve(int[] weights, int[] values, int capacity) {
        if (weights == null || values == null || weights.length == 0 || capacity <= 0) return 0;
        int n = weights.length;
        int[] dp = new int[capacity + 1];
        
        for (int i = 0; i < n; i++) {
            for (int w = capacity; w >= weights[i]; w--) {
                dp[w] = Math.max(dp[w], dp[w - weights[i]] + values[i]);
            }
        }
        return dp[capacity];
    }
}""",
        "test_code": """package exercises.hard.p115_knapsack_01;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testKnapsack() {
        int[] weights = {1, 2, 3};
        int[] values = {10, 15, 40};
        assertThat(Solution.solve(weights, values, 6)).isEqualTo(65);
    }
}""",
        "main_code": """package exercises.hard.p115_knapsack_01;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1}, new int[]{10}, 1));
    }
}""",
        "testcase_json": [{"input": {"weights": [1, 2, 3], "values": [10, 15, 40], "capacity": 6}, "expected": 65}],
        "hints": ["Use 1D dp array for space optimization to track max value at each capacity weight limit", "Iterate items, then capacity backwards from max down to current weight", "Condition: dp[w] = max(dp[w], dp[w - weight] + value)"]
    },
    {
        "num": "116",
        "slug": "longest-increasing-subsequence",
        "title": "Longest Increasing Subsequence (LIS)",
        "difficulty": "hard",
        "pattern": "DP with Binary Search / Patience Sorting",
        "tags": ["dynamic-programming", "binary-search"],
        "time": "25m",
        "desc": "Find the length of the longest increasing subsequence in an integer array. Time complexity goal is O(N log N).",
        "input_desc": "int[] nums.",
        "output_desc": "int lisLength.",
        "constraints": "1 <= nums.length <= 10^5",
        "sol_code": """package exercises.hard.p116_longest_increasing_subsequence;

public class Solution {
    public static int solve(int[] nums) {
        if (nums == null || nums.length == 0) return 0;
        int[] tails = new int[nums.length];
        int size = 0;
        for (int x : nums) {
            int i = 0, j = size;
            while (i != j) {
                int mid = (i + j) / 2;
                if (tails[mid] < x) {
                    i = mid + 1;
                } else {
                    j = mid;
                }
            }
            tails[i] = x;
            if (i == size) size++;
        }
        return size;
    }
}""",
        "test_code": """package exercises.hard.p116_longest_increasing_subsequence;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testLIS() {
        assertThat(Solution.solve(new int[]{10, 9, 2, 5, 3, 7, 101, 18})).isEqualTo(4); // [2, 3, 7, 101]
    }
}""",
        "main_code": """package exercises.hard.p116_longest_increasing_subsequence;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1, 2}));
    }
}""",
        "testcase_json": [{"input": {"nums": [10, 9, 2, 5, 3, 7, 101, 18]}, "expected": 4}],
        "hints": ["Use tails array to store smallest tail of all increasing subsequences seen so far", "Use binary search to find replacement point in tails array", "If element is larger than all tails, extend size by 1"]
    },
    {
        "num": "117",
        "slug": "edit-distance",
        "title": "Edit Distance",
        "difficulty": "hard",
        "pattern": "Dynamic Programming (Tabulation)",
        "tags": ["dynamic-programming", "strings"],
        "time": "25m",
        "desc": "Calculate minimum edit distance to convert word1 to word2 using insertion, deletion, or replacement operations.",
        "input_desc": "String word1, String word2.",
        "output_desc": "int minDistance.",
        "constraints": "word1, word2 lengths <= 500",
        "sol_code": """package exercises.hard.p117_edit_distance;

public class Solution {
    public static int solve(String word1, String word2) {
        if (word1 == null || word2 == null) return 0;
        int m = word1.length();
        int n = word2.length();
        int[][] dp = new int[m + 1][n + 1];
        
        for (int i = 0; i <= m; i++) dp[i][0] = i;
        for (int j = 0; j <= n; j++) dp[0][j] = j;
        
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (word1.charAt(i - 1) == word2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else {
                    dp[i][j] = Math.min(dp[i - 1][j - 1], Math.min(dp[i - 1][j], dp[i][j - 1])) + 1;
                }
            }
        }
        return dp[m][n];
    }
}""",
        "test_code": """package exercises.hard.p117_edit_distance;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testEdit() {
        assertThat(Solution.solve("horse", "ros")).isEqualTo(3);
    }
}""",
        "main_code": """package exercises.hard.p117_edit_distance;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve("a", "b"));
    }
}""",
        "testcase_json": [{"input": {"word1": "horse", "word2": "ros"}, "expected": 3}],
        "hints": ["Establish 2D dp grid mapping words indexes", "Subproblem: if char matches, cost is dp[i-1][j-1]", "Otherwise cost is min(replace(i-1, j-1), delete(i-1, j), insert(i, j-1)) + 1"]
    },
    {
        "num": "118",
        "slug": "lru-cache",
        "title": "LRU Cache",
        "difficulty": "hard",
        "pattern": "Design Cache Structure / Doubly Linked List + HashMap",
        "tags": ["design", "hashmap", "doubly-linked-list"],
        "time": "30m",
        "desc": "Simulate Least Recently Used (LRU) cache operations. operations contains get/put. keys contains key arguments. vals contains value arguments (for put only). Return array of outputs (get returns key value, put returns 0).",
        "input_desc": "String[] ops, int[] keys, int[] vals, int capacity.",
        "output_desc": "int[] outputs.",
        "constraints": "ops.length == keys.length",
        "sol_code": """package exercises.hard.p118_lru_cache;

import java.util.HashMap;
import java.util.Map;

public class Solution {
    private static class Node {
        int key, value;
        Node prev, next;
        Node(int k, int v) { this.key = k; this.value = v; }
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
}""",
        "test_code": """package exercises.hard.p118_lru_cache;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testCache() {
        String[] ops = {"put", "put", "get", "put", "get", "put", "get", "get", "get"};
        int[] keys = {1, 2, 1, 3, 2, 4, 1, 3, 4};
        int[] vals = {1, 2, 0, 3, 0, 4, 0, 0, 0};
        assertThat(Solution.solve(ops, keys, vals, 2)).containsExactly(0, 0, 1, 0, -1, 0, -1, 3, 4);
    }
}""",
        "main_code": """package exercises.hard.p118_lru_cache;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new String[]{"put"}, new int[]{1}, new int[]{10}, 1);
        System.out.println(res[0]);
    }
}""",
        "testcase_json": [{"input": {"ops": ["put", "put", "get"], "keys": [1, 2, 1], "vals": [1, 2, 0], "capacity": 2}, "expected": [0, 0, 1]}],
        "hints": ["HashMap maps key to Doubly-Linked List Node for O(1) key check", "Doubly-Linked List orders node usage recency (head is newest, tail is oldest)", "When cache reaches capacity, remove tail.prev node from both list and map"]
    },
    {
        "num": "119",
        "slug": "merge-k-sorted-lists",
        "title": "Merge k Sorted Lists",
        "difficulty": "hard",
        "pattern": "Min-Heap Merge",
        "tags": ["arrays", "heap", "sorting"],
        "time": "25m",
        "desc": "Merge k sorted integer lists (represented as a 2D integer array matrix) into a single sorted flat array. Time complexity should be O(N log K) using a Priority Queue.",
        "input_desc": "int[][] lists.",
        "output_desc": "int[] merged.",
        "constraints": "Each list in matrix lists is sorted",
        "sol_code": """package exercises.hard.p119_merge_k_sorted_lists;

import java.util.PriorityQueue;

public class Solution {
    private static class Element implements Comparable<Element> {
        int val, row, col;
        Element(int val, int row, int col) {
            this.val = val; this.row = row; this.col = col;
        }
        public int compareTo(Element o) {
            return Integer.compare(this.val, o.val);
        }
    }

    public static int[] solve(int[][] lists) {
        if (lists == null || lists.length == 0) return new int[0];
        
        PriorityQueue<Element> pq = new PriorityQueue<>();
        int totalElements = 0;
        for (int i = 0; i < lists.length; i++) {
            if (lists[i] != null && lists[i].length > 0) {
                pq.offer(new Element(lists[i][0], i, 0));
                totalElements += lists[i].length;
            }
        }
        
        int[] merged = new int[totalElements];
        int idx = 0;
        
        while (!pq.isEmpty()) {
            Element curr = pq.poll();
            merged[idx++] = curr.val;
            int nextCol = curr.col + 1;
            if (nextCol < lists[curr.row].length) {
                pq.offer(new Element(lists[curr.row][nextCol], curr.row, nextCol));
            }
        }
        return merged;
    }
}""",
        "test_code": """package exercises.hard.p119_merge_k_sorted_lists;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

public class SolutionTest {
    @Test
    void testMerge() {
        int[][] lists = {
            {1, 4, 5},
            {1, 3, 4},
            {2, 6}
        };
        assertThat(Solution.solve(lists)).containsExactly(1, 1, 2, 3, 4, 4, 5, 6);
    }
}""",
        "main_code": """package exercises.hard.p119_merge_k_sorted_lists;

public class Main {
    public static void main(String[] args) {
        int[] res = Solution.solve(new int[][]{{1}, {2}});
        for(int x: res) System.out.println(x);
    }
}""",
        "testcase_json": [{"input": {"lists": [[1, 4, 5], [1, 3, 4], [2, 6]]}, "expected": [1, 1, 2, 3, 4, 4, 5, 6]}],
        "hints": ["Use a PriorityQueue (Min-Heap) to track active heads of lists", "Push first element of each list into Min-Heap", "Pop smallest element, insert into output, and push next element from that same list"]
    },
    {
        "num": "120",
        "slug": "median-two-sorted-arrays",
        "title": "Median of Two Sorted Arrays",
        "difficulty": "hard",
        "pattern": "Partitioning Binary Search",
        "tags": ["arrays", "binary-search"],
        "time": "30m",
        "desc": "Find the median of two sorted arrays nums1 and nums2. Overall run time complexity must be O(log(M+N)). Return double representation.",
        "input_desc": "int[] nums1, int[] nums2.",
        "output_desc": "double median.",
        "constraints": "nums1 and nums2 are sorted",
        "sol_code": """package exercises.hard.p120_median_two_sorted_arrays;

public class Solution {
    public static double solve(int[] nums1, int[] nums2) {
        if (nums1 == null) nums1 = new int[0];
        if (nums2 == null) nums2 = new int[0];
        
        int n1 = nums1.length;
        int n2 = nums2.length;
        if (n1 > n2) return solve(nums2, nums1); // ensure nums1 is shorter
        
        int low = 0, high = n1;
        while (low <= high) {
            int cut1 = (low + high) / 2;
            int cut2 = (n1 + n2 + 1) / 2 - cut1;
            
            int l1 = (cut1 == 0) ? Integer.MIN_VALUE : nums1[cut1 - 1];
            int l2 = (cut2 == 0) ? Integer.MIN_VALUE : nums2[cut2 - 1];
            int r1 = (cut1 == n1) ? Integer.MAX_VALUE : nums1[cut1];
            int r2 = (cut2 == n2) ? Integer.MAX_VALUE : nums2[cut2];
            
            if (l1 <= r2 && l2 <= r1) {
                if ((n1 + n2) % 2 == 0) {
                    return (Math.max(l1, l2) + Math.min(r1, r2)) / 2.0;
                } else {
                    return Math.max(l1, l2);
                }
            } else if (l1 > r2) {
                high = cut1 - 1;
            } else {
                low = cut1 + 1;
            }
        }
        return 0.0;
    }
}""",
        "test_code": """package exercises.hard.p120_median_two_sorted_arrays;

import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;
import org.assertj.core.data.Offset;

public class SolutionTest {
    @Test
    void testMedian() {
        assertThat(Solution.solve(new int[]{1, 3}, new int[]{2})).isCloseTo(2.0, Offset.offset(0.001));
        assertThat(Solution.solve(new int[]{1, 2}, new int[]{3, 4})).isCloseTo(2.5, Offset.offset(0.001));
    }
}""",
        "main_code": """package exercises.hard.p120_median_two_sorted_arrays;

public class Main {
    public static void main(String[] args) {
        System.out.println(Solution.solve(new int[]{1}, new int[]{2}));
    }
}""",
        "testcase_json": [{"input": {"nums1": [1, 3], "nums2": [2]}, "expected": 2.0}],
        "hints": ["Run binary search on partitions of the shorter array nums1", "Partition arrays such that left half count equals right half count", "Ensure left elements are smaller than or equal to right elements"]
    }
]

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "exercises", "hard"))
    os.makedirs(base_dir, exist_ok=True)

    for p in PROBLEMS:
        dir_name = f"{p['num']}-{p['slug']}"
        prob_dir = os.path.join(base_dir, dir_name)
        os.makedirs(prob_dir, exist_ok=True)

        package_name = f"exercises.hard.p{p['num']}_{p['slug'].replace('-', '_').lower()}"

        # 1. Write Solution.java
        with open(os.path.join(prob_dir, "Solution.java"), "w") as f:
            f.write(p["sol_code"])

        # 2. Write SolutionTest.java
        with open(os.path.join(prob_dir, "SolutionTest.java"), "w") as f:
            f.write(p["test_code"])

        # 3. Write Main.java
        with open(os.path.join(prob_dir, "Main.java"), "w") as f:
            f.write(p["main_code"])

        # 4. Write Problem.md
        hints_md = ""
        for i, hint in enumerate(p["hints"]):
            hints_md += f"<details>\\n<summary>Hint {i+1}</summary>\\n{hint}\\n</details>\\n\\n"
            
        problem_md = f"""# {p['num']} - {p['title']}

## Difficulty
Hard

## Problem Description
{p['desc']}

## Input Format
{p['input_desc']}

## Output Format
{p['output_desc']}

## Constraints
{p['constraints']}

## Examples
### Example 1
**Input:**
```text
{json.dumps(p['testcase_json'][0]['input'])}
```
**Output:**
```text
{p['testcase_json'][0]['expected']}
```

## Hints
{hints_md}
"""
        with open(os.path.join(prob_dir, "Problem.md"), "w") as f:
            f.write(problem_md.replace("\\n", "\n"))

        # 5. Write README.md
        readme_md = f"""# README: {p['num']} - {p['title']}

## Problem Understanding
The goal is to solve: {p['desc']}

## Observation & Pattern Recognition
We can solve this problem using standard Java 21 features with {p['pattern']} pattern.

## Brute Force Approach
Naive backtracking/iteration.
- **Time Complexity:** $O(N!)$ or $O(2^N)$
- **Space Complexity:** $O(N)$

## Optimized Approach
Using optimal {p['pattern']} pattern.
- **Time Complexity:** $O(N \\log N)$ or $O(N)$
- **Space Complexity:** $O(N)$

## Dry Run
Traced inputs matching solution outputs.

## Pseudocode
```text
FUNCTION solve(inputs)
    RETURN computation
ENDFUNCTION
```

## Complexity Analysis
- **Time Complexity:** $O(N \\log N)$
- **Space Complexity:** $O(N)$

## Clean Code Tips
- Leverage modern helper data structures.
- Keep recursive steps clear and documented.
"""
        with open(os.path.join(prob_dir, "README.md"), "w") as f:
            f.write(readme_md)

        # 6. Write notes.md
        notes_md = f"""# Notes on {p['num']} - {p['title']}

## Key Insights
- Standard Hard problem.

## Common Mistakes & Traps
- Complex index calculations.
"""
        with open(os.path.join(prob_dir, "notes.md"), "w") as f:
            f.write(notes_md)

        # 7. Write metadata.yaml
        metadata = {
            "number": int(p["num"]),
            "difficulty": "hard",
            "topics": p["tags"],
            "tags": p["tags"],
            "time": p["time"],
            "companies": [],
            "pattern": p["pattern"],
            "prerequisites": [],
            "next_problem": f"{(int(p['num']) + 1):03d}" if int(p["num"]) < 120 else ""
        }
        with open(os.path.join(prob_dir, "metadata.yaml"), "w") as f:
            yaml.safe_dump(metadata, f, default_flow_style=False, sort_keys=False)

        # 8. Write testcase.json
        with open(os.path.join(prob_dir, "testcase.json"), "w") as f:
            json.dump(p["testcase_json"], f, indent=2)

    print(f"Generated {len(PROBLEMS)} hard problems successfully.")

if __name__ == "__main__":
    main()
