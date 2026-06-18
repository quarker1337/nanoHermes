# NanoHermes upstream sync summary — 2026-06-18

Branch: `sync/upstream-20260618`
Base marker: `infra/nanohermes/upstream-base.txt`

## Ported into Nano base

### Runtime/auth/provider
- Codex auth/cache-routing fixes already selected in this sync branch:
  - Codex auth 429 retry.
  - Codex cache-routing headers.
  - Empty tool-name loop dampener.
  - Multimodal persistence fix.
- xAI OAuth profile/root-auth fixes:
  - Profile refresh reads/writes the correct active profile/root auth store.
  - OAuth write-through regression coverage added.
- Provider model discovery:
  - No-key `providers:` endpoints with no explicit model list can still probe live `/models`.
  - Explicit model lists remain authoritative.
- Install/updater:
  - Install-method stamp is code/install scoped for Nano; Docker/shared `$HERMES_HOME` behavior kept compatible with Nano packaging.

### Tools/safety/cron/backup
- Approval safety fixes.
- Cron cross-process locking and stale-lock salvage.
- Backup import skips runtime state.
- Skills delete/update safety and backup recovery.
- Skills rmtree/root/default-backup hardening.
- MCP stdio/exfil config guard:
  - Dashboard and config paths reject suspicious stdio entries.
  - Runtime MCP registration skips suspicious entries before probing.
- MCP event-loop HERMES_HOME override propagation:
  - Scheduled MCP coroutines carry the caller's context-local Hermes home override.
  - Nano imports adapted to `hermes_runtime.hermes_constants`.

### Gateway/TUI/dashboard package-compatible fixes
- TUI MCP late-refresh:
  - Background MCP discovery can land after initial bounded wait and refresh the pre-first-turn tool snapshot.
  - Adapted to Nano's `runtime/tui_gateway` paths and `hermes_runtime.model_tools` imports.
- TUI MCP headline count:
  - Counts connected MCP servers, not configured/disabled servers.
- Dashboard MCP discovery startup:
  - Dashboard `/api/ws` in-process gateway now starts shared background MCP discovery.
  - `_make_agent` waits briefly for shared dashboard discovery plus stdio-TUI discovery before tool snapshot.

## Inspected but not ported in this batch

- Large dashboard profile-scoping/frontend commit `674e8b098`:
  - Touches broad dashboard web surfaces and profile-unification behavior.
  - Deferred for package-boundary review; package policy says dashboard/frontend payload changes should be handled deliberately.
- `/api/status` follow-ups `dc86d48a3` and `06d907dc4`:
  - Nano's current `/api/status` has no `profile` query parameter and does not hold `_profile_scope` across an await.
  - Nano's current handler also does not call `get_runtime_status_running_pid()` on the remote health body, so the remote PID `os.kill()` bug is absent.
- Desktop/Electron, installer, optional plugin/skill/provider, docs/website/media churn:
  - Deferred or package-only per Nano base/package boundary.

## Verification run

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

TUI full type-check:

```bash
cd apps/tui
npm run type-check
```

Result: failed in pre-existing/unrelated `packages/hermes-ink/src/utils/execFileNoThrow.ts` Node overload typing errors. The touched branding test still passes.
