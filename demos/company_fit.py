"""Ideal customer profile fit: score fictional companies and keep the best for this week's batch."""

ICP = {"industry": {"logistics", "fintech", "health"}, "min_people": 50, "max_people": 1000}
SIGNAL_POINTS = {"hiring engineers": 2, "new funding": 2, "new product": 1, "expansion": 1}

SAMPLE = [
    {"name": "Acme Logistics", "industry": "logistics", "people": 320, "signals": ["hiring engineers"]},
    {"name": "Tiny Bakery", "industry": "food", "people": 8, "signals": []},
    {"name": "Northwind Health", "industry": "health", "people": 900, "signals": ["new funding", "expansion"]},
    {"name": "Bluepeak Fintech", "industry": "fintech", "people": 40, "signals": ["new product"]},
    {"name": "Umbrella Retail", "industry": "retail", "people": 5000, "signals": ["new funding"]},
]


def score(c):
    if c["industry"] not in ICP["industry"]:
        return 0
    s = 2
    s += 2 if ICP["min_people"] <= c["people"] <= ICP["max_people"] else 0
    return s + sum(SIGNAL_POINTS.get(x, 0) for x in c["signals"])


def batch(companies, size=3, threshold=4):
    ranked = sorted(companies, key=score, reverse=True)
    return [c for c in ranked if score(c) >= threshold][:size]


def run(lang):
    head = "This week's batch (fictional companies):" if lang == "en" else "Partia na ten tydzień (fikcyjne firmy):"
    rows = [f"  {c['name']:<18} score {score(c)}  {', '.join(c['signals']) or '-'}" for c in batch(SAMPLE)]
    return "\n".join([head] + rows)
