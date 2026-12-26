"""Build the platform-agnostic single-file version of the SQL and Python Interview Coach.

Usage: python3 scripts/build_portable.py
Writes portable/sql-python-interview-coach.md from sql-python-interview-coach/ (the Claude skill is the source of truth).
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
src = root / "sql-python-interview-coach"
parts = [  # (file, appendix title)
    ("placement-test.md", "Appendix A: Placement test"),
    ("business-judgment.md", "Appendix B: Business judgment calls"),
    ("plan-templates.md", "Appendix C: Prep plan templates"),
    ("topic-map.md", "Appendix D: SQL topic map"),
    ("python-topic-map.md", "Appendix E: Python topic map"),
    ("company-datasets.md", "Appendix F: Company-style datasets"),
    ("question-bank.md", "Appendix G: SQL question bank"),
    ("python-question-bank.md", "Appendix H: Python question bank"),
]
names = {f: t for f, t in parts}

def link(text):
    text = re.sub(r"`references/([\w-]+\.md)`", lambda m: f"**{names[m.group(1)]}**", text)
    text = re.sub(r"`([\w-]+\.md)`", lambda m: f"**{names.get(m.group(1), 'the instructions above')}**", text)
    return text.replace("(see SKILL.md)", "(see the grading rubric in the instructions)")

skill = (src / "SKILL.md").read_text()
body = skill.split("---", 2)[2].strip()
body = re.sub(r"^(##+) ", r"#\1 ", link(body), flags=re.M).replace("# SQL and Python Interview Coach", "## Instructions for the AI", 1)

header = """# SQL and Python Interview Coach

*From Diving Into Data, The Data Interview Playbook, Part 1. Works with any AI chat assistant: ChatGPT, Gemini, Claude, Copilot and others.*

## How to use this file

Pick one:

1. **Upload it (best).** Start a new chat, attach this file, and type: "Follow the instructions in this file. Start the interview coach."
2. **Make it permanent.** Add this file to a ChatGPT Project or custom GPT, a Gemini Gem, or a Claude Project as its knowledge file. Set the instructions to: "Follow the attached interview coach file." Then come back to that same project each day.
3. **Paste it.** Copy everything below this section into a new chat as your first message.

Your AI will ask a few questions, give you a short placement test, build a prep plan and run mock interviews. Keep using the same chat so it remembers your progress. If you start a new chat, paste your plan and mistakes log back in.

---

"""
out = [header, body]
for f, title in parts:
    text = (src / "references" / f).read_text().strip()
    text = re.sub(r"^# .*\n", "", text, count=1)
    text = re.sub(r"^(##+) ", r"#\1 ", text, flags=re.M)
    out.append(f"\n\n---\n\n## {title}\n\n" + link(text))

dest = root / "portable" / "sql-python-interview-coach.md"
dest.parent.mkdir(exist_ok=True)
dest.write_text("".join(out) + "\n")
print(dest, len(dest.read_text()), "chars")
