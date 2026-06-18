"""Contract tests for install.sh's install-method stamp location.

The install method describes the code tree that is running, not the shared
$HERMES_HOME data directory. NanoHermes also preserves its source/runtime
split: source/dev checkouts stamp ``git`` and runtime wheel installs stamp
``pip``.
"""
from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INSTALL_SH = REPO_ROOT / "scripts" / "install.sh"


def _script() -> str:
    return INSTALL_SH.read_text(encoding="utf-8")


def _function_body(text: str, name: str) -> str:
    marker = f"{name}() {{\n"
    assert marker in text, f"{name}() not found"
    body = text.split(marker, 1)[1]
    body, _, _ = body.partition("\n}\n")
    assert body, f"{name}() body not found"
    return body


def test_install_sh_stamps_code_tree_not_home() -> None:
    text = _script()

    assert '"$INSTALL_DIR/.install_method"' in text, (
        "install.sh must stamp $INSTALL_DIR/.install_method (code-scoped)"
    )

    assert not re.search(r'>\s*"\$HERMES_HOME/\.install_method"', text), (
        "install.sh must not stamp $HERMES_HOME/.install_method — that data "
        "dir may be shared with a Docker gateway whose 'docker' stamp would "
        "clobber it and block host-side `hermes update`"
    )


def test_main_install_stamps_source_and_runtime_methods_code_scoped() -> None:
    main_body = _function_body(_script(), "main")

    assert 'if [ "$INSTALL_MODE" = "source" ]; then' in main_body
    assert 'echo "git" > "$INSTALL_DIR/.install_method"' in main_body
    assert 'echo "pip" > "$INSTALL_DIR/.install_method"' in main_body
    assert 'echo "git" > "$HERMES_HOME/.install_method"' not in main_body
    assert 'echo "pip" > "$HERMES_HOME/.install_method"' not in main_body


def test_desktop_stage_completion_stamps_source_checkout_code_scoped() -> None:
    stage_body = _function_body(_script(), "run_stage_body")
    complete_case = stage_body.split("complete)", 1)[1].split(";;", 1)[0]

    assert 'echo "git" > "$INSTALL_DIR/.install_method"' in complete_case
    assert 'echo "git" > "$HERMES_HOME/.install_method"' not in complete_case
