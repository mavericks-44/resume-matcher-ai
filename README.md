# Resume Matcher AI

Matches candidates to jobs. Week 1: a reproducible synthetic dataset.
No API keys needed. Commands are for Windows PowerShell.

## Setup

1. Install the dependencies:

```
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

2. Generate the data:

```
.\.venv\Scripts\python src/matcher/data_gen.py
```

3. Run the tests:

```
.\.venv\Scripts\python -m pytest
```