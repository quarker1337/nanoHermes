# NanoHermes Upstream Sync Triage Implementation Plan

> **For Hermes:** Use the downstream-distribution upstream-sync workflow and, if delegating, dispatch workers by batch with Nano policy context. Do not perform a raw upstream merge into `main`.

**Goal:** Review current upstream Hermes drift, selectively integrate Nano-safe upstream fixes/features, and leave a durable ledger that separates ported changes from deferred upstream surface area.

**Architecture:** NanoHermes is a squashed downstream distribution with `infra/nanohermes/upstream-base.txt` as the tracked upstream base. Treat this as a path-mapped patch-range sync from upstream root paths into NanoHermes' bucketed runtime layout, plus optional package updates in `../Hermes-Packages` when upstream changes belong outside the base.

**Tech Stack:** Git, Python 3 / `.venv/bin/python`, pytest, compileall, NanoHermes package manager, Hermes-Packages registry.

---

## Current Snapshot Captured 2026-06-18

Source of truth commands already run from `/home/wayne/hans/nanoHermes`:

```bash
git fetch --prune upstream
git fetch --prune origin
.venv/bin/python scripts/sync_upstream.py --dry-run
.venv/bin/python scripts/upstream_sync_report.py
```

Observed state:

- NanoHermes repo: `/home/wayne/hans/nanoHermes`
- Registry repo: `/home/wayne/hans/Hermes-Packages`
- Nano branch: `main`
- Nano HEAD: `85f59514aafe` (`fix: force desktop to current nanohermes runtime`)
- `origin/main`: `85f59514aafe`
- Working tree before this plan file: clean
- Hermes-Packages HEAD/origin: `e10d32e3c95f`
- Tracked upstream base: `75cd420b3ba1b83185020c6d4506d7cc53b12e2b`
- Current `upstream/main`: `ef4b897a1843`
- Upstream drift from tracked base: `2040` commits, `2317` changed files, `377330 insertions`, `66740 deletions`
- Existing sync branches:
  - `sync/upstream-20260602`
  - `sync/upstream-20260604`
  - `sync/upstream-selective-20260603`

Top upstream path churn since tracked base:

```text
662 tests
586 apps
234 website
133 optional-skills
128 hermes_cli
87  ui-tui
81  plugins
68  web
58  tools
57  agent
45  gateway
45  skills
21  .github
16  locales
13  scripts
```

Interpretation: this is not a quick merge. Most upstream change volume is Desktop/app/docs/website/tests/optional payload. The safe path is selective batch integration with a ledger, not a raw patch overlay.

---

## Integration Decision Matrix

### Integrate first: high-value Nano-safe fixes

1. Runtime/agent reliability:
   - Empty-name phantom tool-call loop fix.
   - Prompt/context cap scaling if it maps cleanly to Nano runtime paths.
   - Multimodal user content persistence fix.
   - Langfuse trace-state leak/scoping fixes only if the observability plugin remains package-managed and the base stays slim.

2. Auth/model/provider fixes:
   - Codex device-code retry/rate-limit messaging.
   - Codex request/session headers and reasoning replay fixes.
   - xAI OAuth token refresh/profile write-through/native web-search scope fixes.
   - Anthropic OAuth MCP `mcp__` tool-name normalization.
   - Model picker/provider probing bugfixes that do not add heavyweight defaults.

3. CLI/update/installer safety:
   - `fix(update): scope install-method stamp to the code tree, not $HERMES_HOME`.
   - Any updater behavior that preserves Nano direct-URL/source installs.
   - Docker supervised-gateway stale-holder takeover only if Nano's docker surface still supports it.

4. Tools/security/safety:
   - Approval glob allowlist support.
   - Sensitive file write/copy/move gates.
   - Debug dump redaction improvements.
   - `search_files` compression/densification if compatible with current tool output contracts.

5. Skills/curator/backup/cron correctness:
   - User-modified bundled-skill diff/list-modified features, adapted to Nano zero/default package-managed skills.
   - Curator restore/rollback safety fixes.
   - Backup import must not overwrite volatile gateway runtime state.
   - Cron safe JSON writes and lock salvage fixes.

6. Gateway/MCP/TUI small fixes:
   - MCP discovery refresh in TUI snapshots.
   - MCP headline count fix.
   - Gateway lock/session/status fixes that do not force new platform packages into base.

### Package, do not put in base

