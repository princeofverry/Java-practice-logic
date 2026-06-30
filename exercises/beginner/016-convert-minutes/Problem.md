# 016 - Convert Minutes

## Difficulty
Beginner

## Problem Description
Convert a duration in minutes to a string format 'Xh Ym'. E.g. 130 -> '2h 10m'. If minutes < 0, return '0h 0m'.

## Input Format
int minutes.

## Output Format
String formatted.

## Constraints
minutes >= -10^6

## Examples
### Example 1
**Input:**
```text
{"minutes": 130}
```
**Output:**
```text
2h 10m
```

## Hints
<details>
<summary>Hint 1</summary>
Divide by 60 to calculate hours
</details>

<details>
<summary>Hint 2</summary>
Modulo by 60 to calculate remaining minutes
</details>

<details>
<summary>Hint 3</summary>
Verify negative duration constraints
</details>


