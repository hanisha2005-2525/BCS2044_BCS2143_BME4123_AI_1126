# T03 · An agent that remembers between runs

**Topic:** Week 1a model-based agents (slide 22) and T01 Question 3, with Wk2a sections 3 and 4 (dictionaries, sets and file I/O)
**Time:** about 30 minutes. **Work:** individual. You may discuss with your neighbour, but write your own answers.

**By the end you can**

1. Save an agent's internal state to a JSON file and load it again on the next run.
2. Compare two snapshots of the world and list what changed.
3. Explain why an agent that runs, stops and runs again needs memory outside the program.

---

## The story

A small car park has six bays, `B1` to `B6`. Every hour a sensor system writes one reading, and our agent runs **once**: it reads the latest reading, updates the sign at the entrance (`3 FREE`, `1 FREE`, `FULL`) and stops. The program is **not** running in between.

The model-based vacuum agent in T01 kept its memory in `self.state`. That memory disappears the moment the program stops. This agent keeps its memory in a file, `parking_memory.json`, so the next run knows what the car park looked like last time.

The four readings in `readings/` are the sensor files for 8, 9, 10 and 11 am.

---

## Before you start (1 minute)

```powershell
.\.venv\Scripts\Activate.ps1
git switch main
git pull
python tools\get_tutorial.py T03_agent_memory
git switch -c t03
```

Write your answers in `ANSWERS.md` in this folder.

---

## Question 1 · Complete the memory functions (15 minutes)

Open `parking_agent.py`. Read the `run` function at the bottom first: it shows the five steps of one run. Then complete the three functions marked `TODO`:

1. `load_memory(path)` returns the saved snapshot, or `None` if the file does not exist yet.
2. `save_memory(path, snapshot)` writes the snapshot to the file as JSON.
3. `diff(old, new)` returns a list of `(bay, old_status, new_status)` for every bay that changed, sorted by bay name. The docstring lists the rules.

Check your code:

```powershell
python tutorials\T03_agent_memory\check_parking_agent.py
```

All checks must pass. Paste the output into **Question 1** of `ANSWERS.md`.

> Hint: `load_memory` and `save_memory` use `with open(...)` exactly as in Wk2a section 4, plus `json.load` and `json.dump`. For `diff`, loop over `sorted(new["bays"])` and use `old_bays.get(bay)`.
> You may ask Copilot Chat for a **hint**. Declare it in the AI use table.

## Question 2 · Run the agent hour by hour (6 minutes)

Run the agent four times, once per reading, **in order**:

```powershell
python tutorials\T03_agent_memory\parking_agent.py tutorials\T03_agent_memory\readings\run1.json
python tutorials\T03_agent_memory\parking_agent.py tutorials\T03_agent_memory\readings\run2.json
python tutorials\T03_agent_memory\parking_agent.py tutorials\T03_agent_memory\readings\run3.json
python tutorials\T03_agent_memory\parking_agent.py tutorials\T03_agent_memory\readings\run4.json
```

Paste the four outputs into `ANSWERS.md`. Then open `parking_memory.json` and answer:

1. Which reading does the memory file hold now?
2. Run `run4.json` a **second** time. What does the agent print, and why?

## Question 3 · Explain it (8 minutes)

Answer in your own words in `ANSWERS.md`.

1. The program stops after every run. Where does the agent's internal state live between runs, and why could T01's `self.state` not do this job?
2. In the 10 am run, two bays changed but the sign stayed the same. Give **one** reason why the agent should still record the changes.
3. Suppose the 12 pm reading says **all six** bays changed at once, at a time when the car park is usually quiet. Should the agent trust it and save it as its memory? Name **one** check it could do first, and what it should do if the check fails.
4. Is this a simple reflex agent or a model-based agent? Give one line of evidence from the code.

---

## Submit (by the end of class)

```powershell
git add tutorials/T03_agent_memory
git commit -m "Answer T03 agent memory"
git push -u origin t03
```

1. On GitHub, open a pull request from `t03` into `main` of **your own repository** and request **siewkienmah** as reviewer.
2. On eQIU, submit the **pull request link** and the **ZIP downloaded from GitHub** (t03 branch › Code › Download ZIP), renamed `[course code]-[student ID]-T03.zip`.
