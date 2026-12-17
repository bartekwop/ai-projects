"""Which day and format work: median reach on sample posts (fictional numbers)."""
from statistics import median
from collections import defaultdict

SAMPLE = [  # (weekday, format, reach)
    ("Tue", "carousel", 5200), ("Tue", "photo", 3100), ("Thu", "carousel", 6100),
    ("Thu", "reel", 1900), ("Mon", "reel", 1200), ("Sat", "photo", 2400),
    ("Tue", "carousel", 4700), ("Thu", "photo", 3900), ("Sun", "reel", 900),
]


def medians(posts, key):
    groups = defaultdict(list)
    for day, fmt, reach in posts:
        groups[day if key == "day" else fmt].append(reach)
    return dict(sorted(((k, median(v)) for k, v in groups.items()), key=lambda kv: -kv[1]))


TEXT = {
    "en": ("Median reach by day:", "Median reach by format:", "Next experiment (one variable): same carousel, Tuesday vs Saturday."),
    "pl": ("Mediana zasięgu według dnia:", "Mediana zasięgu według formatu:", "Następny eksperyment (jedna zmienna): ta sama karuzela, wtorek kontra sobota."),
}


def run(lang):
    a, b, c = TEXT[lang]
    out = [a] + [f"  {k}: {v:.0f}" for k, v in medians(SAMPLE, "day").items()]
    out += [b] + [f"  {k}: {v:.0f}" for k, v in medians(SAMPLE, "format").items()]
    return "\n".join(out + [c])
