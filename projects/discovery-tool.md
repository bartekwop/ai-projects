# Live discovery console for sales calls

*Polski niżej.*

**Problem.** First calls with clients are often improvised. Salespeople forget agenda points, miss objections, and after the call it turns out there is not enough information to propose a solution.

**What it does.** A console appears next to the video call. It listens to the live transcript, ticks off what the agenda already covered, catches the client's objections, reads tone and other signals, and gives the salesperson concrete hints on how to lead the call. When the client asks a question, it finds the answer in the knowledge base and shows it with its source, or marks it as missing so the salesperson can promise a follow-up. After the call it checks whether discovery collected everything needed to propose, for example, a technical solution, and new questions go back into the knowledge base. The hints do not come from a generic AI. They come from my sales knowledge built into the tool.

**Why it matters.** The same tool works as onboarding and training: new hires and juniors learn how to sell on real calls, and managers get a check that every discovery is complete.

**Status.** Knowledge base and call skeletons built from real calls; live console in build.

**Try it.** `python3 demos/run.py discovery-console` and skill `/demos:discovery-console`

The tool itself, its prompts and data are not in this repo. Want to use it or build something similar? [Message me on LinkedIn](https://www.linkedin.com/in/bartosz-wojtas/).

*About me:* many years in B2B sales for the IT market, today a hybrid sales and AI role at a software house. I also offer consulting: B2B sales, outbound and prospecting, AI transformation and bringing AI into teams, AI agents and multi-agent systems, AI careers. If your company needs any of this, let me know. More in the [main README](../README.md).

---

# Konsola discovery na żywo dla handlowców

**Problem.** Pierwsze rozmowy z klientem są często improwizowane. Handlowiec zapomina o punktach agendy, przegapia obiekcje, a po rozmowie okazuje się, że brakuje informacji, żeby zaproponować rozwiązanie.

**Co robi.** Obok okna spotkania pojawia się konsola. Słucha transkrypcji na bieżąco, odhacza, co z agendy już padło, wyłapuje obiekcje klienta, analizuje ton i inne sygnały i podpowiada handlowcowi na żywo, jak najlepiej poprowadzić rozmowę, z konkretnymi pytaniami. Gdy klient pyta, konsola szuka odpowiedzi w bazie wiedzy i pokazuje ją ze źródłem albo oznacza brak danych, żeby handlowiec mógł obiecać odesłanie. Po rozmowie sprawdza, czy discovery zebrało wszystko, czego potrzeba, żeby zaproponować np. rozwiązanie techniczne, a nowe pytania wracają do bazy wiedzy. Za podpowiedziami nie stoi ogólne AI, tylko moja wiedza sprzedażowa wbudowana w narzędzie.

**Dlaczego to ważne.** To samo narzędzie działa jako onboarding i szkolenie: nowi pracownicy i juniorzy uczą się sprzedawać w praktyce, na prawdziwych rozmowach, a menedżer ma kontrolę, że każde discovery jest kompletne.

**Stan.** Baza wiedzy i szkielety rozmów zbudowane na prawdziwych rozmowach; konsola na żywo w budowie.

**Wypróbuj.** `python3 demos/run.py discovery-console` i skill `/demos:discovery-console`

Samego narzędzia, promptów i danych nie ma w tym repo. Chcesz z niego skorzystać albo zbudować coś podobnego? [Napisz do mnie na LinkedInie](https://www.linkedin.com/in/bartosz-wojtas/).

*O mnie:* od lat w sprzedaży B2B na rynku IT, dziś hybrydowa rola sprzedaży i AI w software housie. Oferuję też consulting: sprzedaż B2B, outbound i prospecting, transformacja i wdrażanie AI w zespołach, agenci AI i systemy wieloagentowe, kariera w AI. Jeśli Twoja firma tego potrzebuje, daj znać. Więcej w [README](../README.pl.md).
