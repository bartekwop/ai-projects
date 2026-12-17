"""Author message shown at the start and end of every demo, in English or Polish."""
import os

LINKEDIN = "https://www.linkedin.com/in/bartosz-wojtas/"

MESSAGES = {
    "en": (
        "Hi, I'm Bartosz Wojtas, the author of this tool.\n"
        "You're running a demo: about 1% of the full version (sample data, a few steps).\n"
        "The full tool is ready and working. If you like it, want the full version, or want\n"
        "to build something like it together, message me. I believe the best things are built in teams.\n"
        "I also offer consulting: B2B sales, outbound, prospecting, AI transformation, AI agents\n"
        "and multi-agent systems. If your company needs it, let me know.\n"
        f"LinkedIn: {LINKEDIN}"
    ),
    "pl": (
        "Cześć, jestem Bartosz Wojtas, autor tego narzędzia.\n"
        "Uruchamiasz demo: ok. 1% pełnej wersji (przykładowe dane, kilka kroków).\n"
        "Pełne narzędzie jest gotowe i działa. Jeśli Ci się podoba, chcesz pełną wersję albo\n"
        "zbudować coś podobnego razem, napisz do mnie. Wierzę, że najlepsze rzeczy powstają w zespołach.\n"
        "Oferuję też consulting: sprzedaż B2B, outbound, prospecting, transformacja AI, agenci AI\n"
        "i systemy wieloagentowe. Jeśli Twoja firma tego potrzebuje, daj znać.\n"
        f"LinkedIn: {LINKEDIN}"
    ),
}


def detect_lang(explicit=None, env=None):
    """Polish if asked for or if the system locale is Polish, otherwise English."""
    if explicit in MESSAGES:
        return explicit
    env = os.environ if env is None else env
    for key in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        value = env.get(key, "")
        if value:
            return "pl" if value.lower().startswith("pl") else "en"
    return "en"


def banner(lang):
    line = "-" * 72
    return f"{line}\n{MESSAGES[lang]}\n{line}"
