package exercises.beginner.p029_passing_grade;

public class Solution {
  public static boolean solve(double score, double attendancePct) {
    return score >= 70.0 && attendancePct >= 80.0;
  }
}
