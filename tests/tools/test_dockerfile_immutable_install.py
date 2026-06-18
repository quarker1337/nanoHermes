"""Contract tests for NanoHermes Docker install-method and mutability policy."""
from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DOCKERFILE = REPO_ROOT / "infra" / "docker" / "Dockerfile"


def _dockerfile_text() -> str:
    return DOCKERFILE.read_text(encoding="utf-8")


def test_dockerfile_bakes_code_scoped_install_method_stamp() -> None:
    """The 'docker' install-method stamp is baked next to the code tree.

    detect_install_method() reads the code-scoped stamp
    (/opt/hermes/.install_method) first; baking it at build time keeps the
    published image self-identifying as 'docker' WITHOUT writing into the
    shared $HERMES_HOME data volume (which a host install may also use).
    """
    text = _dockerfile_text()

    assert "printf 'docker\\n' > /opt/hermes/.install_method" in text
    assert not re.search(r'>\s*"?\$HERMES_HOME/\.install_method', text), (
        "Dockerfile must not stamp $HERMES_HOME/.install_method — that data "
        "volume may be shared with a host install"
    )


def test_dockerfile_keeps_mutable_state_under_opt_data() -> None:
    text = _dockerfile_text()

    assert "ENV HERMES_HOME=/opt/data" in text
    assert 'VOLUME [ "/opt/data" ]' in text


def test_nano_dockerfile_preserves_runtime_mutable_install_trees() -> None:
    """Nano intentionally does not import upstream's immutable /opt/hermes policy.

    The Nano image keeps .venv, apps/tui, and node_modules hermes-writable so
    lazy optional deps and TUI/runtime npm repair paths keep working.
    """
    text = _dockerfile_text()

    assert "COPY --chown=hermes:hermes . ." in text
    assert "chmod -R a-w /opt/hermes" not in text
    assert (
        "chown -R hermes:hermes /opt/hermes/.venv /opt/hermes/apps/tui /opt/hermes/node_modules"
        in text
    )
