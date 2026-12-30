"""Source hygiene: no invalid escape sequences.

Python 3.12 makes an unescaped backslash in a plain string or docstring a
SyntaxWarning, which the interpreter prints on stderr at every run: a tool
that is normally as talkative as DeeZier would suddenly carry noise, and
wrapper scripts that read the output would have to filter it.
"""

from pathlib import Path
import warnings

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES = [REPO_ROOT / "deezier.py"] + sorted((REPO_ROOT / "deezier").rglob("*.py"))


@pytest.mark.skipif(
    not REPO_ROOT.is_dir(), reason="running outside the repository root"
)
def test_sources_compile_without_escape_warnings():
    offenders = []
    for source in SOURCES:
        if not source.is_file():
            continue
        with warnings.catch_warnings():
            # 3.11 raises the same problem as a DeprecationWarning
            warnings.simplefilter("error")
            try:
                compile(source.read_text(encoding="utf-8"), str(source), "exec")
            except (SyntaxWarning, DeprecationWarning) as exc:
                offenders.append(f"{source.relative_to(REPO_ROOT)}: {exc}")

    assert not offenders, "invalid escape sequences:\n" + "\n".join(offenders)
