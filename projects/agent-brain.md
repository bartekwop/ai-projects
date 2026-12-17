# Background AI agent with a reviewer and a gate

*Polski niżej.*

**Problem.** AI agents produce a lot, and a lot of it is not good enough. Nobody has time to check everything.

**What it does.** An agent runs in the background every 20 minutes. It takes only tasks I approved, works on one at a time, and sends the result to an independent reviewer that checks it against written acceptance criteria. A gate blocks the commit when a task is marked done without evidence, loops after two failed reviews, or is left half-finished.

**Why it matters.** This is the difference between an agent that looks busy and an agent you can trust with real work.

**Status.** In daily use since December 2026: 8 projects, 85 tasks in the plan.

**Try it.** `python3 demos/run.py agent-gate` and skill `/demos:agent-gate`

The tool itself, its prompts and data are not in this repo. Want to use it or build something similar? [Message me on LinkedIn](https://www.linkedin.com/in/bartosz-wojtas/).

*About me:* many years in B2B sales for the IT market, today a hybrid sales and AI role at a software house. I also offer consulting: B2B sales, outbound and prospecting, AI transformation and bringing AI into teams, AI agents and multi-agent systems, AI careers. If your company needs any of this, let me know. More in the [main README](../README.md).

---

# Agent AI w tle z kontrolerem i bramką

**Problem.** Agenci AI robią dużo, a sporo z tego jest za słabe. Nikt nie ma czasu sprawdzać wszystkiego.

**Co robi.** Agent pracuje w tle co 20 minut. Bierze tylko zadania, które zatwierdziłem, robi jedno naraz i oddaje wynik niezależnemu kontrolerowi, który sprawdza go według spisanych kryteriów. Bramka blokuje commit, gdy zadanie jest „zrobione” bez dowodu, kręci się w pętli po dwóch nieudanych kontrolach albo zostaje w połowie.

**Dlaczego to ważne.** To różnica między agentem, który wygląda na zajętego, a agentem, któremu można dać prawdziwą pracę.

**Stan.** Działa codziennie od grudnia 2026: 8 projektów, 85 zadań w planie.

**Wypróbuj.** `python3 demos/run.py agent-gate` and skill `/demos:agent-gate`

Samego narzędzia, promptów i danych nie ma w tym repo. Chcesz z niego skorzystać albo zbudować coś podobnego? [Napisz do mnie na LinkedInie](https://www.linkedin.com/in/bartosz-wojtas/).

*O mnie:* od lat w sprzedaży B2B na rynku IT, dziś hybrydowa rola sprzedaży i AI w software housie. Oferuję też consulting: sprzedaż B2B, outbound i prospecting, transformacja i wdrażanie AI w zespołach, agenci AI i systemy wieloagentowe, kariera w AI. Jeśli Twoja firma tego potrzebuje, daj znać. Więcej w [README](../README.pl.md).
