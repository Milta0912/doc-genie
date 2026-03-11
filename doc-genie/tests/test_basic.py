import pytest

from syntax_surgeon import main


def test_check_syntax_valid():
    code = "print('hello')\n"
    assert main.check_syntax(code)


def test_check_syntax_invalid():
    code = "def foo(:\n    pass"
    assert not main.check_syntax(code)


def test_create_app():
    # verify that the Flask app builds if Flask is installed
    try:
        app = main.create_app()
        assert app is not None
    except RuntimeError:
        pytest.skip("Flask not available")


def test_cli_out(tmp_path):
    # run using subprocess invocation for stdout
    import subprocess, sys

    result = subprocess.run(
        [sys.executable, "-m", "syntax_surgeon", "--out", "-"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "<h1>Syntax Surgeon</h1>" in result.stdout

    # test writing to file
    out_file = tmp_path / "preview.html"
    result = subprocess.run(
        [sys.executable, "-m", "syntax_surgeon", "--out", str(out_file)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert out_file.read_text().startswith("<!doctype html>")
