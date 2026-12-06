# Lecturer guide: releasing tutorials

This template is public so that every student can use **Use this template**. Students work in their own private copies. Never put solutions in this repository.

## Release a new tutorial

1. Create a folder `tutorials/Tnn_short_name/` (for example `tutorials/T01_search/`) containing:
   - `QUESTIONS.md` with the questions
   - starter files (`.py` or `.ipynb`) with `TODO` parts
   - optional `check_*.py` files that print PASS or FAIL
   - `ANSWERS.md` with headings for each question and the AI use declaration table (copy it from `T00_getting_started/ANSWERS.md`)
2. Commit and push to `main` of this repository. You can also upload the folder on the GitHub website with **Add file › Upload files**.
3. Tell students on eQIU:

```powershell
git switch main
git pull
python tools\get_tutorial.py Tnn_short_name
git switch -c tnn
```

`get_tutorial.py` copies only files the student does not have, so later corrections to `QUESTIONS.md` reach students only if they delete their copy first. Announce corrections on eQIU.

## Automatic pull request checks

`.github/workflows/check-submission.yml` runs in each student's repository whenever they open or update a pull request into `main`. It calls `tools/check_submission.py`, which, for every tutorial folder the pull request changes:

- runs every `check_*.py` in that folder (so each checker must exit with code 1 when anything fails, as the current ones do)
- checks that a box is ticked under **AI use declaration** in `ANSWERS.md`

It also fails if the pull request adds `.venv`, `venv`, `__pycache__`, `.ipynb_checkpoints`, a `.env` file or any file larger than 5 MB. The results appear as a green tick or red cross on the pull request, with a table under **Checks › Summary**. The workflow does not run in this template repository, where the starter code is unfinished.

Treat the result as feedback, not proof: students can edit the checkers or the workflow in their own repository. Look at the code during review as usual.

Students who created their repository before the checks were added need to fetch them once. Post this on eQIU:

```powershell
git switch main
git pull
git fetch course
git checkout course/main -- .github/workflows/check-submission.yml tools/check_submission.py tools/get_tutorial.py
git commit -m "Add automatic submission checks"
git push
```

After that, `get_tutorial.py` keeps these three files up to date by itself. If `git push` is refused with a message about the `workflow` scope, the student is using a personal access token without that scope: sign in again through VS Code or Git Credential Manager, or create a token that includes **workflow**.

## Marking

- Each submission is a pull request in the student's private repository, with you requested as reviewer.
- Check the automatic checks result first. A red cross means a checker failed, the AI declaration is not ticked, or a file that should not be committed was added.
- Use **Files changed** to comment on lines, then **Review changes › Approve** or **Request changes**.
- The commit history shows how the work developed.

## Copilot

`.github/copilot-instructions.md` asks Copilot Chat in VS Code to explain before coding, give hints first for tutorial questions, and remind students to declare AI use. Students can still ask for full solutions, so assess understanding through the written explanations and short in-class questions.
