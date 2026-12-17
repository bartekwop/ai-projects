import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "demos"))
import author, plan_gate, text_check, post_stats, lead_funnel, discovery_console, company_fit, run


def test_language_detection():
    assert author.detect_lang(env={"LANG": "pl_PL.UTF-8"}) == "pl"
    assert author.detect_lang(env={"LANG": "en_US.UTF-8"}) == "en"
    assert author.detect_lang(env={}) == "en"
    assert author.detect_lang("pl", env={"LANG": "en_US"}) == "pl"


def test_banner_has_contact_in_both_languages():
    for lang in ("en", "pl"):
        assert author.LINKEDIN in author.banner(lang)
        assert "1%" in author.banner(lang)


def test_gate_blocks_done_without_evidence_and_loops():
    problems = [p for t in plan_gate.SAMPLE for p in plan_gate.check(t)]
    assert any("t-2" in p and "evidence" in p for p in problems)
    assert any("t-3" in p and "loop" in p for p in problems)
    assert not plan_gate.check(plan_gate.SAMPLE[0])


def test_text_check_finds_slop():
    r = text_check.check(text_check.SAMPLE)
    assert r["dashes"] == 1 and r["contrast"] >= 2 and len(r["ai_words"]) >= 2
    assert text_check.check("We shipped the report on Monday.") == {"dashes": 0, "contrast": 0, "ai_words": []}


def test_post_stats_ranks_carousels_first():
    assert next(iter(post_stats.medians(post_stats.SAMPLE, "format"))) == "carousel"


def test_lead_funnel_every_status_has_next_step():
    for status in lead_funnel.NEXT:
        assert lead_funnel.next_step(status) and lead_funnel.next_step(status, "pl")


def test_runner_all_demos_both_languages(capsys):
    for name in run.DEMOS:
        for lang in ("en", "pl"):
            assert run.main([name, "--lang", lang]) == 0
    assert run.main(["nope"]) == 1


def test_discovery_console_tracks_agenda_and_objections():
    covered, missing, objections = discovery_console.analyse(discovery_console.SAMPLE)
    assert "current process" in covered and "decision makers" in covered
    assert "budget" in missing and "timeline" in missing
    assert objections == ["trust"]


def test_company_fit_keeps_only_matching_companies():
    names = [c["name"] for c in company_fit.batch(company_fit.SAMPLE)]
    assert names[0] == "Northwind Health"
    assert "Tiny Bakery" not in names and "Umbrella Retail" not in names
