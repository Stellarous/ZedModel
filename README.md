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
