# Tutorials

Each tutorial has its own folder, for example `T00_getting_started` or `T01_search`.

| File | Who writes it | Purpose |
|---|---|---|
| `QUESTIONS.md` | Lecturer | The questions. Do not edit. |
| `*.py` or `*.ipynb` starter files | Lecturer, then you | Code with `TODO` parts for you to complete |
| `check_*.py` | Lecturer | Run it to check your code: `python tutorials/<name>/check_<x>.py` |
| `ANSWERS.md` | You | Written answers, test output and your AI use declaration |

## Getting a new tutorial

New tutorials are added to the lecturer template during the semester. Copy one into your repository with:

```powershell
python tools\get_tutorial.py            # list what is available
python tools\get_tutorial.py T01_search # copy one tutorial
```

## Submitting

Work on a branch named after the tutorial (for example `t01`), push it, and open a pull request into `main` of your own repository with `siewkienmah` as reviewer. The pull request checklist tells you what to include.

GitHub runs the checks automatically on your pull request and shows a green tick or red cross. Run them yourself first with `python tools\check_submission.py`.