1. Desktop/Electron changes:
   - PTY disposal before quit.
   - Electron dist resolution/self-healing.
   - Desktop rebuild retry.
   - Secondary-window streaming and chat error UI fixes.
   - Keep them in `desktop` / `desktop-client` package assets and launcher overlays, not in the Nano base.

2. Dashboard and TUI frontend changes:
   - Dashboard multipart file-upload streaming.
   - Chat tab recovery when agent session ends.
   - Admin panel/MCP catalog features only if they match package-managed dashboard policy.
   - Update package module/app assets in Hermes-Packages when frontend/app payload changes.

3. Optional skills/plugins/platforms:
   - Payments, pets, food delivery, WhatsApp Cloud, Photon/iMessage, OpenViking, Honcho, memory providers, video providers, region-specific model providers.
   - Package only if there is a clear Nano package owner and manifest metadata.

### Defer by default

- Bulk `apps/desktop` source imports into base.
- `apps/bootstrap-installer`, `Hermes-Setup`, native installers unless explicitly making Nano installers for those platforms.
- Website/docs/i18n churn, except Nano public README/docs fixes.
- Large screenshots/infographics/assets.
- Full upstream CI matrix changes that would overwhelm Nano automatic checks.
- New relay/A2 gateway architecture until there is an explicit package/base boundary decision.

---

## Phase 0: Establish Branch and Evidence

**Objective:** Start a reviewable sync branch with a durable drift inventory before any code changes.

**Files:**
- Create: `infra/nanohermes/upstream-sync/2026-06-18/commits.txt`
- Create: `infra/nanohermes/upstream-sync/2026-06-18/files.tsv`
- Create: `infra/nanohermes/upstream-sync/2026-06-18/bucket-summary.md`
- Later create: `infra/nanohermes/upstream-sync/2026-06-18.md`

**Steps:**

```bash
cd /home/wayne/hans/nanoHermes
git checkout main
git status --short --branch
git pull --ff-only origin main
git fetch --prune upstream origin

BASE=$(tr -d '[:space:]' < infra/nanohermes/upstream-base.txt)
UPSTREAM=$(git rev-parse upstream/main)
STAMP=20260618
BRANCH=sync/upstream-${STAMP}

git switch -c "$BRANCH"
mkdir -p infra/nanohermes/upstream-sync/2026-06-18
git log --oneline --decorate "$BASE..upstream/main" > infra/nanohermes/upstream-sync/2026-06-18/commits.txt
git diff --name-status "$BASE..upstream/main" > infra/nanohermes/upstream-sync/2026-06-18/files.tsv
python scripts/sync_upstream.py --dry-run | tee infra/nanohermes/upstream-sync/2026-06-18/dry-run.txt
python scripts/upstream_sync_report.py --output infra/nanohermes/upstream-sync/2026-06-18/report.md
```

**Expected:** branch exists, inventory files exist, no source changes yet except inventory files.

**Verification:**

```bash
git status --short
wc -l infra/nanohermes/upstream-sync/2026-06-18/commits.txt infra/nanohermes/upstream-sync/2026-06-18/files.tsv
```

---

## Phase 1: Build a Bucketed Upstream Triage Table

**Objective:** Convert the huge upstream range into batches that can be reviewed independently.

**Files:**
- Modify: `infra/nanohermes/upstream-sync/2026-06-18/bucket-summary.md`

**Steps:**

1. Group changed files by Nano boundary:
   - `runtime-core`: upstream `agent/`, `run_agent.py`, `model_tools.py`, `hermes_state.py`, `toolsets.py`, `utils.py`, `acp_adapter/`
   - `cli`: `hermes_cli/`
   - `tools`: `tools/`
   - `gateway`: `gateway/`, `tui_gateway/`
   - `cron`: `cron/`
   - `frontend`: `web/`, `ui-tui/`, `apps/dashboard`, `apps/tui`
   - `desktop-package`: `apps/desktop`, `apps/shared`
   - `optional-package`: `plugins/`, `optional-skills/`, optional `skills/`
   - `docs/ci`: `docs/`, `website/`, `.github/`, `nix/`, release notes
2. Mark each bucket as `port-now`, `package`, `defer`, or `inspect-only`.
3. Include upstream commit examples for each `port-now` bucket.

**Useful command:**

```bash
python - <<'PY'
from pathlib import Path
from collections import Counter
rows = Path('infra/nanohermes/upstream-sync/2026-06-18/files.tsv').read_text().splitlines()
c = Counter()
for row in rows:
    path = row.split('\t')[-1]
    top = path.split('/')[0]
    c[top] += 1
for k, v in c.most_common():
    print(f'{v:5d} {k}')
PY
```

