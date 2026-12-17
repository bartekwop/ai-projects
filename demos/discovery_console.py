"""Live discovery console: agenda coverage, client objections and one hint, on a sample call transcript."""

AGENDA = {
    "current process": ["today we", "currently", "our process", "right now we"],
    "pain and cost": ["takes us", "costs", "too slow", "problem", "manual"],
    "decision makers": ["decide", "board", "cto", "sign off", "approval"],
    "timeline": ["by q", "deadline", "next quarter", "this year", "launch"],
    "budget": ["budget", "price", "invest", "spend"],
}
OBJECTIONS = {
    "price": ["too expensive", "cheaper", "budget is tight"],
    "timing": ["not now", "maybe next year", "too busy"],
    "trust": ["tried before", "didn't work", "not sure you"],
}
HINTS = {
    "en": {"price": "Ask what the current manual process costs per month before you talk about price.",
           "timing": "Ask what happens if nothing changes for six months.",
           "trust": "Ask what went wrong last time and what would make this different.",
           "missing": "Not covered yet: {items}. Ask about it before the call ends."},
    "pl": {"price": "Zanim padnie cena, zapytaj, ile miesięcznie kosztuje ich obecny ręczny proces.",
           "timing": "Zapytaj, co się stanie, jeśli przez pół roku nic się nie zmieni.",
           "trust": "Zapytaj, co nie zadziałało ostatnio i co musiałoby być inaczej tym razem.",
           "missing": "Jeszcze nieomówione: {items}. Dopytaj, zanim rozmowa się skończy."},
}

SAMPLE = [
    "Client: Right now we do all reporting by hand in spreadsheets.",
    "Client: It takes us about two days every month, and errors are a problem.",
    "Client: Honestly, we tried before with another vendor and it didn't work.",
    "Client: Our CTO would sign off on anything technical.",
]


def analyse(lines):
    text = " ".join(lines).lower()
    covered = [k for k, keys in AGENDA.items() if any(x in text for x in keys)]
    missing = [k for k in AGENDA if k not in covered]
    objections = [k for k, keys in OBJECTIONS.items() if any(x in text for x in keys)]
    return covered, missing, objections


LABELS_PL = {"current process": "obecny proces", "pain and cost": "problem i koszt", "decision makers": "kto decyduje",
             "timeline": "termin", "budget": "budżet", "price": "cena", "timing": "czas", "trust": "zaufanie"}


def run(lang):
    covered, missing, objections = analyse(SAMPLE)
    if lang == "pl":
        covered, missing = [LABELS_PL[c] for c in covered], [LABELS_PL[m] for m in missing]
    h = HINTS[lang]
    t = {"en": ("Transcript (sample):", "Agenda covered:", "Objections heard:", "Live hints:"),
         "pl": ("Transkrypcja (przykład):", "Agenda omówiona:", "Usłyszane obiekcje:", "Podpowiedzi na żywo:")}[lang]
    out = [t[0]] + [f"  {l}" for l in SAMPLE]
    out += [t[1]] + [f"  [x] {c}" for c in covered] + [f"  [ ] {m}" for m in missing]
    shown = [LABELS_PL[o] for o in objections] if lang == "pl" else objections
    out += [t[2], "  " + (", ".join(shown) or "-"), t[3]]
    out += [f"  - {h[o]}" for o in objections]
    if missing:
        out.append("  - " + h["missing"].format(items=", ".join(missing)))
    return "\n".join(out)
