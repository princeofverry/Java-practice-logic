# 006 - Temperature Conversion

## Difficulty
Beginner

## Problem Description
Convert Celcius to Fahrenheit, Reamur, and Kelvin. Return them as a double array [fahrenheit, reamur, kelvin]. Formulas: F = (C * 9/5) + 32, R = C * 4/5, K = C + 273.15.

## Input Format
double celsius.

## Output Format
double[] containing [fahrenheit, reamur, kelvin].

## Constraints
celsius >= -273.15

## Examples
### Example 1
**Input:**
```text
{"celsius": 100.0}
```
**Output:**
```text
[212.0, 80.0, 373.15]
```

## Hints
<details>
<summary>Hint 1</summary>
Double math division is needed (use 9.0/5.0 instead of 9/5)
</details>

<details>
<summary>Hint 2</summary>
Celsius temperature can go below zero
</details>

<details>
<summary>Hint 3</summary>
Verify formulas and scale conversion factors
</details>