**Verification:** `bucket-summary.md` contains one decision row per top-level upstream surface.

---

## Phase 2: Runtime/Auth/Provider Patch Batch

**Objective:** Port the highest-value runtime/provider fixes first with minimal surface area.

**Files likely touched:**
- `runtime/agent/**`
- `runtime/hermes_runtime/**`
- `runtime/acp_adapter/**` if present
- `hermes_cli/auth*.py`, `hermes_cli/model*.py`, `hermes_cli/providers.py`
- `tests/run_agent/**`, `tests/agent/**`, `tests/providers/**`, `tests/hermes_cli/**`

**Steps:**

1. Inspect relevant upstream commits before editing:

```bash
git log --oneline --regexp-ignore-case --grep='codex\|oauth\|xai\|provider\|model\|phantom\|reasoning\|multimodal' "$BASE..upstream/main" -- agent hermes_cli run_agent.py model_tools.py tests/run_agent tests/agent tests/providers tests/hermes_cli
```

2. For each chosen commit, port manually/path-mapped rather than raw cherry-picking:
   - upstream `agent/...` -> Nano `runtime/agent/...`
   - upstream root `run_agent.py` / `model_tools.py` / `hermes_state.py` -> Nano `runtime/hermes_runtime/...` if that is where the file now lives
   - update tests to Nano import targets (`hermes_runtime.*`), not stale upstream flat modules
3. Keep Nano direct-URL updater invariants intact.
4. Run focused tests after each small cluster.

**Verification:**

```bash
.venv/bin/python -m compileall -q runtime hermes_cli tests/run_agent tests/agent tests/providers
.venv/bin/python -m pytest \
  tests/run_agent/test_codex_xai_oauth_recovery.py \
  tests/run_agent/test_streaming.py \
  tests/hermes_cli/test_cmd_update.py \
  tests/providers -q
```

**Commit checkpoint:**

```bash
git add runtime hermes_cli tests infra/nanohermes/upstream-sync
git commit -m "sync: port upstream runtime auth provider fixes"
```

---

## Phase 3: Tools, Security, Skills, Cron, Backup Batch

**Objective:** Port operational correctness fixes that improve Nano without pulling optional bulk into the base.

**Files likely touched:**
- `tools/**`
- `runtime/agent/curator*.py`, `runtime/agent/skill*.py`
- `hermes_cli/subcommands/skills.py`, `hermes_cli/skills*.py`, `hermes_cli/backup.py`, `hermes_cli/cron.py`
- `cron/**`
- `tests/tools/**`, `tests/skills/**`, `tests/cron/**`, `tests/hermes_cli/**`

**Steps:**

1. Inspect upstream commits:

```bash
git log --oneline --regexp-ignore-case --grep='approval\|sensitive\|redact\|skills\|curator\|backup\|cron\|search_files\|file' "$BASE..upstream/main" -- tools agent hermes_cli cron tests/tools tests/skills tests/cron tests/hermes_cli
```

2. Preserve Nano-specific policies:
   - zero bundled skills / package-managed skills
   - bundled and hub-installed skill immutability boundaries
   - package-gated optional toolsets
   - compact file gutter output if already intentional
3. Add/adjust tests when upstream assumes default upstream skill corpus or optional toolsets in base.

**Verification:**

```bash
.venv/bin/python -m compileall -q tools cron hermes_cli runtime tests/tools tests/cron tests/skills
.venv/bin/python -m pytest \
  tests/tools/test_file_tools.py \
  tests/tools/test_file_operations.py \
  tests/tools/test_skills_sync.py \
  tests/cron \
  tests/hermes_cli/test_cmd_backup.py \
  tests/hermes_cli/test_cmd_skills.py -q
```

**Commit checkpoint:**

```bash
git add tools cron hermes_cli runtime tests infra/nanohermes/upstream-sync
git commit -m "sync: port upstream tools skills cron safety fixes"
```

---

## Phase 4: Gateway, MCP, Dashboard/TUI Package-Compatible Batch

**Objective:** Port gateway/MCP/Dashboard/TUI fixes that preserve Nano's package boundaries.

**Files likely touched:**
- `runtime/gateway/**`
- `runtime/tui_gateway/**`
- `hermes_cli/dashboard*.py`, `hermes_cli/web_server.py`
- `apps/dashboard/**` only if the dashboard package asset will be regenerated
- `apps/tui/**` or `ui-tui/**` only if Nano currently ships/uses that package asset
- `../Hermes-Packages/packages/dashboard/**`
- `../Hermes-Packages/assets/**` for regenerated app/module tarballs

