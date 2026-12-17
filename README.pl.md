# Narzędzia AI, które buduję

![tests](https://github.com/bartekwop/ai-projects/actions/workflows/tests.yml/badge.svg)

*[English version](README.md)*

Cześć, jestem Bartosz Wojtas. To moje publiczne repo, w którym wypycham od 1 do 10% produktów, nad którymi pracuję. Możecie z nich korzystać, przeglądać je i brać, co Wam pomoże. Jeśli coś Wam się spodoba, dajcie znać i napiszcie do mnie: wierzę, że najlepsze rzeczy powstają w zespołach. Jeśli interesuje Was pełna wersja, to też jest możliwe.

Przez lata pracowałem w sprzedaży, a teraz buduję narzędzia AI: dla zespołów sprzedaży B2B, dla twórców, do autorefleksji i psychoedukacji. W każde wkładam część siebie: moje know-how, a nie sam model. Wierzę, że AI może połączyć to, co ludzie wiedzą ze swojego życia i kariery, w systemy, które ułatwiają pracę i dają dostęp do pomocy, np. psychoedukacji, większej liczbie osób.

Są tu opisy, małe działające dema na przykładowych danych i rzeczy do wzięcia dla Twojego zespołu. Same narzędzia, prompty i prawdziwe dane zostają prywatne.

## Projekty

| Projekt | Jaki problem rozwiązuje | Stan |
|---|---|---|
| [Agent AI w tle z kontrolerem i bramką](projects/agent-brain.md) | Agenci AI robią dużo, a sporo z tego jest za słabe. | Działa codziennie od grudnia 2026: 8 projektów, 85 zadań w planie |
| [Studio social media i bot do publikacji](projects/social-studio.md) | Konto twórcy z ok. | Działa na moim koncie: publikacja, statystyki, rolki, opisy |
| [AI Cards: siedem person AI do refleksji](projects/ai-cards.md) | Talie do autorefleksji są popularne, ale większość aplikacji albo wróży, albo daje ogólne rady. | Działa (v3) |
| [Narzędzie psychoedukacyjne (10 etapów, bez diagnozy)](projects/psychoeducation.md) | Dobra psychoedukacja jest trudno dostępna. | W budowie: plan i prompty gotowe, sprawdzone linia po linii z metodą źródłową |
| [Profil głosu i kontrola tekstu](projects/voice-and-text-check.md) | Teksty pisane przez AI brzmią wszędzie tak samo. | Używam przy każdym poście, opisie i liście |
| [Upgrade CV pod role AI i FDE](projects/fde-cv.md) | Developerzy chcą wejść w role AI, ale ich CV tego nie pokazuje, a ogólne przeróbki przez AI tylko szkodzą. | Publiczny i darmowy (pełna wersja w tym repo) |
| [System outboundu B2B wspierany przez AI](projects/sales-system.md) | Wiedza sprzedażowa siedzi w głowach i rozrzuconych dokumentach. | Używany codziennie, z zaplanowanymi przebiegami rano i po południu w dni robocze |
| [Sygnały rekrutacyjne jako sygnały zakupowe](projects/hiring-signals.md) | Zimny outreach pomija najlepszy publiczny sygnał firmy: kogo właśnie zatrudnia. | Używane od grudnia 2026 jako nadrzędna zasada systemu outboundu |
| [Wyszukiwanie firm do outreachu B2B](projects/company-discover.md) | Handlowcy tracą co tydzień godziny na szukanie firm do kontaktu. | Działa |
| [Konsola discovery na żywo dla handlowców](projects/discovery-tool.md) | Pierwsze rozmowy z klientem są często improwizowane. | Baza wiedzy gotowa; konsola na żywo w budowie |
| [Korepetytor AI do egzaminu certyfikacyjnego](projects/exam-tutor.md) | Przygotowanie do certyfikatu technicznego w pojedynkę jest wolne i łatwo uczyć się nie tego, co trzeba. | W toku (plan ok. 110 godzin) |
| [Strażnik kont dla narzędzi AI](projects/account-guard.md) | Gdy jedna osoba używa AI do pracy i do życia prywatnego, dane mogą przeciekać między jednym a drugim. | Działa na moim komputerze |

## Wypróbuj dema

Każde demo pokazuje ok. 1% prawdziwego narzędzia na przykładowych danych i zaczyna się krótką wiadomością ode mnie. Dema odpowiadają po polsku, jeśli piszesz po polsku, w innym przypadku po angielsku.

**W Claude Code (11 skilli demo):**
```bash
claude plugin marketplace add bartekwop/ai-projects
claude plugin install demos@bartosz-wojtas-demos
claude plugin install career@bartosz-wojtas-demos   # full CV skill, free
```
Potem w sesji: `/demos:fde-cv`, `/demos:sales-method`, `/demos:company-discover`, `/demos:discovery-console`, `/demos:ai-cards`, `/demos:psychoeducation`, `/demos:text-check`, `/demos:agent-gate`, `/demos:social-stats`, `/demos:hiring-signal`, `/demos:exam-tutor`.

**W terminalu (Python 3, bez zależności):**
```bash
python3 demos/run.py agent-gate     # także: text-check, post-stats, lead-funnel, discovery-console, company-fit
python3 demos/run.py agent-gate --lang pl
```
Testy: `pytest` (uruchamiają się przy każdym pushu, plakietka wyżej).

## Do wzięcia dla Twojego zespołu

- [Gdzie AI pomoże Twojemu zespołowi: 10 pytań](take-away/ai-readiness.md)
- [Agent, kontroler, bramka: jak dostać od agenta AI rzetelną pracę](take-away/agent-reviewer-gate.md)
- [Od problemu do prototypu w tydzień](take-away/pilot-in-a-week.md)

## O mnie

Od lat pracuję w sprzedaży B2B na rynku IT: sprzedawałem dla job boardów IT, potem budowałem job board, zarządzałem nim i prowadziłem jego sprzedaż. Dziś pracuję w hybrydowej roli sprzedaży i AI w software housie: sprzedaję projekty AI i buduję narzędzia AI dla zespołu sprzedaży. Po godzinach buduję produkty AI dla twórców, do autorefleksji i psychoedukacji.

## Consulting

Pomagam firmom w:
- sprzedaży B2B, outboundzie i prospectingu, także z systemami wspieranymi przez AI, takimi jak te w tym repo
- transformacji AI: gdzie AI pomoże zespołowi i jak wprowadzać je krok po kroku
- agentach AI i systemach wieloagentowych, które oddają rzetelną pracę (kontrolerzy, bramki, zatwierdzanie przez człowieka)
- karierze w AI: CV i ścieżki do ról AI i Forward Deployed Engineer

Jeśli czegoś z tego potrzebujesz, [napisz do mnie na LinkedInie](https://www.linkedin.com/in/bartosz-wojtas/).

## Kontakt

Wszystkie narzędzia są gotowe i działają. Jeśli coś Ci się podoba, chcesz pełną wersję albo zbudować coś razem, [napisz do mnie na LinkedInie](https://www.linkedin.com/in/bartosz-wojtas/).
