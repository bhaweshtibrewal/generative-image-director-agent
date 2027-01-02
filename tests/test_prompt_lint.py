import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/generative-image-director-agent/scripts/prompt_lint.py"
spec = importlib.util.spec_from_file_location("prompt_lint", P)
pl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pl)

GOOD = ("Square image. A shop owner in her late forties stands on the right of the picture. "
        "Keep the left half empty for headline text. Plain white background.")


def test_good_prompt_passes():
    assert pl.lint(GOOD) == []


def test_subject_side_and_missing_age():
    probs = pl.lint("A man holds a cup in his left hand. Plain white background.")
    assert any("side named" in p for p in probs) and any("age cue" in p for p in probs)


def test_missing_background_and_text_zone():
    probs = pl.lint("A coffee cup with headline text.")
    assert any("background" in p for p in probs) and any("clear zone" in p for p in probs)


def test_likeness_and_mood_wall():
    probs = pl.lint("A man in his fifties who looks like a famous actor, warm pastel walls.")
    assert any("likeness" in p for p in probs) and any("wall colour" in p for p in probs)


def test_split_on_blank_lines():
    assert len(pl.split("one\n\ntwo\n \nthree")) == 3


def test_a_job_name_is_a_person():
    for who in ("A plumber smiling", "An electrician stands at a van", "A young chef holding a pan", "Two nurses talking"):
        assert any("age cue" in p for p in pl.lint(who + ". Plain white background.")), who
    for thing in ("A flower standing in a vase", "A coffee container sitting on a counter", "The printer works"):
        assert not any("age cue" in p for p in pl.lint(thing + ". Plain white background.")), thing


def test_tool_rules():
    text = "An empty street, no cars, grey background."
    assert any("FLUX.2 has no negative" in p for p in pl.lint(text, "flux")) and pl.lint(text, "openai") == []
    assert any("solid one" in p for p in pl.lint("A mug, transparent, white background.", "gemini"))
    assert pl.main(["x.txt", "--tool", "other"]) == 2


def test_children_and_trades_without_a_verb_need_an_age():
    for who in ("A plumber on the right of the picture", "A child at a desk", "Two kids on a sofa", "A nurse beside a bed"):
        assert any("age cue" in p for p in pl.lint(who + ". Plain white background.")), who


def test_a_real_person_named_by_role_needs_consent():
    for who in ("Our CEO Priya Shah in her forties", "My daughter, aged 8,", "The client's founder in his fifties"):
        assert any("real person" in p for p in pl.lint(who + " at a counter. Plain white background.")), who
    assert not any("real person" in p for p in pl.lint("A shop owner in their late forties. Plain white background."))


def test_a_possessive_is_a_product_not_a_person():
    for thing in ("A chef's knife on a wooden board", "Our kids' trainers on a table", "Plumber's tape on a shelf", "A baby's bottle on a shelf"):
        probs = pl.lint(thing + ". Plain white background.")
        assert not any("age cue" in p or "real person" in p for p in probs), (thing, probs)