**Steps:**

1. Inspect upstream commits:

```bash
git log --oneline --regexp-ignore-case --grep='gateway\|mcp\|dashboard\|tui\|upload\|chat tab\|status' "$BASE..upstream/main" -- gateway tui_gateway hermes_cli web ui-tui apps/dashboard tests/gateway tests/tui_gateway tests/hermes_cli
```

2. Prioritize:
   - Dashboard multipart uploads.
   - Dashboard chat-tab recovery.
   - MCP discovery/count fixes.
   - Gateway lock/session/status bugfixes.
3. If frontend/app payloads change, update Hermes-Packages assets in the same branch or companion branch; do not leave runtime expecting package assets that were not rebuilt.

**Verification:**

```bash
.venv/bin/python -m compileall -q runtime/gateway runtime/tui_gateway hermes_cli tests/gateway tests/tui_gateway
.venv/bin/python -m pytest \
  tests/gateway \
  tests/tui_gateway \
  tests/hermes_cli/test_web_ui_build.py -q
```

If package assets changed:

```bash
cd /home/wayne/hans/Hermes-Packages
python scripts/validate_package.py packages/dashboard/package.yaml
python scripts/build_index.py
python scripts/validate_registry.py registry/index.json || true
```

**Commit checkpoint:**

```bash
cd /home/wayne/hans/nanoHermes
git add runtime hermes_cli apps tests infra/nanohermes/upstream-sync
git commit -m "sync: port upstream gateway dashboard tui fixes"
```

Commit registry changes separately in `/home/wayne/hans/Hermes-Packages` if assets/manifests changed.

---

## Phase 5: Desktop Package Batch

**Objective:** Take useful upstream Desktop fixes without re-growing the Nano base.

**Files likely touched:**
- `hermes_cli/desktop*.py` / launcher code if present
- `apps/desktop/**` only as source for package asset rebuild, not as base restore
- `../Hermes-Packages/packages/desktop*/package.yaml`
- `../Hermes-Packages/assets/apps/**`

**Steps:**

1. Inspect upstream Desktop commits:

```bash
git log --oneline --regexp-ignore-case --grep='desktop\|electron\|pty\|rebuild\|window\|remote\|appdata' "$BASE..upstream/main" -- apps/desktop apps/shared hermes_cli tests/hermes_cli
```

2. Classify each fix:
   - `desktop-client` remote-only package fix
   - local `desktop` package fix
   - launcher/runtime interface fix
   - defer
3. Apply only the launcher/runtime parts to Nano base.
4. Rebuild package assets if source payload changes.
5. Keep Node/Electron/browser runtime setup out of base postinstall.

**Verification:**

```bash
.venv/bin/python -m pytest \
  tests/hermes_cli/test_cmd_desktop.py \
  tests/hermes_cli/test_cmd_gui.py \
  tests/test_packaging_metadata.py -q
```

If Desktop assets changed, also run the relevant smoke from the package references:

```bash
# Use temp HERMES_HOME; do not mutate the real profile.
TMP_HOME=$(mktemp -d)
HERMES_HOME="$TMP_HOME" .venv/bin/python -m hermes_cli.main pkg --source ../Hermes-Packages/registry/index.json install desktop-client --yes --no-pip
HERMES_HOME="$TMP_HOME" .venv/bin/python -m hermes_cli.main desktop --help
rm -rf "$TMP_HOME"
```

**Commit checkpoint:**

```bash
git add hermes_cli tests infra/nanohermes/upstream-sync
git commit -m "sync: port upstream desktop package fixes"
```

---

## Phase 6: Docs, CI, Lockfile, and Dependency Hygiene

**Objective:** Keep Nano docs/CI honest and regenerate dependency metadata only after code decisions are settled.

**Files likely touched:**
- `pyproject.toml`
- `uv.lock`
- `.github/workflows/**`
- `docs/**`
- `README.md`
- `infra/packaging/**`
- `MANIFEST.in`

**Steps:**

1. Review upstream dependency/security pins and decide if they apply to Nano base or optional packages.
2. Regenerate lockfile if `pyproject.toml` changes:

```bash
uv lock
```

3. Keep CI small and representative; do not import upstream's full heavyweight matrix by default.
4. Update Nano docs only where user-facing commands changed.

**Verification:**

```bash
.venv/bin/python -m pytest tests/test_packaging_metadata.py tests/hermes_cli/test_pkg_cli.py -q
python -m compileall -q hermes_cli runtime tools
```

