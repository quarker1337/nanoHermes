from __future__ import annotations

import sys
import types
from argparse import Namespace


def _args(**overrides):
    base = {
        "host": "127.0.0.1",
        "port": 8765,
        "no_open": True,
        "insecure": False,
        "build_mode": "skip",
        "open_profile": None,
    }
    base.update(overrides)
    return Namespace(**base)


def test_dashboard_starts_mcp_discovery_for_ws_backend(monkeypatch, tmp_path):
    """Dashboard /api/ws builds agents in-process, so dashboard startup must
    kick off shared MCP discovery; tui_gateway.entry.py only runs for stdio TUI.
    """
    from hermes_cli import main as main_mod

    dist = tmp_path / "web-dist"
    dist.mkdir()
    (dist / "index.html").write_text("ok")
    monkeypatch.setenv("HERMES_WEB_DIST", str(dist))

    monkeypatch.setattr(main_mod, "_sync_bundled_skills_quietly", lambda: None)
    monkeypatch.setattr(main_mod, "_build_web_ui", lambda *_a, **_k: True)
    monkeypatch.setattr("hermes_cli.profiles.get_active_profile_name", lambda: "default", raising=False)
    monkeypatch.setattr("hermes_cli.plugins.discover_plugins", lambda: None, raising=False)

    calls = []
    monkeypatch.setattr(
        "hermes_cli.mcp_startup.start_background_mcp_discovery",
        lambda **kwargs: calls.append(kwargs),
    )
    monkeypatch.setitem(
        sys.modules,
        "hermes_cli.web_server",
        types.SimpleNamespace(start_server=lambda **_kwargs: None),
    )

    main_mod.cmd_dashboard(_args())

    assert calls == [
        {
            "logger": main_mod.logger,
            "thread_name": "dashboard-mcp-discovery",
        }
    ]
