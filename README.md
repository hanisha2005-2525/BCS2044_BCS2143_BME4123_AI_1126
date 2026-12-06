# Artificial Intelligence Laboratory · November 2026

**Quest International University** · BCS2044 / BCS2143 / BME4123 Artificial Intelligence
Lecturer: Assoc. Prof. Ir. Ts. Dr. Mah Siew Kien (GitHub: `siewkienmah`)

This is the **lecturer template repository**. You do all your tutorials and laboratory work in **your own private copy** of it, made with **Use this template**. Your lecturer adds new tutorial questions here during the semester, and you pull them into your copy with one command.

> ⚠️ Do not fork or clone this repository to do your work. Create your own repository from the template (step 1 below).

---

## 1. Create your own repository (once)

1. Click **Use this template** › **Create a new repository**.
2. **Owner:** your own GitHub account.
3. **Repository name:** `[course code]-[student ID]`, for example `BCS2143-QIU-202507-001234`.
   Your course code is BCS2044, BCS2143 or BME4123.
4. Choose **Private**.
5. Click **Create repository**.
6. In your new repository, go to **Settings › Collaborators › Add people** and add **`siewkienmah`**.

## 2. Set up your computer (once)

Follow the **QIU AI Lab Student Setup Guide (November 2026)** on eQIU. In short:

```powershell
# Python 3.14 is the course standard
py install 3.14
py -V:3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python src\environment_check.py
```

Expected message: `AI laboratory environment is ready.`

## 3. Get a new tutorial when your lecturer releases it

```powershell
python tools\get_tutorial.py            # lists the tutorials available
python tools\get_tutorial.py T01_search # copies T01_search into your repository
```

The script only adds files you do not have yet. It never overwrites your work.

## 4. Work on a tutorial and submit it

```powershell
git switch main
git pull
git switch -c t01                       # one branch per tutorial
# answer the questions, run the checks, save
git add .
git commit -m "Answer T01 questions 1 to 3"
git push -u origin t01
```

Then on GitHub open a **pull request** from `t01` into `main` of **your own repository**, fill in the checklist and request **`siewkienmah`** as reviewer. The pull request is your submission.

GitHub then checks your submission automatically. It runs the tutorial's `check_*.py` files, checks that you ticked a box in the AI use declaration, and makes sure no `.venv`, `.env` or very large file is included. After a minute or two the pull request shows a green tick ✅ or a red cross ❌. On a red cross, click **Details** to see what failed, fix it, then commit and push again; the checks run again on their own. You can run the same checks on your computer first:

```powershell
python tools\check_submission.py
```

## 5. Using GitHub Copilot (free)

Sign in to GitHub in VS Code to use **Copilot Free**. It includes a monthly allowance of code completions and a smaller allowance of chat messages, so use chat for learning, not for every line.

This repository includes `.github/copilot-instructions.md`, which asks Copilot to **explain before it writes code**, keep solutions at undergraduate level and use the course packages.

Course rules:

- You may use Copilot to understand, plan, debug and improve your code.
- You must understand and be able to explain every line you submit.
- Declare how you used AI in each tutorial's `ANSWERS.md` and in the pull request.
- Never paste passwords, API keys or other students' work into Copilot.

## Repository layout

| Folder or file | What it holds |
|---|---|
| `tutorials/` | One folder per tutorial: `QUESTIONS.md`, starter code, checks and `ANSWERS.md` |
| `notebooks/` | Laboratory notebooks run in class |
| `data/` | Datasets used by the notebooks and tutorials |
| `src/environment_check.py` | Checks that Python 3.14 and the packages are installed in `.venv` |
| `tools/get_tutorial.py` | Copies newly released tutorials from the lecturer template |
| `tools/check_submission.py` | Runs the same checks as the pull request, on your computer |
| `.github/` | Copilot instructions, the pull request checklist and the automatic checks (`workflows/`) |
| `.env.example` | Template for API keys. Copy to `.env`, which is never committed |

Do not commit `.venv`, `.env`, passwords, tokens, API keys or large datasets.
