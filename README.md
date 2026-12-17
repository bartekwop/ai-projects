# AI tools I build

![tests](https://github.com/bartekwop/ai-projects/actions/workflows/tests.yml/badge.svg)

*[Polska wersja](README.pl.md)*

Hi, I'm Bartosz Wojtas. This is my public repo, where I share 1 to 10% of the products I'm working on. Use them, look around, take what helps you. If something catches your eye, let me know and message me: I believe the best things are built in teams. If you're interested in a full version, that's possible too.

I spent years in sales, and now I build AI tools: for B2B sales teams, for creators, for self-reflection and for psychoeducation. In each of them I put part of myself: my own know-how, not just a model. I believe AI can connect what people know from their lives and careers into systems that make work easier and make help, like psychoeducation, reachable for more people.

Here you'll find descriptions, small working demos on sample data, and things you can take for your own team. The tools themselves, their prompts and real data stay private.

## Projects

| Project | Problem it solves | Status |
|---|---|---|
| [Background AI agent with a reviewer and a gate](projects/agent-brain.md) | AI agents produce a lot, and a lot of it is not good enough. | In daily use since December 2026: 8 projects, 85 tasks in the plan |
| [Social media studio and publishing bot](projects/social-studio.md) | A creator account with about 130 posts, falling reach and no clear idea what works. | In use for my own account |
| [AI Cards: seven AI personas for reflection](projects/ai-cards.md) | Card decks for self-reflection are popular, but most apps either predict the future or give generic advice. | Live (v3) |
| [Psychoeducation tool (10 stages, no diagnosis)](projects/psychoeducation.md) | Good psychoeducation is hard to reach. | In development: plan and prompts done, reviewed line by line against the source method |
| [Voice profile and text check](projects/voice-and-text-check.md) | AI-written text sounds the same everywhere. | In use for every post, caption and letter I publish |
| [CV upgrade for AI and FDE roles](projects/fde-cv.md) | Developers want to move into AI roles, but their CVs do not show it and generic AI rewrites make it worse. | Public and free (full version in this repo) |
| [AI-assisted B2B outbound system](projects/sales-system.md) | Sales knowledge lives in people's heads and scattered docs. | In daily use, with scheduled runs every weekday morning and afternoon |
| [Hiring signals as buying signals](projects/hiring-signals.md) | Cold outreach ignores the best public signal a company gives: who it is hiring right now. | In use since December 2026 as the top rule of the outbound system |
| [Company discovery for B2B outreach](projects/company-discover.md) | Salespeople lose hours every week looking for companies to contact. | Working |
| [Live discovery console for sales calls](projects/discovery-tool.md) | First calls with clients are often improvised. | Knowledge base built; live console in build |
| [AI tutor for a certification exam](projects/exam-tutor.md) | Preparing for a technical certification alone is slow, and it is easy to study the wrong things. | In progress (about 110 hours planned) |
| [Account guard for AI tools](projects/account-guard.md) | When one person uses AI tools for work and private life, data can leak between the two. | In use on my machine |

## Try the demos

Every demo shows about 1% of the real tool on sample data and starts with a short message from me. Demos answer in Polish if you write in Polish, otherwise in English.

**In Claude Code (11 demo skills):**
```bash
claude plugin marketplace add bartekwop/ai-projects
claude plugin install demos@bartosz-wojtas-demos
claude plugin install career@bartosz-wojtas-demos   # full CV skill, free
```
Then in a session: `/demos:fde-cv`, `/demos:sales-method`, `/demos:company-discover`, `/demos:discovery-console`, `/demos:ai-cards`, `/demos:psychoeducation`, `/demos:text-check`, `/demos:agent-gate`, `/demos:social-stats`, `/demos:hiring-signal`, `/demos:exam-tutor`.

**In the terminal (Python 3, no dependencies):**
```bash
python3 demos/run.py agent-gate     # also: text-check, post-stats, lead-funnel, discovery-console, company-fit
python3 demos/run.py agent-gate --lang pl
```
Tests: `pytest` (they run on every push, see the badge above).

## Take away for your team

- [Where AI can help your team: 10 questions](take-away/ai-readiness.md)
- [Agent, reviewer, gate: how to get reliable work from an AI agent](take-away/agent-reviewer-gate.md)
- [From problem to prototype in one week](take-away/pilot-in-a-week.md)

## About me

I've spent many years in B2B sales for the IT market: selling for IT job boards, then building and running a job board and leading its sales. Today I work in a hybrid sales and AI role at a software house: I sell AI projects and build AI tools for the sales team. In my own time I build AI products for creators, self-reflection and psychoeducation.

## Consulting

I help companies with:
- B2B sales, outbound and prospecting, including AI-assisted systems like the ones in this repo
- AI transformation: finding where AI helps a team and bringing it in step by step
- AI agents and multi-agent systems that deliver reliable work (reviewers, gates, human approval)
- careers in AI: CVs and paths into AI and Forward Deployed Engineer roles

If you need any of this, [message me on LinkedIn](https://www.linkedin.com/in/bartosz-wojtas/).

## Contact

All tools are ready and working. If you like something, want a full version, or want to build something together, [message me on LinkedIn](https://www.linkedin.com/in/bartosz-wojtas/).
