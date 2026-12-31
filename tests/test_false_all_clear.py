"""Hard inputs that once gave a false "0 problem(s)"."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/generative-image-director-agent/scripts/prompt_lint.py"
spec = importlib.util.spec_from_file_location("prompt_lint", P)
pl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pl)


def run(body, more=()):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "p.txt")
        if body is not None:
            p.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = pl.main([str(p), *more])
        return code, out.getvalue()


def test_nothing_checked_is_exit_2():
    for body, more in ((None, ()), ("", ()), ("\n \n", ()), ("A red mug on a plain white background.", ("second.txt",))):
        code, text = run(body, more)
        assert code == 2 and "nothing was checked" in text, (body, more, text)


def test_a_phrase_over_two_lines():
    code, text = run("A mug that looks\nlike a red one, plain white background.")
    assert code == 1 and "likeness" in text, text


def test_more_than_one_person_needs_an_age_too():
    for who in ("Two women", "Three men", "Shop owners", "Some students"):
        assert any("age cue" in p for p in pl.lint(f"{who} at a table. Plain white background.")), who


def test_file_from_another_editor():
    for enc in ("utf-8-sig", "utf-16"):
        code, text = run("A red mug.\r\n\r\nA blue mug on a plain white background.\r\n".encode(enc))
        assert code == 1 and "2 prompt(s), 1 problem(s)" in text, text
