# T02 · From notebook to src

**Topic:** Week 2 companion slides “Notebook or src? How AI engineers use both”, and the Wk2b Data Toolkit notebook
**Time:** about 45 minutes. **Work:** individual.

**By the end you can**

1. Move working notebook code into a reusable function in `src/`.
2. Import that function back into a notebook and get the same results.
3. Explain when code belongs in a notebook and when it belongs in `src/`.

---

## Before you start

Finish Wk2b Exercises 1 to 4 first, so you know what the cleaning code does.

```powershell
.\.venv\Scripts\Activate.ps1
git switch main
git pull
python tools\get_tutorial.py T02_notebook_to_src
git switch -c t02
```

Write your answers in `ANSWERS.md` in this folder.

---

## Question 1 · Write `src/cleaning.py`

1. Copy the starter file into `src`:

   ```powershell
   copy tutorials\T02_notebook_to_src\cleaning_starter.py src\cleaning.py
   ```

2. Open `src/cleaning.py` and complete the `TODO` parts of `clean_students(df)`. It must do the same job as the **Exercise 4** cell in `notebooks/Wk2b_Data_Toolkit.ipynb`, including the `preferred_language` line, but use the `RULES` dictionary and a loop instead of repeating the same line for each column.
3. Run the file on its own. It should print summary statistics, not an error:

   ```powershell
   python src\cleaning.py
   ```

4. Run the checks:

   ```powershell
   python tutorials\T02_notebook_to_src\check_cleaning.py
   ```

All checks must pass. Paste the output into **Question 1** of `ANSWERS.md`.

> Hint: the worked example slides show most of the pattern. Read each check that fails: it tells you exactly which rule your function breaks.

## Question 2 · Use it in the notebook

1. Open `notebooks/Wk2b_Data_Toolkit.ipynb` with the `.venv` kernel.
2. Add a new code cell near the top, after the import cell, with the path and autoreload lines from the slide “Using src code back in the notebook”.
3. Replace the code in the **Exercise 4** cell with:

   ```python
   from src.cleaning import clean_students
   df_clean = clean_students(df)
   display(df_clean)
   ```

4. Click **Restart**, then **Run All**. Every cell must run with no errors, and the plots in Exercise 5 must look the same as before.

In `ANSWERS.md`, write how many cells ran and say whether the Exercise 5 plots changed.

## Question 3 · Explain it

Answer in your own words in `ANSWERS.md`.

1. Give **two** advantages of having `clean_students` in `src/cleaning.py` instead of in a notebook cell.
2. `check_cleaning.py` can test your `src/cleaning.py`. Why could it **not** test the original Exercise 4 cell in the same way?
3. What does `%autoreload 2` do, and when would you notice the difference?
4. Name **one** piece of work in Wk2b that should **stay** in the notebook, and say why.

## Question 4 · Submit with a pull request

1. Fill in the **AI use declaration** at the end of `ANSWERS.md`.
2. Commit and push your branch. Include `src/cleaning.py` and the notebook:

   ```powershell
   git add src/cleaning.py notebooks tutorials/T02_notebook_to_src
   git commit -m "Complete T02 notebook to src"
   git push -u origin t02
   ```

3. On GitHub, open a pull request from `t02` into `main` of **your own repository**. Complete the checklist and request **siewkienmah** as reviewer.
