# T02 · Answers

**Name: Hanishadeep Kaur**
**Student ID: QIU-202504-008057**
**Course code: BCS2143**

## Question 1 · Check results

PASS  Importing src.cleaning prints nothing
PASS  Returns a pandas DataFrame
PASS  The original DataFrame is unchanged
PASS  Same rows and columns as the input
PASS  age: no missing values left
PASS  age: every value is between 15 and 80
PASS  age: valid values are kept
PASS  age: invalid or missing values become the median (21.5)
PASS  hours_studied: no missing values left
PASS  hours_studied: every value is between 0 and 24
PASS  hours_studied: valid values are kept
PASS  hours_studied: invalid or missing values become the median (5.0)
PASS  exam_score: no missing values left
PASS  exam_score: every value is between 0 and 100
PASS  exam_score: valid values are kept
PASS  exam_score: invalid or missing values become the median (69.0)
PASS  preferred_language: missing values become 'Not stated'

17 of 17 checks passed.

## Question 2 · Using it in the notebook

- Number of cells that ran after Restart and Run All: 23 
- Did the Exercise 5 plots change? 
No, the exercise 5 plots looked identical to before, confirming that clean_students(df) from src/cleaning.py produces the same cleaned DataFrame as the original Exercise 4 cell.

## Question 3 · Explain it

1. Two advantages of having `clean_students` in `src/cleaning.py`:

   First of all, it is reusable for any notebook or script can import clean_students without copying and pasting the cleaning code. Moreover, it is easier to maintain, track with Git and test automatically in a plain .py file than inside a notebook cell.

2. Why `check_cleaning.py` could not test the original Exercise 4 cell in the same way:

   A Jupyter notebook (.ipynb) stores code inside JSON cells rather than as a standard importable Python module. Because of this, an external script like check_cleaning.py cannot simply import clean_students from a notebook cell to run automated tests on it.

3. What `%autoreload 2` does, and when you would notice the difference:

   %autoreload 2 automatically reloads all imported .py modules (such as src/cleaning.py) before executing every cell in the notebook. You notice the difference when you edit and save src/cleaning.py and re-run a notebook cell—the updated code takes effect immediately without needing to restart the Jupyter kernel.

4. One piece of Wk2b work that should stay in the notebook, and why:

   The data exploration and visualisations in Exercise 5 should stay in the notebook. Notebooks are designed for interactive analysis, displaying charts inline, and combining visual outputs with written explanations.

---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|Q1|Gemini|Asked how to complete clean_students(df) using the RULES loop|an python src\cleaning.py and check_cleaning.py and verified all 17 checks passed|
|Q2–Q3|Gemini|Asked for guidance on the notebook autoreload cell and explanations for Q3|Updated the notebook, ran Restart & Run All, and reviewed all answers in ANSWERS.md|
