package exercises.hard.p108_word_search_ii;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import org.junit.jupiter.api.Test;

public class SolutionTest {
  @Test
  void testWords() {
    char[][] board = {
      {'o', 'a', 'a', 'n'},
      {'e', 't', 'a', 'e'},
      {'i', 'h', 'k', 'r'},
      {'i', 'f', 'l', 'v'}
    };
    String[] words = {"oath", "pea", "eat", "rain"};
    List<String> res = Solution.solve(board, words);
    assertThat(res).containsExactlyInAnyOrder("oath", "eat");
  }
}
