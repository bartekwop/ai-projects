"""Sales pipeline as a state machine: every lead has one status and one next step (fictional companies)."""

NEXT = {
    "new": "research the company, write one hypothesis",
    "contacted": "follow up after 3 working days",
    "replied": "propose a 20-minute call",
    "call_booked": "prepare discovery questions",
    "lost": "note the reason, revisit in 90 days",
}
NEXT_PL = {
    "new": "sprawdzić firmę, zapisać jedną hipotezę",
    "contacted": "przypomnieć się po 3 dniach roboczych",
    "replied": "zaproponować 20 minut rozmowy",
    "call_booked": "przygotować pytania na discovery",
    "lost": "zapisać powód, wrócić za 90 dni",
}

SAMPLE = [("Acme Logistics", "new"), ("Northwind Health", "replied"),
          ("Bluepeak Fintech", "contacted"), ("Initech Retail", "call_booked")]


def next_step(status, lang="en"):
    table = NEXT_PL if lang == "pl" else NEXT
    if status not in table:
        raise ValueError(f"unknown status: {status}")
    return table[status]


def run(lang):
    head = "Pipeline (fictional companies):" if lang == "en" else "Lejek (fikcyjne firmy):"
    return "\n".join([head] + [f"  {c:<18} {s:<12} -> {next_step(s, lang)}" for c, s in SAMPLE])
