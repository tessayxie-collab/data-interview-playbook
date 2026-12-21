# The Data Interview Playbook: subscriber assets

Assets for the Diving Into Data series on data interviews, one per round.

| Part | Round | Asset |
|---|---|---|
| 1 | SQL technical screen | SQL Interview Coach: a placement test, a prep plan and mock SQL interviews. Two formats: [`portable/sql-interview-coach.md`](portable/sql-interview-coach.md) for any AI chat (ChatGPT, Gemini, Claude...) and [`sql-interview-coach/`](sql-interview-coach/) as a Claude skill |

## Source of truth

Edit `sql-interview-coach/` only. Then rebuild the portable file:

```sh
python3 scripts/build_portable.py
```

## Building the Claude skill zip

```sh
zip -r sql-interview-coach.zip sql-interview-coach
```

Readers install the zip in Claude under Plugins > Add > Upload plugin.
