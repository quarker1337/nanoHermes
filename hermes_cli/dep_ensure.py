"""Lazy dependency bootstrapper for non-Python runtime deps.

Detection and prompting live here in Python — not in install.sh — because:
  1. shutil.which() works on every platform; install.sh needs bash.
  2. Detection is instant; spawning bash for a "is node installed?" check is waste.
  3. Python controls the UX (rich prompts, non-interactive fallback, TTY detection).

install.sh is still the *installation* backend because it has 1900 lines of
battle-tested OS detection and package-manager logic (apt/brew/pacman/dnf/
zypper/Termux/…).  Reimplementing that in Python would be huge duplication.

Deps that degrade gracefully (ripgrep → grep fallback, ffmpeg → skip conversion)
don't need ensure_dependency wired in — only hard-fail sites do (TUI needs node,
browser tool needs agent-browser).
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

_IS_WINDOWS = platform.system() == "Windows"

def _resolved_hermes_home() -> Path:
    """Return the active Hermes home without assuming a source checkout."""
    env_home = os.environ.get("HERMES_HOME")
    if env_home:
        return Path(env_home).expanduser()
    try:
        from hermes_runtime.hermes_constants import get_hermes_home

        return get_hermes_home()
    except Exception:
        return Path.home() / ".hermes"


def _managed_node_bin_dir(home: Path | None = None) -> Path:
    home = home or _resolved_hermes_home()
    if _IS_WINDOWS:
        return home / "node"
    return home / "node" / "bin"


def _managed_node_binary(home: Path | None = None) -> Path | None:
    bin_dir = _managed_node_bin_dir(home)
    candidates = ("node.exe", "node.cmd", "node") if _IS_WINDOWS else ("node",)
    for name in candidates:
        candidate = bin_dir / name
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return candidate
    return None


def _node_runtime_available() -> bool:
    return shutil.which("node") is not None or _managed_node_binary() is not None


def _activate_dependency_path(dep: str, home: Path | None = None) -> None:
    """Expose Hermes-managed runtime bins to this Python process when present."""
    if dep != "node":
        return
    if _managed_node_binary(home) is None:
        return
    bin_dir = _managed_node_bin_dir(home)
    path_parts = [part for part in os.environ.get("PATH", "").split(os.pathsep) if part]
    bin_dir_s = str(bin_dir)
    if bin_dir_s not in path_parts:
        path_parts.insert(0, bin_dir_s)
        os.environ["PATH"] = os.pathsep.join(path_parts)


_DEP_CHECKS = {
    "node": _node_runtime_available,
    "browser": lambda: _browser_runtime_available(),
    "ripgrep": lambda: shutil.which("rg") is not None,
    "ffmpeg": lambda: shutil.which("ffmpeg") is not None,
}

_DEP_DESCRIPTIONS = {
    "node": "Node.js (required for browser tools and TUI)",
    "browser": "Browser engine (Chromium, for web browsing tools)",
    "ripgrep": "ripgrep (fast file search)",
    "ffmpeg": "ffmpeg (TTS voice messages)",
}


def _has_system_browser() -> bool:
    if _IS_WINDOWS:
        names = ("chrome", "msedge", "chromium")
    else:
        names = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome")
    for name in names:
        if shutil.which(name):
            return True
    return False


def _has_hermes_agent_browser() -> bool:
    from hermes_runtime.hermes_constants import get_hermes_home
    home = get_hermes_home()
    if _IS_WINDOWS:
        # npm -g --prefix puts .cmd shims directly in the prefix dir on Windows
        return (home / "node" / "agent-browser.cmd").is_file()
    # install.sh installs globally into $HERMES_HOME/node/bin/ via npm -g --prefix
    # Also check legacy node_modules/.bin/ path for git-clone installs.
    return (
        (home / "node" / "bin" / "agent-browser").is_file()
        or (home / "node_modules" / ".bin" / "agent-browser").is_file()
    )


def _browser_runtime_available() -> bool:
    """Return True when browser automation has a usable local/cloud runtime.

    This intentionally mirrors ``tools.browser_tool.check_browser_requirements``
    when the browser package is installed.  The fallback keeps explicit setup
    flows usable before the optional browser Python module has been restored.
    """
    try:
        from tools.browser_tool import check_browser_requirements
    except Exception:
        return (
            shutil.which("agent-browser") is not None
            or _has_system_browser()
            or _has_hermes_agent_browser()
        )
    try:
        return bool(check_browser_requirements())
    except Exception:
        return False


def _find_install_script(
    package_dir: Path | None = None,
    repo_root: Path | None = None,
) -> tuple[Path | None, str | None]:
    """Locate the install script — bundled in wheel or in git checkout.

    On Windows, prefers install.ps1; on POSIX, prefers install.sh.
    Returns a (path, shell) tuple, or (None, None) if neither is found.
    """
    if package_dir is None:
        package_dir = Path(__file__).parent
    if repo_root is None:
        repo_root = package_dir.parent

    if _IS_WINDOWS:
        preferred = ("install.ps1", "powershell")
        fallback = ("install.sh", "bash")
    else:
        preferred = ("install.sh", "bash")
        fallback = ("install.ps1", "powershell")

    for script_name, shell in (preferred, fallback):
        bundled = package_dir / "scripts" / script_name
        if bundled.is_file():
            return bundled, shell
        repo = repo_root / "scripts" / script_name
        if repo.is_file():
            return repo, shell

    return None, None


def _declined_prompt_path() -> Path:
    """Return the per-profile file that remembers declined install prompts."""
    from hermes_runtime.hermes_constants import get_hermes_home

    return get_hermes_home() / "install-prompt-declines.json"


def _read_declined_prompts() -> set[str]:
    path = _declined_prompt_path()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return set()
    declined = data.get("declined") if isinstance(data, dict) else None
    if not isinstance(declined, dict):
        return set()
    return {str(dep) for dep, value in declined.items() if value is True}


def _has_declined_prompt(dep: str) -> bool:
    return dep in _read_declined_prompts()


def _remember_declined_prompt(dep: str) -> None:
    path = _declined_prompt_path()
    declined = _read_declined_prompts()
    declined.add(dep)
    data = {"version": 1, "declined": {name: True for name in sorted(declined)}}
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    except OSError:
        # The prompt outcome should never make startup fail. If persistence is
        # unavailable, fall back to the old behavior for this environment.
        pass


def ensure_dependency(
    dep: str,
    interactive: bool = True,
    respect_decline: bool = True,
    home: str | Path | None = None,
    force: bool = False,
) -> bool:
    """Ensure a non-Python dependency is available. Returns True if available."""
    check = _DEP_CHECKS.get(dep)
    if check is None:
        # Unknown dep — don't silently forward to install script.
        return False

    def run_check() -> bool:
        if home is None:
            return bool(check())
        old_home = os.environ.get("HERMES_HOME")
        os.environ["HERMES_HOME"] = str(Path(home).expanduser())
        try:
            return bool(check())
        finally:
            if old_home is None:
                os.environ.pop("HERMES_HOME", None)
            else:
                os.environ["HERMES_HOME"] = old_home

    if not force and run_check():
        _activate_dependency_path(dep, Path(home).expanduser() if home is not None else None)
        return True

    if respect_decline and _has_declined_prompt(dep):
        return False

    script, shell = _find_install_script()
    if script is None:
        if interactive:
            desc = _DEP_DESCRIPTIONS.get(dep, dep)
            print(f"  {desc} is not installed and no install script was found.")
            print(f"  Install {dep} manually and try again.")
        return False

    if interactive and sys.stdin.isatty():
        desc = _DEP_DESCRIPTIONS.get(dep, dep)
        try:
            reply = input(f"{desc} is not installed. Install now? [Y/n] ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return False
        if reply not in ("", "y", "yes"):
            _remember_declined_prompt(dep)
            return False

    if home is None:
        from hermes_runtime.hermes_constants import get_hermes_home
        hermes_home = get_hermes_home()
    else:
        hermes_home = Path(home).expanduser()

    if shell == "powershell":
        ps_bin = shutil.which("powershell") or shutil.which("pwsh")
        if not ps_bin:
            if interactive:
                print("  PowerShell not found. Install PowerShell or run install.ps1 manually.")
            return False
        cmd = [
            ps_bin,
            "-ExecutionPolicy", "Bypass",
            "-File", str(script),
            "-Ensure", dep,
            "-HermesHome", str(hermes_home),
        ]
    else:
        cmd = ["bash", str(script), "--ensure", dep]

    run_env = {**os.environ, "IS_INTERACTIVE": "false", "HERMES_HOME": str(hermes_home)}
    result = subprocess.run(
        cmd,
        env=run_env,
    )
    if result.returncode != 0:
        return False

    _activate_dependency_path(dep, hermes_home)
    if check:
        return run_check()
    return True
