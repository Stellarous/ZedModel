# General notes on python projects (work flow):
1. Create root directory
2. Create `README.md` file.
3. Initialize Git using `git init`.
4. Create a `.gitignore` file.
5. set up python environment using `venv`.
6. Activate environment every time a terminal session starts.
7. IMPORTANT: mention env files name in `.gitignore`.
8. Set up the structure of the modilar project.
9. Download python dependencies and `freeze > requirements.txt`.
10. Git add and Git commit everything -except venv.


## Python CLARION project structure:

```text
cognitive_social_sim/
├── core/
│   ├── __init__.py
│   ├── agent.py          # Base Agent class
│   ├── environment.py    # Simulation environment
│   └── interaction.py    # Handles agent-agent interactions
├── cognition/
│   ├── __init__.py
│   └── clarion_wrapper.py # Wrapper for pyClarion agent assembly
├── scenarios/
│   ├── __init__.py
│   └── ultimatum_game.py  # Specific scenario logic
├── utils/
│   ├── __init__.py
│   └── helpers.py        # General helper functions
├── main.py               # Main simulation runner
└── requirements.txt
```

## Python environment structure:

```text
my_project/                <-- This is your ROOT directory
├── .venv/                 <-- The environment folder (lives here)
├── src/                   <-- Your actual Python code
├── tests/                 <-- Test files
├── .gitignore             <-- THIS IS A FILE, not a folder
├── requirements.txt       <-- Your dependency list
└── README.md
```
