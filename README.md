# The Data Interview Playbook: subscriber assets

Assets for the Diving Into Data series on data interviews, one per round.

| Part | Round | Asset |
|---|---|---|
| 1 | SQL and Python technical screen | SQL and Python Interview Coach: intake, a placement test, a prep plan and mock questions with business judgment calls, for SQL, Python (pandas) or both. Two formats: [`portable/sql-python-interview-coach.md`](portable/sql-python-interview-coach.md) for any AI chat (ChatGPT, Gemini, Claude...) and [`sql-python-interview-coach/`](sql-python-interview-coach/) as a Claude skill |

## Source of truth

Edit `sql-python-interview-coach/` only. Then rebuild the portable file:

```sh
python3 scripts/build_portable.py
```

## Building the Claude skill zip

```sh
zip -r sql-python-interview-coach.zip sql-python-interview-coach
```

Readers install the zip in Claude under Plugins > Add > Upload plugin.
