# 036 - Convert Days

## Difficulty
Beginner

## Problem Description
Convert a total number of days into years, months, and days. Assume 1 year = 365 days, and 1 month = 30 days. Return as an integer array: [years, months, days].

## Input Format
int totalDays.

## Output Format
int[] containing [years, months, days].

## Constraints
totalDays >= 0

## Examples
### Example 1
**Input:**
```text
{"totalDays": 400}
```
**Output:**
```text
[1, 1, 5]
```

## Hints
<details>
<summary>Hint 1</summary>
Determine years by dividing by 365
</details>

<details>
<summary>Hint 2</summary>
Use modulo 365 to find remaining days
</details>

<details>
<summary>Hint 3</summary>
Divide remainder by 30 to determine months
</details>


