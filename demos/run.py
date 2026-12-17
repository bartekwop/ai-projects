"""Run a demo: python3 demos/run.py <name> [--lang en|pl]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import author, plan_gate, text_check, post_stats, lead_funnel, discovery_console, company_fit

DEMOS = {"agent-gate": plan_gate, "text-check": text_check, "post-stats": post_stats, "lead-funnel": lead_funnel, "discovery-console": discovery_console, "company-fit": company_fit}


def main(argv):
    lang = None
    if "--lang" in argv:
        i = argv.index("--lang")
        lang = argv[i + 1] if i + 1 < len(argv) else None
        argv = argv[:i] + argv[i + 2:]
    lang = author.detect_lang(lang)
    if not argv or argv[0] not in DEMOS:
        print("Demos:" if lang == "en" else "Dema:", ", ".join(DEMOS))
        return 1
    print(author.banner(lang))
    print(DEMOS[argv[0]].run(lang))
    print(author.banner(lang))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
