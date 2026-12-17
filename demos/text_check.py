"""Three of the checks I run on every text before it ships: dashes, contrast tic, AI vocabulary."""
import re

AI_WORDS = ["delve", "crucial", "pivotal", "underscore", "testament", "tapestry", "landscape",
            "fostering", "garner", "intricate", "showcase", "boasts", "vibrant", "journey"]
CONTRAST = re.compile(r"\b(?:isn't|is not|aren't|not)\b[^.!?]{0,60}?[,;.:]\s*(?:it's|it is|they're|but)\b", re.I)


def check(text):
    dashes = len(re.findall(r"[—–]", text))
    contrast = CONTRAST.findall(text)
    words = [w for w in AI_WORDS if re.search(rf"\b{w}", text, re.I)]
    return {"dashes": dashes, "contrast": len(contrast), "ai_words": words}


SAMPLE = ("AI isn't a tool, it's a partner — a pivotal shift. "
          "This is not about speed, it's about trust. Let's delve into the landscape.")

TEXT = {
    "en": ("Sample text:", "dashes (— –)", "'not X, it's Y' constructions", "AI vocabulary", "FAIL", "pass"),
    "pl": ("Przykładowy tekst:", "pauzy (— –)", "konstrukcje „nie X, tylko Y”", "słownictwo AI", "FAIL", "OK"),
}


def run(lang):
    head, d, c, w, fail, ok = TEXT[lang]
    r = check(SAMPLE)
    return "\n".join([
        head, f"  {SAMPLE}",
        f"  {d}: {r['dashes']} -> {fail if r['dashes'] else ok}",
        f"  {c}: {r['contrast']} -> {fail if r['contrast'] >= 2 else ok}",
        f"  {w}: {', '.join(r['ai_words'])} -> {fail if len(r['ai_words']) >= 2 else ok}",
    ])
