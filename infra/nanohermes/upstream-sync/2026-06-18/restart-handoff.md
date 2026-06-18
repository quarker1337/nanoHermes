# Restart handoff — NanoHermes upstream sync 2026-06-18

Repo: `/home/wayne/hans/nanoHermes`
Branch: `sync/upstream-20260618`
Remote branch: `origin/sync/upstream-20260618`
Last verified SHA before this handoff: `3cde112740369add6e3ef69e97127b3a87760575`
PR URL: https://github.com/quarker1337/nanoHermes/pull/new/sync/upstream-20260618

## State before restart

- Worktree was clean before writing this handoff.
- Local branch tracked `origin/sync/upstream-20260618`.
- Local and remote SHA matched at `3cde112740369add6e3ef69e97127b3a87760575`.
- All sync tasks were marked completed.
- Main durable summary: `infra/nanohermes/upstream-sync/2026-06-18/ported-summary.md`.

## What was done

Ported selected upstream fixes into NanoHermes while preserving Nano base/package boundaries:

- Runtime/auth/provider:
  - Codex auth/cache-routing fixes on this branch.
  - xAI OAuth profile/root-auth refresh/write-through fixes.
  - No-key provider live model discovery.
  - Nano-safe install-method stamp scoping.
- Tools/safety/cron/backup:
  - Approval safety fixes.
  - Cron cross-process locking and stale lock salvage.
  - Backup import runtime-state skip.
  - Skills delete/update safety, backup recovery, rmtree hardening.
  - MCP suspicious stdio/exfil config guard.
  - MCP registration safety guard.
  - MCP event-loop `HERMES_HOME` profile override propagation.
- Gateway/TUI/dashboard:
  - TUI MCP late-refresh.
  - TUI MCP headline count connected-server fix.
  - Dashboard `/api/ws` shared background MCP discovery startup.
  - `_make_agent` waits briefly for shared dashboard discovery and stdio-TUI discovery before snapshotting tools.

## Verification already run

Backend focused/broad suite:

```bash
.venv/bin/python -m pytest \
  tests/agent/test_codex_ttfb_watchdog.py \
  tests/hermes_cli/test_xai_oauth_profile_auth.py \
  tests/hermes_cli/test_xai_oauth_writethrough.py \
  tests/hermes_cli/test_auth_xai_oauth_provider.py \
  tests/hermes_cli/test_xai_oauth_pkce_token_exchange.py \
  tests/hermes_cli/test_xai_retirement.py \
  tests/hermes_cli/test_model_switch_custom_providers.py \
  tests/hermes_cli/test_list_picker_providers.py \
  tests/tools/test_skills_sync.py \
  tests/tools/test_skill_manager_tool.py \
  tests/hermes_cli/test_backup.py \
  tests/hermes_cli/test_skills_config.py \
  tests/tools/test_mcp_loop_profile_override.py \
  tests/tools/test_mcp_tool.py \
  tests/hermes_cli/test_mcp_security.py \
  tests/hermes_cli/test_mcp_catalog.py \
  tests/hermes_cli/test_mcp_config.py \
  tests/hermes_cli/test_dashboard_mcp_startup.py \
  tests/test_tui_gateway_server.py \
  tests/test_tui_mcp_late_refresh.py -q
```

Result: `935 passed, 2 warnings in 107.23s`.

TUI changed-path test:

```bash
cd apps/tui
npm test -- --run src/__tests__/brandingMcpCount.test.ts
```

Result: `1 passed (1), 3 tests passed`.

Full TUI type-check was attempted:

```bash
cd apps/tui
npm run type-check
```

Result: failed in unrelated/pre-existing `apps/tui/packages/hermes-ink/src/utils/execFileNoThrow.ts` Node overload typing errors. The touched branding test passed.

## Deferred / do not forget

- Large dashboard profile-scoping/frontend upstream commit `674e8b098` was intentionally deferred for package-boundary review.
- `/api/status` follow-ups `dc86d48a3` and `06d907dc4` were inspected and considered not applicable to Nano's current handler:
  - no `profile` query param on `/api/status`, so no await-held `_profile_scope` issue there;
  - no `get_runtime_status_running_pid()` fallback on remote health body, so the remote PID `os.kill()` bug is absent.
- Desktop/Electron/installers/optional plugins/docs/media churn was deferred/package-only.

## Suggested next steps after restart

1. `cd /home/wayne/hans/nanoHermes`
2. `git status --short --branch`
3. `git fetch origin`
4. Verify local/remote match:
   ```bash
   LOCAL=$(git rev-parse HEAD)
   REMOTE=$(git ls-remote origin refs/heads/sync/upstream-20260618 | awk '{print $1}')
   echo local:$LOCAL
   echo remote:$REMOTE
   test "$LOCAL" = "$REMOTE" && echo remote-check:ok
   ```
5. Open PR from `sync/upstream-20260618` if desired:
   https://github.com/quarker1337/nanoHermes/pull/new/sync/upstream-20260618
6. If continuing upstream triage, start from `ported-summary.md` and the deferred list above; do not re-port already committed fixes.
