# Technical & Behavioral Interview Guide

Succeeding in technical interviews requires a balance of algorithmic proficiency, communication skills, architectural understanding, and behavioral alignment.

---

## The Coding Interview Lifecycle

```text
 00m-05m: Listen & Clarify Constraints
 05m-15m: Propose Multiple Solutions & State Big-O Trade-offs
 15m-20m: Dry Run with a Trace Table
 20m-35m: Write Clean, Modular Code
 35m-40m: Dry Run Again, Test Edge Cases, Refactor
```

### Phase 1: Listen & Clarify Constraints (First 5 Minutes)
Never start coding immediately. It signals rash decision-making.
*   **Ask Clarifying Questions**:
    *   "Can the input array contain negative numbers?"
    *   "Is the input sorted?"
    *   "What are the bounds of the input size $N$? ($N \le 10^3$ vs $N \le 10^6$ changes target time complexity)."
    *   "How should we handle empty or null inputs?"

### Phase 2: Design and Compare Approaches (10 Minutes)
*   State the brute force approach first. Calculate its Big-O complexity.
*   Propose the optimal approach. Contrast it against the brute force.
*   **Write down the proposed Big-O** in comments before typing code:
    ```text
    // Brute Force: O(N^2) Time, O(1) Space
    // Optimized (HashMap): O(N) Time, O(N) Space
    ```

### Phase 3: Live Coding (15 Minutes)
*   **Think Out Loud**: Explain your choice of data structures and logic. The interviewer needs to follow your thought process.
*   Write standard, clean Java: Use modern features (e.g., Records for state containers) and readable variable names.
*   Handle edge cases first (Guard Clauses).

### Phase 4: Verification and Edge Testing (5 Minutes)
*   Trace through your code line-by-line using a small, valid input.
*   Check extreme edge cases: single element, all duplicates, negative numbers, potential integer overflow.

---

## Managing Follow-Up Scenarios

Interviewers often push limits by changing constraints once a problem is solved. Be prepared to answer:
1.  **Scale/Memory Constraints**: *"What if the input array contains 10 billion integers and cannot fit in memory?"*
    *   **Response**: Recommend external sorting (Merge Sort), chunking the data, or using streaming APIs.
2.  **Read vs. Write Optimizations**: *"What if this operation is executed 1 million times per second but updates only happen once a day?"*
    *   **Response**: Propose caching strategies, precomputing prefixes/results, or trading write-time performance for $O(1)$ read lookups.

---

## Behavioral Interviews: The STAR Framework

When answering behavioral questions (e.g., *"Tell me about a time you resolved a major bug under pressure"*), structure your response using the STAR method:

*   **Situation**: Describe the context. Keep it brief.
*   **Task**: Explain the challenge and your specific responsibility.
*   **Action**: Detail the steps you took to address the problem. Emphasize *your* actions, not just the team's.
*   **Result**: Share the quantifiable outcome (e.g., "Reduced CPU usage by 30%", "Prevented a release delay of 2 weeks").

### Principal Engineer Qualities to Highlight
*   **Systemic Trade-offs**: Emphasize how you choose between performance, maintainability, and delivery speed.
*   **Mentorship & Influence**: Describe how you guide junior engineers and drive technical consensus without authority.
*   **Post-Mortems**: Frame past failures as constructive learning experiences that resulted in architectural improvements.
