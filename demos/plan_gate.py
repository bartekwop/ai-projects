"""Agent + reviewer + gate: a task is done only with evidence, and two failed reviews mean a loop."""

MAX_ATTEMPTS = 2


MSG = {
    "en": {"evidence": "marked done without evidence",
           "loop": "{n} failed reviews, this is a loop: set 'blocked' and ask a human",
           "progress": "run ended with the task still in progress",
           "criteria": "no acceptance criteria, a reviewer cannot judge it"},
    "pl": {"evidence": "oznaczone jako zrobione bez dowodu",
           "loop": "{n} nieudane kontrole, to pętla: ustaw 'zablokowane' i zapytaj człowieka",
           "progress": "przebieg skończył się z zadaniem w toku",
           "criteria": "brak kryteriów, kontroler nie ma czego sprawdzić"},
}


def check(task, lang="en"):
    """Return a list of problems that should block a commit."""
    m, problems, tid = MSG[lang], [], task["id"]
    if task["status"] == "done" and not task.get("evidence"):
        problems.append(f"{tid}: {m['evidence']}")
    if task["status"] == "in_review" and task.get("attempts", 0) >= MAX_ATTEMPTS:
        problems.append(f"{tid}: " + m["loop"].format(n=task["attempts"]))
    if task["status"] == "in_progress":
        problems.append(f"{tid}: {m['progress']}")
    if not task.get("criteria"):
        problems.append(f"{tid}: {m['criteria']}")
    return problems


SAMPLE = [
    {"id": "t-1", "status": "done", "criteria": ["file exists"], "evidence": "commit abc123"},
    {"id": "t-2", "status": "done", "criteria": ["tests pass"]},
    {"id": "t-3", "status": "in_review", "criteria": ["matches source"], "attempts": 2},
    {"id": "t-4", "status": "todo", "criteria": []},
]

TEXT = {
    "en": ("Plan gate on 4 sample tasks:", "Gate: commit blocked", "Gate: OK"),
    "pl": ("Bramka planu na 4 przykładowych zadaniach:", "Bramka: commit zablokowany", "Bramka: OK"),
}


def run(lang):
    head, blocked, ok = TEXT[lang]
    out = [head]
    problems = [p for t in SAMPLE for p in check(t, lang)]
    out += [f"  - {p}" for p in problems]
    out.append(blocked if problems else ok)
    return "\n".join(out)
