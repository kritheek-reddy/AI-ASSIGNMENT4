# Question 4: Cryptarithmetic Puzzle (CSP)

## Overview
This repository contains a Python implementation of the classic crypt-analysis puzzle **TWO + TWO = FOUR** (commonly referenced as Figure 5.2a in standard Artificial Intelligence textbooks like Russell & Norvig). 

The problem is solved by modeling it as a formal **Constraint Satisfaction Problem (CSP)** and using a **Backtracking Search** algorithm to find the correct numerical values for each letter.

## Problem Formulation (CSP)
* **Variables:** The unique letters in the puzzle: `['T', 'W', 'O', 'F', 'U', 'R']`.
* **Domains:** * Letters `T` and `F` (leading digits) have a domain of `[1, 2, 3, 4, 5, 6, 7, 8, 9]`.
  * All other letters have a domain of `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`.
* **Constraints:**
  1. **AllDiff Constraint:** No two distinct letters can share the same digit.
  2. **Mathematical Constraint:** The equation `(T*100 + W*10 + O) * 2 == (F*1000 + O*100 + U*10 + R)` must be logically true.

## Prerequisites
To run this code, you only need Python installed on your machine.
* **Python version:** Python 3.6 or higher.
* **Dependencies:** None. This script uses only standard built-in Python libraries.

## How to Run

**Step 1: Save the code**
Ensure the python script is saved on your computer. For example, name it `4_cryptarithmetic_csp.py`.

**Step 2: Open your terminal or command prompt**
Navigate to the directory where you saved the file. For example:
```bash
cd path/to/your/folder