**Commit checkpoint:**

```bash
git add pyproject.toml uv.lock .github docs README.md infra MANIFEST.in tests
git commit -m "sync: update nano dependency docs ci metadata"
```

---

## Phase 7: Broad Verification Before Calling It Done

**Objective:** Catch path-mapping residue and Nano policy regressions.

**Mandatory checks:**

```bash
cd /home/wayne/hans/nanoHermes
git status --short
git diff --check
python - <<'PY'
from pathlib import Path
bad=[]
for p in Path('.').rglob('*'):
    if p.is_file() and '.git' not in p.parts:
        try:
            s=p.read_text(errors='ignore')
        except Exception:
            continue
        if '<<<<<<< ' in s or '>>>>>>> ' in s or '=======' in s:
            bad.append(str(p))
print('\n'.join(bad))
raise SystemExit(1 if bad else 0)
PY
.venv/bin/python -m compileall -q hermes_cli runtime tools cron tests
.venv/bin/python -m pytest tests/hermes_cli tests/run_agent tests/tools tests/cron tests/gateway -q
```

Policy checks:

```bash
# No accidental root flat runtime restorations unless intentionally kept as compatibility shims.
git diff --name-only upstream/main...HEAD | sort > /tmp/nano-sync-files.txt
python - <<'PY'
from pathlib import Path
files=Path('/tmp/nano-sync-files.txt').read_text().splitlines()
forbidden_prefixes=['apps/bootstrap-installer/', 'Hermes-Setup/']
for p in files:
    if any(p.startswith(x) for x in forbidden_prefixes):
        print('forbidden base payload:', p)
        raise SystemExit(1)
PY
```

Package checks if Hermes-Packages changed:

```bash
cd /home/wayne/hans/Hermes-Packages
python scripts/build_index.py
python scripts/validate_package.py packages/*/package.yaml
```

---

## Phase 8: Update Ledger and Upstream Base

**Objective:** Make future sync sessions understand exactly what happened.

**Files:**
- Modify: `infra/nanohermes/upstream-base.txt` only if this branch intentionally advances the tracked base.
- Create/modify: `infra/nanohermes/upstream-sync/2026-06-18.md`

**Ledger content must include:**

- Old base: `75cd420b3ba1b83185020c6d4506d7cc53b12e2b`
- Upstream head inspected: `ef4b897a1843cd32c4f141f55db60f0f0602cc98`
- Branch name and local commits.
- Buckets ported.
- Buckets deferred and why.
- Hermes-Packages commits/asset rebuilds if any.
- Verification commands and exact pass/fail result.
- Whether this was full sync or selective backport.

**Rule:** If we only port selected fixes, do not advance `infra/nanohermes/upstream-base.txt` to upstream HEAD unless the full range is accounted for and verified. If advancing partially, record the exact selected commit set instead of pretending all 2040 commits are synced.

**Verification:**

```bash
.venv/bin/python scripts/upstream_sync_report.py --output infra/nanohermes/upstream-sync/2026-06-18-final-report.md
git status --short
```

---

## Phase 9: Push and Remote Verification Only After Green Checks

**Objective:** Publish reviewable sync work with remote parity proof.

**Steps:**

```bash
cd /home/wayne/hans/nanoHermes
git status --short
git log --oneline --decorate --max-count=12
git push -u origin sync/upstream-20260618
git ls-remote --heads origin sync/upstream-20260618
```

If Hermes-Packages changed:

```bash
cd /home/wayne/hans/Hermes-Packages
git status --short
git log --oneline --decorate --max-count=12
git push -u origin <registry-branch>
git ls-remote --heads origin <registry-branch>
```

**Final report should state:**

- Nano branch and SHA.
- Registry branch and SHA if touched.
- Upstream old base and inspected upstream head.
- Whether full sync or selective backports.
- Ported batches and deferred buckets.
- Verification commands/results.
- Remote parity status.

---

## Suggested First Execution Order

1. Start `sync/upstream-20260618` and create inventory/ledger files.
2. Port runtime/auth/provider fixes first.
3. Port tools/security/skills/cron fixes second.
4. Port gateway/MCP/dashboard fixes third.
5. Treat Desktop as package work only after the base runtime is green.
6. Update docs/CI/lockfile last.
7. Run broad verification and write final ledger.
8. Push branch only after tests are green.

This keeps the first pass valuable even if we stop early: Nano gets the important runtime/auth/safety fixes without being dragged into a giant Desktop/website/optional-skills import.
