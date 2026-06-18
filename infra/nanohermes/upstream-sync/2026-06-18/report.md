# Upstream sync report

Generated: 2026-06-18T17:32:36.126217+00:00

Branch: `sync/upstream-20260618`
HEAD: `471b49e66`
Tracked upstream base: `75cd420b3`

NanoHermes uses a squashed downstream history. The upstream base is stored in
`infra/nanohermes/upstream-base.txt`; sync branches apply an upstream patch range
instead of merging `upstream/main`, so pushes stay small.

## Working tree

```text
?? infra/nanohermes/upstream-sync/2026-06-18/dry-run.txt
```

## Downstream diff stat vs tracked upstream base

```text
.envrc                                             |    6 +-
 .gitattributes                                     |    2 +-
 CONTRIBUTING.md => .github/CONTRIBUTING.md         |   62 +-
 .github/ISSUE_TEMPLATE/config.yml                  |    2 +-
 .github/ISSUE_TEMPLATE/feature_request.yml         |    2 +-
 .github/PULL_REQUEST_TEMPLATE.md                   |   12 +-
 SECURITY.md => .github/SECURITY.md                 |    2 +-
 .github/workflows/contributor-check.yml            |    9 +-
 .github/workflows/deploy-site.yml                  |   30 +-
 .github/workflows/docker-lint.yml                  |   20 +-
 .github/workflows/docker-publish.yml               |   32 +-
 .github/workflows/docs-site-checks.yml             |   17 +-
 .github/workflows/history-check.yml                |    4 +-
 .github/workflows/lint.yml                         |   14 +-
 .github/workflows/nix-lockfile-fix.yml             |   33 +-
 .github/workflows/nix.yml                          |   17 +-
 .github/workflows/osv-scanner.yml                  |   30 +-
 .github/workflows/skills-index-freshness.yml       |    5 +-
 .github/workflows/skills-index.yml                 |   13 +-
 .github/workflows/supply-chain-audit.yml           |   19 +-
 .github/workflows/tests.yml                        |  210 +-
 .github/workflows/upload_to_pypi.yml               |   10 +-
 .github/workflows/upstream-sync.yml                |   16 +
 .github/workflows/uv-lockfile-check.yml            |   14 +-
 .gitignore                                         |   29 +-
 MANIFEST.in                                        |   15 +-
 README.md                                          |  261 +-
 agent/__init__.py                                  |    8 -
 {web => apps/dashboard}/README.md                  |   10 +-
 {web => apps/dashboard}/eslint.config.js           |    0
 {web => apps/dashboard}/index.html                 |    0
 {web => apps/dashboard}/package-lock.json          |   90 +-
 {web => apps/dashboard}/package.json               |    0
 {web => apps/dashboard}/public/favicon.ico         |  Bin
 .../public/fonts-terminal/JetBrainsMono-Bold.woff2 |  Bin
 .../fonts-terminal/JetBrainsMono-Italic.woff2      |  Bin
 .../fonts-terminal/JetBrainsMono-Regular.woff2     |  Bin
 {web => apps/dashboard}/src/App.tsx                |    0
 .../dashboard}/src/components/AuthWidget.tsx       |    0
 .../dashboard}/src/components/AutoField.tsx        |    0
 .../dashboard}/src/components/Backdrop.tsx         |    0
 .../dashboard}/src/components/ChatSidebar.tsx      |    0
 .../src/components/DeleteConfirmDialog.tsx         |    0
 .../dashboard}/src/components/LanguageSwitcher.tsx |    0
 .../dashboard}/src/components/Markdown.tsx         |    0
 .../dashboard}/src/components/ModelInfoCard.tsx    |    0
 .../src/components/ModelPickerDialog.tsx           |    2 +-
 .../dashboard}/src/components/OAuthLoginModal.tsx  |    0
 .../src/components/OAuthProvidersCard.tsx          |    0
 .../dashboard}/src/components/PlatformsCard.tsx    |    0
 .../dashboard}/src/components/SidebarFooter.tsx    |    0
 .../src/components/SidebarStatusStrip.tsx          |    0
 .../dashboard}/src/components/SlashPopover.tsx     |    0
 .../dashboard}/src/components/ThemeSwitcher.tsx    |    0
 .../dashboard}/src/components/ToolCall.tsx         |    0
 .../dashboard}/src/contexts/PageHeaderProvider.tsx |    0
 .../dashboard}/src/contexts/SystemActions.tsx      |    0
 .../dashboard}/src/contexts/page-header-context.ts |    0
 .../src/contexts/system-actions-context.ts         |    0
 .../dashboard}/src/contexts/usePageHeader.ts       |    0
 .../dashboard}/src/contexts/useSystemActions.ts    |    0
 .../dashboard}/src/hooks/useModalBehavior.ts       |    0
 .../dashboard}/src/hooks/useSidebarStatus.ts       |    0
 {web => apps/dashboard}/src/i18n/af.ts             |    0
 {web => apps/dashboard}/src/i18n/context.tsx       |    0
 {web => apps/dashboard}/src/i18n/de.ts             |    0
 {web => apps/dashboard}/src/i18n/en.ts             |    0
 {web => apps/dashboard}/src/i18n/es.ts             |    0
 {web => apps/dashboard}/src/i18n/fr.ts             |    0
 {web => apps/dashboard}/src/i18n/ga.ts             |    0
 {web => apps/dashboard}/src/i18n/hu.ts             |    0
 {web => apps/dashboard}/src/i18n/index.ts          |    0
 {web => apps/dashboard}/src/i18n/it.ts             |    0
 {web => apps/dashboard}/src/i18n/ja.ts             |    0
 {web => apps/dashboard}/src/i18n/ko.ts             |    0
 {web => apps/dashboard}/src/i18n/pt.ts             |    0
 {web => apps/dashboard}/src/i18n/ru.ts             |    0
 {web => apps/dashboard}/src/i18n/tr.ts             |    0
 {web => apps/dashboard}/src/i18n/types.ts          |    0
 {web => apps/dashboard}/src/i18n/uk.ts             |    0
 {web => apps/dashboard}/src/i18n/zh-hant.ts        |    0
 {web => apps/dashboard}/src/i18n/zh.ts             |    0
 {web => apps/dashboard}/src/index.css              |    0
 {web => apps/dashboard}/src/lib/api.ts             |    0
 {web => apps/dashboard}/src/lib/dashboard-flags.ts |    0
 {web => apps/dashboard}/src/lib/format.ts          |    0
 {web => apps/dashboard}/src/lib/gatewayClient.ts   |    0
 {web => apps/dashboard}/src/lib/nested.ts          |    0
 .../dashboard}/src/lib/resolve-page-title.ts       |    0
 {web => apps/dashboard}/src/lib/slashExec.ts       |    0
 {web => apps/dashboard}/src/lib/utils.ts           |    0
 {web => apps/dashboard}/src/main.tsx               |    0
 .../dashboard}/src/pages/AnalyticsPage.tsx         |    0
 {web => apps/dashboard}/src/pages/ChatPage.tsx     |    2 +-
 {web => apps/dashboard}/src/pages/ConfigPage.tsx   |    0
 {web => apps/dashboard}/src/pages/CronPage.tsx     |    0
 {web => apps/dashboard}/src/pages/DocsPage.tsx     |    0
 {web => apps/dashboard}/src/pages/EnvPage.tsx      |    0
 {web => apps/dashboard}/src/pages/LogsPage.tsx     |    0
 {web => apps/dashboard}/src/pages/ModelsPage.tsx   |    0
 {web => apps/dashboard}/src/pages/PluginsPage.tsx  |    0
 {web => apps/dashboard}/src/pages/ProfilesPage.tsx |    0
 {web => apps/dashboard}/src/pages/SessionsPage.tsx |    0
 {web => apps/dashboard}/src/pages/SkillsPage.tsx   |    0
 {web => apps/dashboard}/src/plugins/PluginPage.tsx |    0
 {web => apps/dashboard}/src/plugins/index.ts       |    0
 {web => apps/dashboard}/src/plugins/registry.ts    |    0
 {web => apps/dashboard}/src/plugins/slots.ts       |    0
 {web => apps/dashboard}/src/plugins/types.ts       |    0
 {web => apps/dashboard}/src/plugins/usePlugins.ts  |    0
 {web => apps/dashboard}/src/themes/context.tsx     |    0
 {web => apps/dashboard}/src/themes/index.ts        |    0
 {web => apps/dashboard}/src/themes/presets.ts      |    0
 {web => apps/dashboard}/src/themes/types.ts        |    0
 {web => apps/dashboard}/tsconfig.app.json          |    0
 {web => apps/dashboard}/tsconfig.json              |    0
 {web => apps/dashboard}/tsconfig.node.json         |    0
 {web => apps/dashboard}/vite.config.ts             |    2 +-
 {ui-tui => apps/tui}/.gitignore                    |    0
 {ui-tui => apps/tui}/.prettierrc                   |    0
 {ui-tui => apps/tui}/README.md                     |    8 +-
 {ui-tui => apps/tui}/eslint.config.mjs             |    0
 {ui-tui => apps/tui}/package-lock.json             |   20 +-
 {ui-tui => apps/tui}/package.json                  |    0
 .../tui}/packages/hermes-ink/ambient.d.ts          |    0
 .../tui}/packages/hermes-ink/index.d.ts            |    0
 {ui-tui => apps/tui}/packages/hermes-ink/index.js  |    0
 .../tui}/packages/hermes-ink/package-lock.json     |    0
 .../tui}/packages/hermes-ink/package.json          |    0
 .../packages/hermes-ink/src/bootstrap/state.ts     |    0
 .../tui}/packages/hermes-ink/src/entry-exports.ts  |    0
 .../packages/hermes-ink/src/hooks/use-stderr.ts    |    0
 .../packages/hermes-ink/src/hooks/use-stdout.ts    |    0
 .../tui}/packages/hermes-ink/src/ink/Ansi.tsx      |    0
 .../packages/hermes-ink/src/ink/app-mouse.test.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/bidi.ts       |    0
 .../packages/hermes-ink/src/ink/cache-eviction.ts  |    0
 .../packages/hermes-ink/src/ink/clearTerminal.ts   |    0
 .../packages/hermes-ink/src/ink/colorize.test.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/colorize.ts   |    0
 .../src/ink/components/AlternateScreen.tsx         |    0
 .../packages/hermes-ink/src/ink/components/App.tsx |    0
 .../hermes-ink/src/ink/components/AppContext.ts    |    0
 .../packages/hermes-ink/src/ink/components/Box.tsx |    0
 .../hermes-ink/src/ink/components/Button.tsx       |    0
 .../hermes-ink/src/ink/components/ClockContext.tsx |    0
 .../src/ink/components/CursorAdvanceContext.ts     |    0
 .../src/ink/components/CursorDeclarationContext.ts |    0
 .../src/ink/components/ErrorOverview.tsx           |    0
 .../hermes-ink/src/ink/components/Link.tsx         |    0
 .../hermes-ink/src/ink/components/Newline.tsx      |    0
 .../hermes-ink/src/ink/components/NoSelect.tsx     |    0
 .../hermes-ink/src/ink/components/RawAnsi.tsx      |    0
 .../hermes-ink/src/ink/components/ScrollBox.tsx    |    0
 .../hermes-ink/src/ink/components/Spacer.tsx       |    0
 .../hermes-ink/src/ink/components/StdinContext.ts  |    0
 .../src/ink/components/TerminalFocusContext.tsx    |    0
 .../src/ink/components/TerminalSizeContext.tsx     |    0
 .../hermes-ink/src/ink/components/Text.test.ts     |    0
 .../hermes-ink/src/ink/components/Text.tsx         |    0
 .../tui}/packages/hermes-ink/src/ink/constants.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/cursor.ts     |    0
 .../tui}/packages/hermes-ink/src/ink/devtools.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/dom.ts        |    0
 .../hermes-ink/src/ink/events/click-event.ts       |    0
 .../src/ink/events/cmd-shortcuts.test.ts           |    0
 .../hermes-ink/src/ink/events/dispatcher.ts        |    0
 .../packages/hermes-ink/src/ink/events/emitter.ts  |    0
 .../hermes-ink/src/ink/events/event-handlers.ts    |    0
 .../packages/hermes-ink/src/ink/events/event.ts    |    0
 .../hermes-ink/src/ink/events/focus-event.ts       |    0
 .../hermes-ink/src/ink/events/input-event.ts       |    0
 .../hermes-ink/src/ink/events/keyboard-event.ts    |    0
 .../hermes-ink/src/ink/events/mouse-event.ts       |    0
 .../hermes-ink/src/ink/events/paste-event.ts       |    0
 .../hermes-ink/src/ink/events/resize-event.ts      |    0
 .../hermes-ink/src/ink/events/terminal-event.ts    |    0
 .../src/ink/events/terminal-focus-event.ts         |    0
 .../tui}/packages/hermes-ink/src/ink/focus.ts      |    0
 .../tui}/packages/hermes-ink/src/ink/frame.ts      |    0
 .../packages/hermes-ink/src/ink/get-max-width.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/global.d.ts   |    0
 .../packages/hermes-ink/src/ink/hit-test.test.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/hit-test.ts   |    0
 .../src/ink/hooks/use-animation-frame.ts           |    0
 .../packages/hermes-ink/src/ink/hooks/use-app.ts   |    0
 .../hermes-ink/src/ink/hooks/use-cursor-advance.ts |    0
 .../src/ink/hooks/use-declared-cursor.ts           |    0
 .../src/ink/hooks/use-external-process.ts          |    0
 .../packages/hermes-ink/src/ink/hooks/use-input.ts |    0
 .../hermes-ink/src/ink/hooks/use-interval.ts       |    0
 .../src/ink/hooks/use-search-highlight.ts          |    0
 .../hermes-ink/src/ink/hooks/use-selection.ts      |    0
 .../packages/hermes-ink/src/ink/hooks/use-stdin.ts |    0
 .../hermes-ink/src/ink/hooks/use-tab-status.ts     |    0
 .../hermes-ink/src/ink/hooks/use-terminal-focus.ts |    0
 .../hermes-ink/src/ink/hooks/use-terminal-title.ts |    0
 .../src/ink/hooks/use-terminal-viewport.ts         |    0
 .../packages/hermes-ink/src/ink/hyperlinkHover.ts  |    0
 .../hermes-ink/src/ink/ink-cursor-advance.test.ts  |    0
 .../packages/hermes-ink/src/ink/ink-resize.test.ts |    0
 .../tui}/packages/hermes-ink/src/ink/ink.tsx       |    0
 .../tui}/packages/hermes-ink/src/ink/instances.ts  |    0
 .../packages/hermes-ink/src/ink/layout/engine.ts   |    0
 .../packages/hermes-ink/src/ink/layout/geometry.ts |    0
 .../packages/hermes-ink/src/ink/layout/node.ts     |    0
 .../packages/hermes-ink/src/ink/layout/yoga.ts     |    0
 .../hermes-ink/src/ink/line-width-cache.ts         |    0
 .../packages/hermes-ink/src/ink/log-update.test.ts |    0
 .../tui}/packages/hermes-ink/src/ink/log-update.ts |    0
 .../tui}/packages/hermes-ink/src/ink/lru.ts        |    0
 .../packages/hermes-ink/src/ink/measure-element.ts |    0
 .../packages/hermes-ink/src/ink/measure-text.ts    |    0
 .../tui}/packages/hermes-ink/src/ink/node-cache.ts |    0
 .../tui}/packages/hermes-ink/src/ink/optimizer.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/output.ts     |    0
 .../hermes-ink/src/ink/parse-keypress.test.ts      |    0
 .../packages/hermes-ink/src/ink/parse-keypress.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/reconciler.ts |    0
 .../packages/hermes-ink/src/ink/render-border.ts   |    0
 .../hermes-ink/src/ink/render-node-to-output.ts    |    0
 .../hermes-ink/src/ink/render-to-screen.ts         |    0
 .../tui}/packages/hermes-ink/src/ink/renderer.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/root.ts       |    0
 .../tui}/packages/hermes-ink/src/ink/screen.ts     |    0
 .../packages/hermes-ink/src/ink/searchHighlight.ts |    0
 .../packages/hermes-ink/src/ink/selection.test.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/selection.ts  |    0
 .../hermes-ink/src/ink/squash-text-nodes.ts        |    0
 .../packages/hermes-ink/src/ink/stringWidth.ts     |    0
 .../tui}/packages/hermes-ink/src/ink/styles.ts     |    0
 .../hermes-ink/src/ink/supports-hyperlinks.ts      |    0
 .../tui}/packages/hermes-ink/src/ink/tabstops.ts   |    0
 .../hermes-ink/src/ink/terminal-focus-state.ts     |    0
 .../hermes-ink/src/ink/terminal-querier.ts         |    0
 .../packages/hermes-ink/src/ink/terminal.test.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/terminal.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/termio.ts     |    0
 .../packages/hermes-ink/src/ink/termio/ansi.ts     |    0
 .../tui}/packages/hermes-ink/src/ink/termio/csi.ts |    0
 .../tui}/packages/hermes-ink/src/ink/termio/dec.ts |    0
 .../tui}/packages/hermes-ink/src/ink/termio/esc.ts |    0
 .../packages/hermes-ink/src/ink/termio/osc.test.ts |    0
 .../tui}/packages/hermes-ink/src/ink/termio/osc.ts |    0
 .../packages/hermes-ink/src/ink/termio/parser.ts   |    0
 .../tui}/packages/hermes-ink/src/ink/termio/sgr.ts |    0
 .../packages/hermes-ink/src/ink/termio/tokenize.ts |    0
 .../packages/hermes-ink/src/ink/termio/types.ts    |    0
 .../hermes-ink/src/ink/useTerminalNotification.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/warn.ts       |    0
 .../packages/hermes-ink/src/ink/widest-line.ts     |    0
 .../packages/hermes-ink/src/ink/wrap-text.test.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/wrap-text.ts  |    0
 .../tui}/packages/hermes-ink/src/ink/wrapAnsi.ts   |    0
 .../hermes-ink/src/native-ts/yoga-layout/enums.ts  |    0
 .../hermes-ink/src/native-ts/yoga-layout/index.ts  |    0
 .../tui}/packages/hermes-ink/src/utils/debug.ts    |    0
 .../packages/hermes-ink/src/utils/earlyInput.ts    |    0
 .../tui}/packages/hermes-ink/src/utils/env.ts      |    0
 .../tui}/packages/hermes-ink/src/utils/envUtils.ts |    0
 .../hermes-ink/src/utils/execFileNoThrow.test.ts   |    0
 .../hermes-ink/src/utils/execFileNoThrow.ts        |    0
 .../packages/hermes-ink/src/utils/fullscreen.ts    |    0
 .../tui}/packages/hermes-ink/src/utils/intl.ts     |    0
 .../tui}/packages/hermes-ink/src/utils/log.ts      |    0
 .../tui}/packages/hermes-ink/src/utils/semver.ts   |    0
 .../packages/hermes-ink/src/utils/sliceAnsi.ts     |    0
 .../tui}/packages/hermes-ink/text-input.d.ts       |    0
 .../tui}/packages/hermes-ink/text-input.js         |    0
 {ui-tui => apps/tui}/scripts/build.mjs             |    0
 {ui-tui => apps/tui}/scripts/profile-tui.mjs       |    0
 .../src/__tests__/activeSessionSwitcher.test.ts    |    0
 .../src/__tests__/appChromeStatusRule.test.tsx     |    0
 .../tui}/src/__tests__/approvalAction.test.ts      |    0
 .../tui}/src/__tests__/asCommandDispatch.test.ts   |    0
 .../tui}/src/__tests__/clipboard.test.ts           |    0
 .../tui}/src/__tests__/constants.test.ts           |    0
 .../__tests__/createGatewayEventHandler.test.ts    |    0
 .../tui}/src/__tests__/createSlashHandler.test.ts  |    0
 .../src/__tests__/cursorDriftRegression.test.ts    |    0
 {ui-tui => apps/tui}/src/__tests__/details.test.ts |    0
 {ui-tui => apps/tui}/src/__tests__/emoji.test.ts   |    0
 .../tui}/src/__tests__/externalLink.test.ts        |    0
 .../tui}/src/__tests__/forceTruecolor.test.ts      |    0
 .../tui}/src/__tests__/gatewayClient.test.ts       |    0
 .../tui}/src/__tests__/markdown.test.ts            |    0
 .../tui}/src/__tests__/mathUnicode.test.ts         |    0
 .../tui}/src/__tests__/messageLine.test.ts         |    0
 .../tui}/src/__tests__/messages.test.ts            |    0
 .../__tests__/orchestratorPromptSession.test.ts    |    0
 {ui-tui => apps/tui}/src/__tests__/osc52.test.ts   |    0
 {ui-tui => apps/tui}/src/__tests__/paths.test.ts   |    0
 .../tui}/src/__tests__/platform.test.ts            |    0
 .../tui}/src/__tests__/precisionWheel.test.ts      |    0
 {ui-tui => apps/tui}/src/__tests__/prompt.test.ts  |    0
 .../tui}/src/__tests__/providers.test.ts           |    0
 .../tui}/src/__tests__/reasoning.test.ts           |    0
 {ui-tui => apps/tui}/src/__tests__/rpc.test.ts     |    0
 {ui-tui => apps/tui}/src/__tests__/scroll.test.ts  |    0
 .../tui}/src/__tests__/slashParity.test.ts         |    0
 .../tui}/src/__tests__/spawnHistoryStore.test.ts   |    0
 .../tui}/src/__tests__/stateIsolation.test.ts      |    0
 .../tui}/src/__tests__/statusBarTicker.test.ts     |    0
 .../tui}/src/__tests__/statusRule.test.ts          |    0
 .../tui}/src/__tests__/streamingMarkdown.test.ts   |    0
 .../tui}/src/__tests__/subagentTree.test.ts        |    0
 {ui-tui => apps/tui}/src/__tests__/syntax.test.ts  |    0
 .../tui}/src/__tests__/terminalModes.test.ts       |    0
 .../tui}/src/__tests__/terminalParity.test.ts      |    0
 .../tui}/src/__tests__/terminalSetup.test.ts       |    0
 {ui-tui => apps/tui}/src/__tests__/termux.test.ts  |    0
 .../src/__tests__/termuxComposerLayout.test.ts     |    0
 {ui-tui => apps/tui}/src/__tests__/text.test.ts    |    0
 .../tui}/src/__tests__/textInputBurstInput.test.ts |    0
 .../__tests__/textInputCursorSourceOfTruth.test.ts |    0
 .../tui}/src/__tests__/textInputFastEcho.test.ts   |    0
 .../tui}/src/__tests__/textInputLineNav.test.ts    |    0
 .../src/__tests__/textInputPassThrough.test.ts     |    0
 .../tui}/src/__tests__/textInputRightClick.test.ts |    0
 .../tui}/src/__tests__/textInputWrap.test.ts       |    0
 {ui-tui => apps/tui}/src/__tests__/theme.test.ts   |    0
 .../tui}/src/__tests__/turnStore.test.ts           |    0
 .../tui}/src/__tests__/useCompletion.test.ts       |    0
 .../tui}/src/__tests__/useComposerState.test.ts    |    0
 .../tui}/src/__tests__/useConfigSync.test.ts       |    0
 .../tui}/src/__tests__/useInputHandlers.test.ts    |    0
 .../tui}/src/__tests__/useQueue.test.ts            |    0
 .../tui}/src/__tests__/useSessionLifecycle.test.ts |    0
 .../src/__tests__/useVirtualHistoryHeights.test.ts |    0
 .../tui}/src/__tests__/viewport.test.ts            |    0
 .../tui}/src/__tests__/viewportStore.test.ts       |    0
 .../tui}/src/__tests__/virtualHeights.test.ts      |    0
 .../tui}/src/__tests__/virtualHistoryClamp.test.ts |    0
 .../__tests__/virtualHistoryOffsetCache.test.ts    |    0
 .../tui}/src/__tests__/wheelAccel.test.ts          |    0
 {ui-tui => apps/tui}/src/app.tsx                   |    0
 .../tui}/src/app/createGatewayEventHandler.ts      |    0
 {ui-tui => apps/tui}/src/app/createSlashHandler.ts |    0
 {ui-tui => apps/tui}/src/app/delegationStore.ts    |    0
 {ui-tui => apps/tui}/src/app/gatewayContext.tsx    |    0
 .../tui}/src/app/inputSelectionStore.ts            |    0
 {ui-tui => apps/tui}/src/app/interfaces.ts         |    0
 {ui-tui => apps/tui}/src/app/overlayStore.ts       |    0
 {ui-tui => apps/tui}/src/app/scroll.ts             |    0
 {ui-tui => apps/tui}/src/app/setupHandoff.ts       |    0
 .../tui}/src/app/slash/commands/core.ts            |    0
 .../tui}/src/app/slash/commands/debug.ts           |    0
 {ui-tui => apps/tui}/src/app/slash/commands/ops.ts |    0
 .../tui}/src/app/slash/commands/session.ts         |    0
 .../tui}/src/app/slash/commands/setup.ts           |    0
 {ui-tui => apps/tui}/src/app/slash/registry.ts     |    0
 {ui-tui => apps/tui}/src/app/slash/types.ts        |    0
 {ui-tui => apps/tui}/src/app/spawnHistoryStore.ts  |    0
 {ui-tui => apps/tui}/src/app/turnController.ts     |    0
 {ui-tui => apps/tui}/src/app/turnStore.ts          |    0
 {ui-tui => apps/tui}/src/app/uiStore.ts            |    0
 {ui-tui => apps/tui}/src/app/useComposerState.ts   |    0
 {ui-tui => apps/tui}/src/app/useConfigSync.ts      |    0
 {ui-tui => apps/tui}/src/app/useInputHandlers.ts   |    0
 .../tui}/src/app/useLongRunToolCharms.ts           |    0
 {ui-tui => apps/tui}/src/app/useMainApp.ts         |    0
 .../tui}/src/app/useSessionLifecycle.ts            |    0
 {ui-tui => apps/tui}/src/app/useSubmission.ts      |    0
 {ui-tui => apps/tui}/src/banner.ts                 |    0
 .../tui}/src/components/activeSessionSwitcher.tsx  |    0
 .../tui}/src/components/agentsOverlay.tsx          |    0
 {ui-tui => apps/tui}/src/components/appChrome.tsx  |    0
 {ui-tui => apps/tui}/src/components/appLayout.tsx  |    0
 .../tui}/src/components/appOverlays.tsx            |    0
 {ui-tui => apps/tui}/src/components/branding.tsx   |    0
 {ui-tui => apps/tui}/src/components/fpsOverlay.tsx |    0
 {ui-tui => apps/tui}/src/components/helpHint.tsx   |    0
 {ui-tui => apps/tui}/src/components/markdown.tsx   |    0
 .../tui}/src/components/maskedPrompt.tsx           |    0
 .../tui}/src/components/messageLine.tsx            |    0
 .../tui}/src/components/modelPicker.tsx            |    0
 .../tui}/src/components/overlayControls.tsx        |    0
 {ui-tui => apps/tui}/src/components/prompts.tsx    |    0
 .../tui}/src/components/queuedMessages.tsx         |    0
 .../tui}/src/components/sessionPicker.tsx          |    0
 {ui-tui => apps/tui}/src/components/skillsHub.tsx  |    0
 .../tui}/src/components/streamingAssistant.tsx     |    0
 .../tui}/src/components/streamingMarkdown.tsx      |    0
 {ui-tui => apps/tui}/src/components/textInput.tsx  |    0
 {ui-tui => apps/tui}/src/components/themed.tsx     |    0
 {ui-tui => apps/tui}/src/components/thinking.tsx   |    0
 {ui-tui => apps/tui}/src/components/todoPanel.tsx  |    0
 {ui-tui => apps/tui}/src/config/env.ts             |    0
 {ui-tui => apps/tui}/src/config/limits.ts          |    0
 {ui-tui => apps/tui}/src/config/timing.ts          |    0
 {ui-tui => apps/tui}/src/content/charms.ts         |    0
 {ui-tui => apps/tui}/src/content/faces.ts          |    0
 {ui-tui => apps/tui}/src/content/fortunes.ts       |    0
 {ui-tui => apps/tui}/src/content/hotkeys.ts        |    0
 {ui-tui => apps/tui}/src/content/placeholders.ts   |    0
 {ui-tui => apps/tui}/src/content/setup.ts          |    0
 {ui-tui => apps/tui}/src/content/verbs.ts          |    0
 {ui-tui => apps/tui}/src/domain/details.ts         |    0
 {ui-tui => apps/tui}/src/domain/messages.ts        |    0
 {ui-tui => apps/tui}/src/domain/paths.ts           |    0
 {ui-tui => apps/tui}/src/domain/providers.ts       |    0
 {ui-tui => apps/tui}/src/domain/roles.ts           |    0
 {ui-tui => apps/tui}/src/domain/slash.ts           |    0
 {ui-tui => apps/tui}/src/domain/usage.ts           |    0
 {ui-tui => apps/tui}/src/domain/viewport.ts        |    0
 {ui-tui => apps/tui}/src/entry.tsx                 |    0
 {ui-tui => apps/tui}/src/gatewayClient.ts          |    0
 {ui-tui => apps/tui}/src/gatewayTypes.ts           |    0
 {ui-tui => apps/tui}/src/hooks/useCompletion.ts    |    0
 {ui-tui => apps/tui}/src/hooks/useGitBranch.ts     |    0
 {ui-tui => apps/tui}/src/hooks/useInputHistory.ts  |    0
 {ui-tui => apps/tui}/src/hooks/useQueue.ts         |    0
 .../tui}/src/hooks/useVirtualHistory.ts            |    0
 {ui-tui => apps/tui}/src/lib/circularBuffer.ts     |    0
 {ui-tui => apps/tui}/src/lib/clipboard.ts          |    0
 {ui-tui => apps/tui}/src/lib/editor.test.ts        |    0
 {ui-tui => apps/tui}/src/lib/editor.ts             |    0
 {ui-tui => apps/tui}/src/lib/emoji.ts              |    0
 {ui-tui => apps/tui}/src/lib/externalCli.ts        |    0
 {ui-tui => apps/tui}/src/lib/externalLink.ts       |    0
 {ui-tui => apps/tui}/src/lib/forceTruecolor.ts     |    0
 {ui-tui => apps/tui}/src/lib/fpsStore.ts           |    0
 {ui-tui => apps/tui}/src/lib/gracefulExit.ts       |    0
 {ui-tui => apps/tui}/src/lib/history.ts            |    0
 {ui-tui => apps/tui}/src/lib/inputMetrics.ts       |    0
 {ui-tui => apps/tui}/src/lib/liveProgress.test.ts  |    0
 {ui-tui => apps/tui}/src/lib/liveProgress.ts       |    0
 {ui-tui => apps/tui}/src/lib/mathUnicode.ts        |    0
 {ui-tui => apps/tui}/src/lib/memory.ts             |    0
 {ui-tui => apps/tui}/src/lib/memoryMonitor.ts      |    0
 {ui-tui => apps/tui}/src/lib/messages.test.ts      |    0
 {ui-tui => apps/tui}/src/lib/messages.ts           |    0
 .../tui}/src/lib/openExternalUrl.test.ts           |    0
 {ui-tui => apps/tui}/src/lib/openExternalUrl.ts    |    0
 {ui-tui => apps/tui}/src/lib/osc52.ts              |    0
 {ui-tui => apps/tui}/src/lib/perfPane.tsx          |    0
 {ui-tui => apps/tui}/src/lib/platform.ts           |    0
 {ui-tui => apps/tui}/src/lib/precisionWheel.ts     |    0
 {ui-tui => apps/tui}/src/lib/prompt.ts             |    0
 {ui-tui => apps/tui}/src/lib/reasoning.ts          |    0
 {ui-tui => apps/tui}/src/lib/rpc.ts                |    0
 {ui-tui => apps/tui}/src/lib/subagentTree.ts       |    0
 {ui-tui => apps/tui}/src/lib/syntax.ts             |    0
 {ui-tui => apps/tui}/src/lib/terminalModes.ts      |    0
 {ui-tui => apps/tui}/src/lib/terminalParity.ts     |    0
 {ui-tui => apps/tui}/src/lib/terminalSetup.ts      |    0
 {ui-tui => apps/tui}/src/lib/termux.ts             |    0
 {ui-tui => apps/tui}/src/lib/text.test.ts          |    0
 {ui-tui => apps/tui}/src/lib/text.ts               |    0
 {ui-tui => apps/tui}/src/lib/todo.test.ts          |    0
 {ui-tui => apps/tui}/src/lib/todo.ts               |    0
 {ui-tui => apps/tui}/src/lib/viewportStore.ts      |    0
 {ui-tui => apps/tui}/src/lib/virtualHeights.ts     |    0
 {ui-tui => apps/tui}/src/lib/wheelAccel.ts         |    0
 {ui-tui => apps/tui}/src/protocol/interpolation.ts |    0
 {ui-tui => apps/tui}/src/protocol/paste.ts         |    0
 {ui-tui => apps/tui}/src/theme.ts                  |    2 +-
 {ui-tui => apps/tui}/src/types.ts                  |    0
 {ui-tui => apps/tui}/src/types/hermes-ink.d.ts     |    0
 {ui-tui => apps/tui}/tsconfig.build.json           |    0
 {ui-tui => apps/tui}/tsconfig.json                 |    0
 {ui-tui => apps/tui}/vitest.config.ts              |    0
 .../cli-config.yaml.example                        |    8 +-
 .env.example => config/env.example                 |    4 +-
 constraints-termux.txt => constraints/termux.txt   |    2 +-
 docs/README.md                                     |  244 ++
 README.zh-CN.md => docs/README.zh-CN.md            |   10 +-
 docs/assets/README.md                              |    5 +
 {assets => docs/assets}/banner.png                 |  Bin
 .../infographics/kanban-db-corruption-defense.png  |  Bin
 AGENTS.md => docs/contributing/AGENTS.md           |   98 +-
 .mailmap => docs/contributing/mailmap              |    0
 docs/examples/datagen-configs/README.md            |   12 +
 .../datagen-configs}/example_browser_tasks.jsonl   |    0
 .../examples/datagen-configs}/run_browser_tasks.sh |    2 +-
 .../datagen-configs}/trajectory_compression.yaml   |    0
 .../examples/datagen-configs}/web_research.yaml    |    6 +-
 docs/nanohermes/overview.md                        |   73 +
 docs/notes/README.md                               |    5 +
 .../notes/hermes-already-has-routines.md           |    0
 docs/packages.md                                   |  442 ++
 ...telegram-dm-user-managed-multisession-topics.md |    8 +-
 ...6-05-07-s6-overlay-dynamic-subagent-gateways.md |   14 +-
 .../2026-05-15-acp-zed-edit-approval-diffs.md      |    2 +-
 docs/plans/2026-06-18-upstream-sync-triage.md      |  600 +++
 {plans => docs/plans}/gemini-oauth-provider.md     |    8 +-
 {.plans => docs/plans}/openai-api-server.md        |    4 +-
 {.plans => docs/plans}/streaming-support.md        |   10 +-
 docs/releases/README.md                            |    5 +
 .../releases/RELEASE_v0.10.0.md                    |    0
 .../releases/RELEASE_v0.11.0.md                    |   10 +-
 .../releases/RELEASE_v0.12.0.md                    |    0
 .../releases/RELEASE_v0.13.0.md                    |    0
 .../releases/RELEASE_v0.14.0.md                    |    0
 .../releases/RELEASE_v0.15.0.md                    |   10 +-
 .../releases/RELEASE_v0.15.1.md                    |    0
 .../releases/RELEASE_v0.2.0.md                     |    2 +-
 .../releases/RELEASE_v0.3.0.md                     |    0
 .../releases/RELEASE_v0.4.0.md                     |    2 +-
 .../releases/RELEASE_v0.5.0.md                     |    0
 .../releases/RELEASE_v0.6.0.md                     |    0
 .../releases/RELEASE_v0.7.0.md                     |    0
 .../releases/RELEASE_v0.8.0.md                     |    0
 .../releases/RELEASE_v0.9.0.md                     |    0
 docs/repository-layout.md                          |  116 +
 docs/security/network-egress-isolation.md          |    8 +-
 {website => docs/site}/.gitignore                  |    0
 {website => docs/site}/README.md                   |    0
 .../site}/docs/developer-guide/_category_.json     |    0
 .../site}/docs/developer-guide/acp-internals.md    |    4 +-
 .../developer-guide/adding-platform-adapters.md    |   20 +-
 .../site}/docs/developer-guide/adding-providers.md |   30 +-
 .../site}/docs/developer-guide/adding-tools.md     |   10 +-
 .../site}/docs/developer-guide/agent-loop.md       |   10 +-
 .../site}/docs/developer-guide/architecture.md     |   32 +-
 .../docs/developer-guide/browser-supervisor.md     |    2 +-
 .../context-compression-and-caching.md             |    4 +-
 .../docs/developer-guide/context-engine-plugin.md  |    0
 .../site}/docs/developer-guide/contributing.md     |    8 +-
 .../site}/docs/developer-guide/creating-skills.md  |   14 +-
 .../site}/docs/developer-guide/cron-internals.md   |    0
 .../docs/developer-guide/extending-the-cli.md      |    4 +-
 .../docs/developer-guide/gateway-internals.md      |    0
 .../developer-guide/image-gen-provider-plugin.md   |    0
 .../docs/developer-guide/memory-provider-plugin.md |    8 +-
 .../docs/developer-guide/model-provider-plugin.md  |    0
 .../docs/developer-guide/plugin-llm-access.md      |    0
 .../developer-guide/programmatic-integration.md    |    0
 .../site}/docs/developer-guide/prompt-assembly.md  |    2 +-
 .../site}/docs/developer-guide/provider-runtime.md |    4 +-
 .../site}/docs/developer-guide/session-storage.md  |    2 +-
 .../site}/docs/developer-guide/tools-runtime.md    |   10 +-
 .../docs/developer-guide/trajectory-format.md      |    6 +-
 .../developer-guide/video-gen-provider-plugin.md   |    0
 .../developer-guide/web-search-provider-plugin.md  |    0
 .../site}/docs/getting-started/_category_.json     |    0
 .../site}/docs/getting-started/installation.md     |    0
 .../site}/docs/getting-started/learning-path.md    |    0
 .../site}/docs/getting-started/nix-setup.md        |   34 +-
 .../site}/docs/getting-started/quickstart.md       |    2 +-
 .../site}/docs/getting-started/termux.md           |   16 +-
 .../site}/docs/getting-started/updating.md         |    0
 {website => docs/site}/docs/guides/_category_.json |    0
 .../site}/docs/guides/automate-with-cron.md        |    0
 .../site}/docs/guides/automation-templates.md      |    2 +-
 {website => docs/site}/docs/guides/aws-bedrock.md  |    0
 .../site}/docs/guides/azure-foundry.md             |    2 +-
 .../site}/docs/guides/build-a-hermes-plugin.md     |    4 +-
 .../site}/docs/guides/cron-script-only.md          |    0
 .../site}/docs/guides/cron-troubleshooting.md      |    0
 .../site}/docs/guides/daily-briefing-bot.md        |    0
 .../site}/docs/guides/delegation-patterns.md       |    0
 .../site}/docs/guides/github-pr-review-agent.md    |    0
 .../site}/docs/guides/google-gemini.md             |    0
 .../site}/docs/guides/local-llm-on-mac.md          |    0
 .../site}/docs/guides/local-ollama-setup.md        |    0
 .../guides/microsoft-graph-app-registration.md     |    0
 .../site}/docs/guides/migrate-from-openclaw.md     |    0
 .../site}/docs/guides/minimax-oauth.md             |    0
 .../site}/docs/guides/oauth-over-ssh.md            |    2 +-
 .../docs/guides/operate-teams-meeting-pipeline.md  |    0
 .../site}/docs/guides/pipe-script-output.md        |    0
 .../site}/docs/guides/python-library.md            |    4 +-
 .../docs/guides/run-hermes-with-nous-portal.md     |    0
 .../site}/docs/guides/team-telegram-assistant.md   |    0
 {website => docs/site}/docs/guides/tips.md         |    0
 .../site}/docs/guides/use-mcp-with-hermes.md       |    0
 .../site}/docs/guides/use-soul-with-hermes.md      |    0
 .../docs/guides/use-voice-mode-with-hermes.md      |    0
 .../site}/docs/guides/webhook-github-pr-review.md  |    0
 .../site}/docs/guides/work-with-skills.md          |   11 +-
 .../site}/docs/guides/xai-grok-oauth.md            |    2 -
 {website => docs/site}/docs/index.mdx              |    0
 {website => docs/site}/docs/integrations/index.md  |    0
 .../site}/docs/integrations/nous-portal.md         |    0
 .../site}/docs/integrations/providers.md           |    0
 .../site}/docs/reference/_category_.json           |    0
 .../site}/docs/reference/cli-commands.md           |    2 +-
 .../site}/docs/reference/environment-variables.md  |    4 +-
 {website => docs/site}/docs/reference/faq.md       |    0
 .../site}/docs/reference/mcp-config-reference.md   |    0
 .../site}/docs/reference/model-catalog.md          |    4 +-
 .../docs/reference/optional-skills-catalog.md      |    6 +-
 .../site}/docs/reference/profile-commands.md       |    2 +-
 .../site}/docs/reference/skills-catalog.md         |   12 +-
 .../site}/docs/reference/slash-commands.md         |    4 +-
 .../site}/docs/reference/tools-reference.md        |    4 +-
 .../site}/docs/reference/toolsets-reference.md     |   16 +-
 .../site}/docs/user-guide/_category_.json          |    0
 .../docs/user-guide/checkpoints-and-rollback.md    |    2 +-
 {website => docs/site}/docs/user-guide/cli.md      |    0
 .../site}/docs/user-guide/configuration.md         |    2 +-
 .../site}/docs/user-guide/configuring-models.md    |    0
 {website => docs/site}/docs/user-guide/docker.md   |    6 +-
 .../site}/docs/user-guide/features/_category_.json |    0
 .../site}/docs/user-guide/features/acp.md          |    6 +-
 .../site}/docs/user-guide/features/api-server.md   |    0
 .../docs/user-guide/features/batch-processing.md   |   12 +-
 .../site}/docs/user-guide/features/browser.md      |    0
 .../docs/user-guide/features/built-in-plugins.md   |    0
 .../docs/user-guide/features/code-execution.md     |    0
 .../features/codex-app-server-runtime.md           |    0
 .../site}/docs/user-guide/features/computer-use.md |    2 +-
 .../docs/user-guide/features/context-files.md      |    0
 .../docs/user-guide/features/context-references.md |    0
 .../docs/user-guide/features/credential-pools.md   |    9 +-
 .../site}/docs/user-guide/features/cron.md         |    0
 .../site}/docs/user-guide/features/curator.md      |    4 +-
 .../site}/docs/user-guide/features/delegation.md   |    0
 .../docs/user-guide/features/deliverable-mode.md   |    0
 .../user-guide/features/extending-the-dashboard.md |    2 +-
 .../docs/user-guide/features/fallback-providers.md |    0
 .../site}/docs/user-guide/features/goals.md        |    0
 .../site}/docs/user-guide/features/honcho.md       |    0
 .../site}/docs/user-guide/features/hooks.md        |   16 +-
 .../docs/user-guide/features/image-generation.md   |    0
 .../docs/user-guide/features/kanban-tutorial.md    |    0
 .../user-guide/features/kanban-worker-lanes.md     |    0
 .../site}/docs/user-guide/features/kanban.md       |    0
 .../site}/docs/user-guide/features/lsp.md          |    0
 .../site}/docs/user-guide/features/mcp.md          |    6 +-
 .../docs/user-guide/features/memory-providers.md   |    0
 .../site}/docs/user-guide/features/memory.md       |    0
 .../site}/docs/user-guide/features/overview.md     |    0
 .../site}/docs/user-guide/features/personality.md  |    0
 .../site}/docs/user-guide/features/plugins.md      |    4 +-
 .../docs/user-guide/features/provider-routing.md   |    0
 .../site}/docs/user-guide/features/skills.md       |   24 +-
 .../site}/docs/user-guide/features/skins.md        |    0
 .../site}/docs/user-guide/features/spotify.md      |    0
 .../docs/user-guide/features/subscription-proxy.md |    0
 .../site}/docs/user-guide/features/tool-gateway.md |    0
 .../site}/docs/user-guide/features/tools.md        |    0
 .../site}/docs/user-guide/features/tts.md          |    0
 .../site}/docs/user-guide/features/vision.md       |    0
 .../site}/docs/user-guide/features/voice-mode.md   |    8 +-
 .../docs/user-guide/features/web-dashboard.md      |    2 +-
 .../site}/docs/user-guide/features/web-search.md   |    0
 .../site}/docs/user-guide/features/x-search.md     |    0
 .../site}/docs/user-guide/git-worktrees.md         |    0
 .../docs/user-guide/messaging/_category_.json      |    0
 .../site}/docs/user-guide/messaging/bluebubbles.md |    0
 .../site}/docs/user-guide/messaging/dingtalk.md    |    0
 .../site}/docs/user-guide/messaging/discord.md     |    0
 .../site}/docs/user-guide/messaging/email.md       |    0
 .../site}/docs/user-guide/messaging/feishu.md      |   36 +-
 .../site}/docs/user-guide/messaging/google_chat.md |    0
 .../docs/user-guide/messaging/homeassistant.md     |    0
 .../site}/docs/user-guide/messaging/index.md       |   16 +-
 .../site}/docs/user-guide/messaging/line.md        |    0
 .../site}/docs/user-guide/messaging/matrix.md      |    0
 .../site}/docs/user-guide/messaging/mattermost.md  |    0
 .../docs/user-guide/messaging/msgraph-webhook.md   |    0
 .../site}/docs/user-guide/messaging/ntfy.md        |    0
 .../site}/docs/user-guide/messaging/open-webui.md  |    0
 .../site}/docs/user-guide/messaging/qqbot.md       |    0
 .../site}/docs/user-guide/messaging/signal.md      |    0
 .../site}/docs/user-guide/messaging/simplex.md     |    0
 .../site}/docs/user-guide/messaging/slack.md       |    0
 .../site}/docs/user-guide/messaging/sms.md         |    0
 .../docs/user-guide/messaging/teams-meetings.md    |    0
 .../site}/docs/user-guide/messaging/teams.md       |    0
 .../site}/docs/user-guide/messaging/telegram.md    |    0
 .../site}/docs/user-guide/messaging/webhooks.md    |    0
 .../docs/user-guide/messaging/wecom-callback.md    |    0
 .../site}/docs/user-guide/messaging/wecom.md       |    0
 .../site}/docs/user-guide/messaging/weixin.md      |   19 -
 .../site}/docs/user-guide/messaging/whatsapp.md    |    0
 .../site}/docs/user-guide/messaging/yuanbao.md     |    0
 .../site}/docs/user-guide/profile-distributions.md |    2 +-
 {website => docs/site}/docs/user-guide/profiles.md |    8 +-
 .../site}/docs/user-guide/secrets/bitwarden.md     |    0
 .../site}/docs/user-guide/secrets/index.md         |    0
 {website => docs/site}/docs/user-guide/security.md |    0
 {website => docs/site}/docs/user-guide/sessions.md |    0
 .../skills/bundled/apple/apple-apple-notes.md      |    4 +-
 .../skills/bundled/apple/apple-apple-reminders.md  |   36 +-
 .../skills/bundled/apple/apple-findmy.md           |    4 +-
 .../skills/bundled/apple/apple-imessage.md         |    4 +-
 .../bundled/apple/apple-macos-computer-use.md      |    4 +-
 .../autonomous-ai-agents-claude-code.md            |    4 +-
 .../autonomous-ai-agents-codex.md                  |    4 +-
 .../autonomous-ai-agents-hermes-agent.md           |   26 +-
 .../autonomous-ai-agents-kanban-codex-lane.md      |    4 +-
 .../autonomous-ai-agents-opencode.md               |    4 +-
 .../creative/creative-architecture-diagram.md      |    4 +-
 .../skills/bundled/creative/creative-ascii-art.md  |    4 +-
 .../bundled/creative/creative-ascii-video.md       |    4 +-
 .../creative/creative-baoyu-article-illustrator.md |   30 +-
 .../bundled/creative/creative-baoyu-comic.md       |   26 +-
 .../bundled/creative/creative-baoyu-infographic.md |    4 +-
 .../bundled/creative/creative-claude-design.md     |    4 +-
 .../skills/bundled/creative/creative-comfyui.md    |    4 +-
 .../bundled/creative/creative-creative-ideation.md |    4 +-
 .../skills/bundled/creative/creative-design-md.md  |    4 +-
 .../skills/bundled/creative/creative-excalidraw.md |    4 +-
 .../skills/bundled/creative/creative-humanizer.md  |    4 +-
 .../bundled/creative/creative-manim-video.md       |    4 +-
 .../skills/bundled/creative/creative-p5js.md       |    4 +-
 .../skills/bundled/creative/creative-pixel-art.md  |    4 +-
 .../creative/creative-popular-web-designs.md       |    4 +-
 .../skills/bundled/creative/creative-pretext.md    |    4 +-
 .../skills/bundled/creative/creative-sketch.md     |    4 +-
 .../creative/creative-songwriting-and-ai-music.md  |    4 +-
 .../bundled/creative/creative-touchdesigner-mcp.md |    4 +-
 .../data-science-jupyter-live-kernel.md            |    4 +-
 .../bundled/devops/devops-kanban-orchestrator.md   |    4 +-
 .../skills/bundled/devops/devops-kanban-worker.md  |    5 +-
 .../bundled/devops/devops-webhook-subscriptions.md |    4 +-
 .../skills/bundled/dogfood/dogfood-dogfood.md      |    4 +-
 .../skills/bundled/email/email-himalaya.md         |    9 +-
 .../gaming/gaming-minecraft-modpack-server.md      |    4 +-
 .../skills/bundled/gaming/gaming-pokemon-player.md |    4 +-
 .../bundled/github/github-codebase-inspection.md   |    4 +-
 .../skills/bundled/github/github-github-auth.md    |    4 +-
 .../bundled/github/github-github-code-review.md    |    4 +-
 .../skills/bundled/github/github-github-issues.md  |    4 +-
 .../bundled/github/github-github-pr-workflow.md    |    4 +-
 .../github/github-github-repo-management.md        |    4 +-
 .../skills/bundled/mcp/mcp-native-mcp.md           |    4 +-
 .../skills/bundled/media/media-gif-search.md       |    6 +-
 .../skills/bundled/media/media-heartmula.md        |    4 +-
 .../skills/bundled/media/media-songsee.md          |    4 +-
 .../skills/bundled/media/media-spotify.md          |    4 +-
 .../skills/bundled/media/media-youtube-content.md  |    4 +-
 .../mlops-evaluation-lm-evaluation-harness.md      |   12 +-
 .../mlops/mlops-evaluation-weights-and-biases.md   |    4 +-
 .../skills/bundled/mlops/mlops-huggingface-hub.md  |    4 +-
 .../bundled/mlops/mlops-inference-llama-cpp.md     |   16 +-
 .../bundled/mlops/mlops-inference-obliteratus.md   |    4 +-
 .../skills/bundled/mlops/mlops-inference-vllm.md   |   12 +-
 .../bundled/mlops/mlops-models-audiocraft.md       |    8 +-
 .../bundled/mlops/mlops-models-segment-anything.md |   12 +-
 .../skills/bundled/mlops/mlops-research-dspy.md    |    4 +-
 .../bundled/note-taking/note-taking-obsidian.md    |    4 +-
 .../bundled/productivity/productivity-airtable.md  |    4 +-
 .../productivity/productivity-google-workspace.md  |    4 +-
 .../bundled/productivity/productivity-linear.md    |    4 +-
 .../bundled/productivity/productivity-maps.md      |    4 +-
 .../bundled/productivity/productivity-nano-pdf.md  |    4 +-
 .../bundled/productivity/productivity-notion.md    |    4 +-
 .../productivity/productivity-ocr-and-documents.md |    4 +-
 .../productivity/productivity-powerpoint.md        |   12 +-
 .../productivity-teams-meeting-pipeline.md         |    4 +-
 .../bundled/red-teaming/red-teaming-godmode.md     |    4 +-
 .../skills/bundled/research/research-arxiv.md      |    4 +-
 .../bundled/research/research-blogwatcher.md       |    4 +-
 .../skills/bundled/research/research-llm-wiki.md   |    4 +-
 .../skills/bundled/research/research-polymarket.md |    4 +-
 .../research/research-research-paper-writing.md    |   54 +-
 .../bundled/smart-home/smart-home-openhue.md       |    4 +-
 .../bundled/social-media/social-media-xurl.md      |    4 +-
 ...re-development-debugging-hermes-tui-commands.md |   24 +-
 ...are-development-hermes-agent-skill-authoring.md |    6 +-
 ...-development-hermes-s6-container-supervision.md |   36 +-
 .../software-development-node-inspect-debugger.md  |   22 +-
 .../software-development-plan.md                   |    4 +-
 .../software-development-python-debugpy.md         |    6 +-
 .../software-development-requesting-code-review.md |    4 +-
 .../software-development-spike.md                  |    4 +-
 ...ware-development-subagent-driven-development.md |    4 +-
 .../software-development-systematic-debugging.md   |    4 +-
 ...software-development-test-driven-development.md |    4 +-
 .../software-development-writing-plans.md          |    4 +-
 .../skills/bundled/yuanbao/yuanbao-yuanbao.md      |    4 +-
 .../site}/docs/user-guide/skills/godmode.md        |    0
 .../docs/user-guide/skills/google-workspace.md     |    0
 .../autonomous-ai-agents-blackbox.md               |    4 +-
 .../autonomous-ai-agents-honcho.md                 |    4 +-
 .../autonomous-ai-agents-openhands.md              |    4 +-
 .../skills/optional/blockchain/blockchain-evm.md   |    4 +-
 .../optional/blockchain/blockchain-hyperliquid.md  |    4 +-
 .../optional/blockchain/blockchain-solana.md       |    4 +-
 .../communication-one-three-one-rule.md            |    4 +-
 .../optional/creative/creative-blender-mcp.md      |    4 +-
 .../optional/creative/creative-concept-diagrams.md |    4 +-
 .../optional/creative/creative-hyperframes.md      |   28 +-
 .../creative/creative-kanban-video-orchestrator.md |   16 +-
 .../optional/creative/creative-meme-generation.md  |    4 +-
 .../skills/optional/devops/devops-cli.md           |    4 +-
 .../optional/devops/devops-docker-management.md    |    4 +-
 .../skills/optional/devops/devops-pinggy-tunnel.md |    4 +-
 .../skills/optional/devops/devops-watchers.md      |    4 +-
 .../dogfood/dogfood-adversarial-ux-test.md         |    4 +-
 .../skills/optional/email/email-agentmail.md       |    4 +-
 .../optional/finance/finance-3-statement-model.md  |    8 +-
 .../optional/finance/finance-comps-analysis.md     |    4 +-
 .../skills/optional/finance/finance-dcf-model.md   |    8 +-
 .../optional/finance/finance-excel-author.md       |    4 +-
 .../skills/optional/finance/finance-lbo-model.md   |    4 +-
 .../optional/finance/finance-merger-model.md       |    4 +-
 .../skills/optional/finance/finance-pptx-author.md |    4 +-
 .../skills/optional/finance/finance-stocks.md      |    4 +-
 .../optional/health/health-fitness-nutrition.md    |    4 +-
 .../optional/health/health-neuroskill-bci.md       |    4 +-
 .../user-guide/skills/optional/mcp/mcp-fastmcp.md  |    4 +-
 .../user-guide/skills/optional/mcp/mcp-mcporter.md |    4 +-
 .../migration/migration-openclaw-migration.md      |    4 +-
 .../skills/optional/mlops/mlops-accelerate.md      |   10 +-
 .../skills/optional/mlops/mlops-chroma.md          |    4 +-
 .../user-guide/skills/optional/mlops/mlops-clip.md |    4 +-
 .../skills/optional/mlops/mlops-faiss.md           |    4 +-
 .../skills/optional/mlops/mlops-flash-attention.md |    8 +-
 .../skills/optional/mlops/mlops-guidance.md        |    4 +-
 .../optional/mlops/mlops-huggingface-tokenizers.md |   12 +-
 .../optional/mlops/mlops-inference-outlines.md     |    4 +-
 .../skills/optional/mlops/mlops-instructor.md      |    4 +-
 .../skills/optional/mlops/mlops-lambda-labs.md     |    8 +-
 .../skills/optional/mlops/mlops-llava.md           |    4 +-
 .../skills/optional/mlops/mlops-modal.md           |    8 +-
 .../skills/optional/mlops/mlops-nemo-curator.md    |    8 +-
 .../user-guide/skills/optional/mlops/mlops-peft.md |    8 +-
 .../skills/optional/mlops/mlops-pinecone.md        |    4 +-
 .../skills/optional/mlops/mlops-pytorch-fsdp.md    |    4 +-
 .../optional/mlops/mlops-pytorch-lightning.md      |   10 +-
 .../skills/optional/mlops/mlops-qdrant.md          |    8 +-
 .../skills/optional/mlops/mlops-saelens.md         |   10 +-
 .../skills/optional/mlops/mlops-simpo.md           |   10 +-
 .../skills/optional/mlops/mlops-slime.md           |    4 +-
 .../optional/mlops/mlops-stable-diffusion.md       |    8 +-
 .../skills/optional/mlops/mlops-tensorrt-llm.md    |   10 +-
 .../skills/optional/mlops/mlops-torchtitan.md      |   12 +-
 .../optional/mlops/mlops-training-axolotl.md       |    4 +-
 .../mlops/mlops-training-trl-fine-tuning.md        |   16 +-
 .../optional/mlops/mlops-training-unsloth.md       |    4 +-
 .../skills/optional/mlops/mlops-whisper.md         |    4 +-
 .../optional/productivity/productivity-canvas.md   |    4 +-
 .../optional/productivity/productivity-here-now.md |    4 +-
 .../productivity-memento-flashcards.md             |    4 +-
 .../optional/productivity/productivity-shop-app.md |    4 +-
 .../optional/productivity/productivity-shopify.md  |    4 +-
 .../optional/productivity/productivity-siyuan.md   |    4 +-
 .../productivity/productivity-telephony.md         |    4 +-
 .../optional/research/research-bioinformatics.md   |    4 +-
 .../research/research-darwinian-evolver.md         |    4 +-
 .../optional/research/research-domain-intel.md     |    4 +-
 .../optional/research/research-drug-discovery.md   |    4 +-
 .../research/research-duckduckgo-search.md         |    4 +-
 .../research/research-gitnexus-explorer.md         |    8 +-
 .../research/research-osint-investigation.md       |    4 +-
 .../optional/research/research-parallel-cli.md     |    4 +-
 .../skills/optional/research/research-qmd.md       |    4 +-
 .../skills/optional/research/research-scrapling.md |    4 +-
 .../optional/research/research-searxng-search.md   |    4 +-
 .../skills/optional/security/security-1password.md |    4 +-
 .../optional/security/security-oss-forensics.md    |   32 +-
 .../skills/optional/security/security-sherlock.md  |    4 +-
 .../optional/security/security-web-pentest.md      |    4 +-
 .../software-development-code-wiki.md              |   30 +-
 .../software-development-rest-graphql-debug.md     |    4 +-
 .../web-development/web-development-page-agent.md  |    4 +-
 {website => docs/site}/docs/user-guide/tui.md      |    4 +-
 .../site}/docs/user-guide/windows-native.md        |    2 +-
 .../docs/user-guide/windows-wsl-quickstart.md      |   26 -
 {website => docs/site}/docs/user-stories.mdx       |    0
 {website => docs/site}/docusaurus.config.ts        |    2 +-
 .../current/developer-guide/acp-internals.md       |    4 +-
 .../developer-guide/adding-platform-adapters.md    |   20 +-
 .../current/developer-guide/adding-providers.md    |   30 +-
 .../current/developer-guide/adding-tools.md        |   10 +-
 .../current/developer-guide/agent-loop.md          |   10 +-
 .../current/developer-guide/architecture.md        |   26 +-
 .../current/developer-guide/browser-supervisor.md  |    6 +-
 .../context-compression-and-caching.md             |    4 +-
 .../developer-guide/context-engine-plugin.md       |    0
 .../current/developer-guide/contributing.md        |    6 +-
 .../current/developer-guide/creating-skills.md     |    0
 .../current/developer-guide/cron-internals.md      |    0
 .../current/developer-guide/extending-the-cli.md   |    4 +-
 .../current/developer-guide/gateway-internals.md   |    0
 .../developer-guide/image-gen-provider-plugin.md   |    0
 .../developer-guide/memory-provider-plugin.md      |    8 +-
 .../developer-guide/model-provider-plugin.md       |    0
 .../current/developer-guide/plugin-llm-access.md   |    0
 .../developer-guide/programmatic-integration.md    |    0
 .../current/developer-guide/prompt-assembly.md     |    2 +-
 .../current/developer-guide/provider-runtime.md    |    4 +-
 .../current/developer-guide/session-storage.md     |    2 +-
 .../current/developer-guide/tools-runtime.md       |   10 +-
 .../current/developer-guide/trajectory-format.md   |    6 +-
 .../developer-guide/video-gen-provider-plugin.md   |    0
 .../developer-guide/web-search-provider-plugin.md  |    0
 .../current/getting-started/installation.md        |    0
 .../current/getting-started/learning-path.md       |    0
 .../current/getting-started/nix-setup.md           |   32 +-
 .../current/getting-started/quickstart.md          |    2 +-
 .../current/getting-started/termux.md              |   16 +-
 .../current/getting-started/updating.md            |    0
 .../current/guides/automate-with-cron.md           |    0
 .../current/guides/automation-templates.md         |    2 +-
 .../current/guides/aws-bedrock.md                  |    0
 .../current/guides/azure-foundry.md                |    2 +-
 .../current/guides/build-a-hermes-plugin.md        |    4 +-
 .../current/guides/cron-script-only.md             |    0
 .../current/guides/cron-troubleshooting.md         |    0
 .../current/guides/daily-briefing-bot.md           |    0
 .../current/guides/delegation-patterns.md          |    0
 .../current/guides/github-pr-review-agent.md       |    0
 .../current/guides/google-gemini.md                |    0
 .../current/guides/local-llm-on-mac.md             |    0
 .../current/guides/local-ollama-setup.md           |    0
 .../guides/microsoft-graph-app-registration.md     |    0
 .../current/guides/migrate-from-openclaw.md        |    0
 .../current/guides/minimax-oauth.md                |    0
 .../current/guides/oauth-over-ssh.md               |    0
 .../guides/operate-teams-meeting-pipeline.md       |    0
 .../current/guides/pipe-script-output.md           |    0
 .../current/guides/python-library.md               |    4 +-
 .../current/guides/run-hermes-with-nous-portal.md  |    0
 .../current/guides/team-telegram-assistant.md      |    0
 .../current/guides/tips.md                         |    0
 .../current/guides/use-mcp-with-hermes.md          |    0
 .../current/guides/use-soul-with-hermes.md         |    0
 .../current/guides/use-voice-mode-with-hermes.md   |    0
 .../current/guides/webhook-github-pr-review.md     |    0
 .../current/guides/work-with-skills.md             |    0
 .../current/guides/xai-grok-oauth.md               |    0
 .../current/index.mdx                              |    0
 .../current/integrations/index.md                  |    0
 .../current/integrations/nous-portal.md            |    0
 .../current/integrations/providers.md              |    0
 .../current/reference/cli-commands.md              |    0
 .../current/reference/environment-variables.md     |    2 +-
 .../current/reference/faq.md                       |    0
 .../current/reference/mcp-config-reference.md      |    0
 .../current/reference/model-catalog.md             |    4 +-
 .../current/reference/optional-skills-catalog.md   |    0
 .../current/reference/profile-commands.md          |    0
 .../current/reference/skills-catalog.md            |    2 +-
 .../current/reference/slash-commands.md            |    2 +-
 .../current/reference/tools-reference.md           |    4 +-
 .../current/reference/toolsets-reference.md        |   16 +-
 .../current/user-guide/checkpoints-and-rollback.md |    2 +-
 .../current/user-guide/cli.md                      |    0
 .../current/user-guide/configuration.md            |    2 +-
 .../current/user-guide/configuring-models.md       |    0
 .../current/user-guide/docker.md                   |    6 +-
 .../current/user-guide/features/acp.md             |    6 +-
 .../current/user-guide/features/api-server.md      |    0
 .../user-guide/features/batch-processing.md        |   12 +-
 .../current/user-guide/features/browser.md         |    0
 .../user-guide/features/built-in-plugins.md        |    0
 .../current/user-guide/features/code-execution.md  |    0
 .../features/codex-app-server-runtime.md           |    0
 .../current/user-guide/features/computer-use.md    |    0
 .../current/user-guide/features/context-files.md   |    0
 .../user-guide/features/context-references.md      |    0
 .../user-guide/features/credential-pools.md        |    9 +-
 .../current/user-guide/features/cron.md            |    0
 .../current/user-guide/features/curator.md         |    0
 .../current/user-guide/features/delegation.md      |    0
 .../user-guide/features/deliverable-mode.md        |    0
 .../user-guide/features/extending-the-dashboard.md |    2 +-
 .../user-guide/features/fallback-providers.md      |    0
 .../current/user-guide/features/goals.md           |    0
 .../current/user-guide/features/honcho.md          |    0
 .../current/user-guide/features/hooks.md           |   16 +-
 .../user-guide/features/image-generation.md        |    0
 .../current/user-guide/features/kanban-tutorial.md |    0
 .../user-guide/features/kanban-worker-lanes.md     |    0
 .../current/user-guide/features/kanban.md          |    0
 .../current/user-guide/features/lsp.md             |    0
 .../current/user-guide/features/mcp.md             |    0
 .../user-guide/features/memory-providers.md        |    0
 .../current/user-guide/features/memory.md          |    0
 .../current/user-guide/features/overview.md        |    0
 .../current/user-guide/features/personality.md     |    0
 .../current/user-guide/features/plugins.md         |    2 +-
 .../user-guide/features/provider-routing.md        |    0
 .../current/user-guide/features/skills.md          |    0
 .../current/user-guide/features/skins.md           |    0
 .../current/user-guide/features/spotify.md         |    0
 .../user-guide/features/subscription-proxy.md      |    0
 .../current/user-guide/features/tool-gateway.md    |    0
 .../current/user-guide/features/tools.md           |    0
 .../current/user-guide/features/tts.md             |    0
 .../current/user-guide/features/vision.md          |    0
 .../current/user-guide/features/voice-mode.md      |    8 +-
 .../current/user-guide/features/web-dashboard.md   |    2 +-
 .../current/user-guide/features/web-search.md      |    0
 .../current/user-guide/features/x-search.md        |    0
 .../current/user-guide/git-worktrees.md            |    0
 .../current/user-guide/messaging/bluebubbles.md    |    0
 .../current/user-guide/messaging/dingtalk.md       |    0
 .../current/user-guide/messaging/discord.md        |    0
 .../current/user-guide/messaging/email.md          |    0
 .../current/user-guide/messaging/feishu.md         |    2 +-
 .../current/user-guide/messaging/google_chat.md    |    0
 .../current/user-guide/messaging/homeassistant.md  |    0
 .../current/user-guide/messaging/index.md          |   16 +-
 .../current/user-guide/messaging/line.md           |    0
 .../current/user-guide/messaging/matrix.md         |    0
 .../current/user-guide/messaging/mattermost.md     |    0
 .../user-guide/messaging/msgraph-webhook.md        |    0
 .../current/user-guide/messaging/ntfy.md           |    0
 .../current/user-guide/messaging/open-webui.md     |    0
 .../current/user-guide/messaging/qqbot.md          |    0
 .../current/user-guide/messaging/signal.md         |    0
 .../current/user-guide/messaging/simplex.md        |    0
 .../current/user-guide/messaging/slack.md          |    0
 .../current/user-guide/messaging/sms.md            |    0
 .../current/user-guide/messaging/teams-meetings.md |    0
 .../current/user-guide/messaging/teams.md          |    0
 .../current/user-guide/messaging/telegram.md       |    0
 .../current/user-guide/messaging/webhooks.md       |    0
 .../current/user-guide/messaging/wecom-callback.md |    0
 .../current/user-guide/messaging/wecom.md          |    0
 .../current/user-guide/messaging/weixin.md         |    0
 .../current/user-guide/messaging/whatsapp.md       |    0
 .../current/user-guide/messaging/yuanbao.md        |    0
 .../current/user-guide/profile-distributions.md    |    0
 .../current/user-guide/profiles.md                 |    0
 .../current/user-guide/secrets/bitwarden.md        |    0
 .../current/user-guide/secrets/index.md            |    0
 .../current/user-guide/security.md                 |    0
 .../current/user-guide/sessions.md                 |    0
 .../skills/bundled/apple/apple-apple-notes.md      |    2 +-
 .../skills/bundled/apple/apple-apple-reminders.md  |    2 +-
 .../skills/bundled/apple/apple-findmy.md           |    2 +-
 .../skills/bundled/apple/apple-imessage.md         |    2 +-
 .../bundled/apple/apple-macos-computer-use.md      |    2 +-
 .../autonomous-ai-agents-claude-code.md            |    2 +-
 .../autonomous-ai-agents-codex.md                  |    2 +-
 .../autonomous-ai-agents-hermes-agent.md           |   24 +-
 .../autonomous-ai-agents-opencode.md               |    2 +-
 .../creative/creative-architecture-diagram.md      |    2 +-
 .../skills/bundled/creative/creative-ascii-art.md  |    2 +-
 .../bundled/creative/creative-ascii-video.md       |    2 +-
 .../creative/creative-baoyu-article-illustrator.md |    2 +-
 .../bundled/creative/creative-baoyu-comic.md       |    2 +-
 .../bundled/creative/creative-baoyu-infographic.md |    2 +-
 .../bundled/creative/creative-claude-design.md     |    2 +-
 .../skills/bundled/creative/creative-comfyui.md    |    2 +-
 .../bundled/creative/creative-creative-ideation.md |    2 +-
 .../skills/bundled/creative/creative-design-md.md  |    2 +-
 .../skills/bundled/creative/creative-excalidraw.md |    2 +-
 .../skills/bundled/creative/creative-humanizer.md  |    2 +-
 .../bundled/creative/creative-manim-video.md       |    2 +-
 .../skills/bundled/creative/creative-p5js.md       |    2 +-
 .../skills/bundled/creative/creative-pixel-art.md  |    2 +-
 .../creative/creative-popular-web-designs.md       |    2 +-
 .../skills/bundled/creative/creative-pretext.md    |    2 +-
 .../skills/bundled/creative/creative-sketch.md     |    2 +-
 .../creative/creative-songwriting-and-ai-music.md  |    2 +-
 .../bundled/creative/creative-touchdesigner-mcp.md |    2 +-
 .../data-science-jupyter-live-kernel.md            |    2 +-
 .../bundled/devops/devops-kanban-orchestrator.md   |    2 +-
 .../skills/bundled/devops/devops-kanban-worker.md  |    2 +-
 .../bundled/devops/devops-webhook-subscriptions.md |    2 +-
 .../skills/bundled/dogfood/dogfood-dogfood.md      |    2 +-
 .../skills/bundled/email/email-himalaya.md         |    2 +-
 .../gaming/gaming-minecraft-modpack-server.md      |    2 +-
 .../skills/bundled/gaming/gaming-pokemon-player.md |    2 +-
 .../bundled/github/github-codebase-inspection.md   |    2 +-
 .../skills/bundled/github/github-github-auth.md    |    2 +-
 .../bundled/github/github-github-code-review.md    |    2 +-
 .../skills/bundled/github/github-github-issues.md  |    2 +-
 .../bundled/github/github-github-pr-workflow.md    |    2 +-
 .../github/github-github-repo-management.md        |    2 +-
 .../skills/bundled/mcp/mcp-native-mcp.md           |    2 +-
 .../skills/bundled/media/media-gif-search.md       |    2 +-
 .../skills/bundled/media/media-heartmula.md        |    2 +-
 .../skills/bundled/media/media-songsee.md          |    2 +-
 .../skills/bundled/media/media-spotify.md          |    2 +-
 .../skills/bundled/media/media-youtube-content.md  |    2 +-
 .../mlops-evaluation-lm-evaluation-harness.md      |    2 +-
 .../mlops/mlops-evaluation-weights-and-biases.md   |    2 +-
 .../skills/bundled/mlops/mlops-huggingface-hub.md  |    2 +-
 .../bundled/mlops/mlops-inference-llama-cpp.md     |    2 +-
 .../bundled/mlops/mlops-inference-obliteratus.md   |    2 +-
 .../skills/bundled/mlops/mlops-inference-vllm.md   |    2 +-
 .../bundled/mlops/mlops-models-audiocraft.md       |    2 +-
 .../bundled/mlops/mlops-models-segment-anything.md |    2 +-
 .../skills/bundled/mlops/mlops-research-dspy.md    |    2 +-
 .../bundled/note-taking/note-taking-obsidian.md    |    2 +-
 .../bundled/productivity/productivity-airtable.md  |    2 +-
 .../productivity/productivity-google-workspace.md  |    2 +-
 .../bundled/productivity/productivity-linear.md    |    2 +-
 .../bundled/productivity/productivity-maps.md      |    2 +-
 .../bundled/productivity/productivity-nano-pdf.md  |    2 +-
 .../bundled/productivity/productivity-notion.md    |    2 +-
 .../productivity/productivity-ocr-and-documents.md |    2 +-
 .../productivity/productivity-powerpoint.md        |    2 +-
 .../productivity-teams-meeting-pipeline.md         |    2 +-
 .../bundled/red-teaming/red-teaming-godmode.md     |    2 +-
 .../skills/bundled/research/research-arxiv.md      |    2 +-
 .../bundled/research/research-blogwatcher.md       |    2 +-
 .../skills/bundled/research/research-llm-wiki.md   |    2 +-
 .../skills/bundled/research/research-polymarket.md |    2 +-
 .../research/research-research-paper-writing.md    |    2 +-
 .../bundled/smart-home/smart-home-openhue.md       |    2 +-
 .../bundled/social-media/social-media-xurl.md      |    2 +-
 ...re-development-debugging-hermes-tui-commands.md |   22 +-
 ...are-development-hermes-agent-skill-authoring.md |    4 +-
 .../software-development-node-inspect-debugger.md  |   20 +-
 .../software-development-plan.md                   |    2 +-
 .../software-development-python-debugpy.md         |    4 +-
 .../software-development-requesting-code-review.md |    2 +-
 .../software-development-spike.md                  |    2 +-
 ...ware-development-subagent-driven-development.md |    2 +-
 .../software-development-systematic-debugging.md   |    2 +-
 ...software-development-test-driven-development.md |    2 +-
 .../software-development-writing-plans.md          |    2 +-
 .../skills/bundled/yuanbao/yuanbao-yuanbao.md      |    2 +-
 .../current/user-guide/skills/godmode.md           |    0
 .../current/user-guide/skills/google-workspace.md  |    0
 .../autonomous-ai-agents-blackbox.md               |    2 +-
 .../autonomous-ai-agents-honcho.md                 |    2 +-
 .../skills/optional/blockchain/blockchain-evm.md   |    2 +-
 .../optional/blockchain/blockchain-hyperliquid.md  |    2 +-
 .../optional/blockchain/blockchain-solana.md       |    2 +-
 .../communication-one-three-one-rule.md            |    2 +-
 .../optional/creative/creative-blender-mcp.md      |    2 +-
 .../optional/creative/creative-concept-diagrams.md |    2 +-
 .../optional/creative/creative-hyperframes.md      |    2 +-
 .../creative/creative-kanban-video-orchestrator.md |    2 +-
 .../optional/creative/creative-meme-generation.md  |    2 +-
 .../skills/optional/devops/devops-cli.md           |    2 +-
 .../optional/devops/devops-docker-management.md    |    2 +-
 .../skills/optional/devops/devops-pinggy-tunnel.md |    2 +-
 .../skills/optional/devops/devops-watchers.md      |    2 +-
 .../dogfood/dogfood-adversarial-ux-test.md         |    2 +-
 .../skills/optional/email/email-agentmail.md       |    2 +-
 .../optional/finance/finance-3-statement-model.md  |    2 +-
 .../optional/finance/finance-comps-analysis.md     |    2 +-
 .../skills/optional/finance/finance-dcf-model.md   |    2 +-
 .../optional/finance/finance-excel-author.md       |    2 +-
 .../skills/optional/finance/finance-lbo-model.md   |    2 +-
 .../optional/finance/finance-merger-model.md       |    2 +-
 .../skills/optional/finance/finance-pptx-author.md |    2 +-
 .../skills/optional/finance/finance-stocks.md      |    2 +-
 .../optional/health/health-fitness-nutrition.md    |    2 +-
 .../optional/health/health-neuroskill-bci.md       |    2 +-
 .../user-guide/skills/optional/mcp/mcp-fastmcp.md  |    2 +-
 .../user-guide/skills/optional/mcp/mcp-mcporter.md |    2 +-
 .../migration/migration-openclaw-migration.md      |    2 +-
 .../skills/optional/mlops/mlops-accelerate.md      |    2 +-
 .../skills/optional/mlops/mlops-chroma.md          |    2 +-
 .../user-guide/skills/optional/mlops/mlops-clip.md |    2 +-
 .../skills/optional/mlops/mlops-faiss.md           |    2 +-
 .../skills/optional/mlops/mlops-flash-attention.md |    2 +-
 .../skills/optional/mlops/mlops-guidance.md        |    2 +-
 .../optional/mlops/mlops-huggingface-tokenizers.md |    2 +-
 .../optional/mlops/mlops-inference-outlines.md     |    2 +-
 .../skills/optional/mlops/mlops-instructor.md      |    2 +-
 .../skills/optional/mlops/mlops-lambda-labs.md     |    2 +-
 .../skills/optional/mlops/mlops-llava.md           |    2 +-
 .../skills/optional/mlops/mlops-modal.md           |    2 +-
 .../skills/optional/mlops/mlops-nemo-curator.md    |    2 +-
 .../user-guide/skills/optional/mlops/mlops-peft.md |    2 +-
 .../skills/optional/mlops/mlops-pinecone.md        |    2 +-
 .../skills/optional/mlops/mlops-pytorch-fsdp.md    |    2 +-
 .../optional/mlops/mlops-pytorch-lightning.md      |    2 +-
 .../skills/optional/mlops/mlops-qdrant.md          |    2 +-
 .../skills/optional/mlops/mlops-saelens.md         |    2 +-
 .../skills/optional/mlops/mlops-simpo.md           |    2 +-
 .../skills/optional/mlops/mlops-slime.md           |    2 +-
 .../optional/mlops/mlops-stable-diffusion.md       |    2 +-
 .../skills/optional/mlops/mlops-tensorrt-llm.md    |    2 +-
 .../skills/optional/mlops/mlops-torchtitan.md      |    2 +-
 .../optional/mlops/mlops-training-axolotl.md       |    2 +-
 .../mlops/mlops-training-trl-fine-tuning.md        |    2 +-
 .../optional/mlops/mlops-training-unsloth.md       |    2 +-
 .../skills/optional/mlops/mlops-whisper.md         |    2 +-
 .../optional/productivity/productivity-canvas.md   |    2 +-
 .../optional/productivity/productivity-here-now.md |    2 +-
 .../productivity-memento-flashcards.md             |    2 +-
 .../optional/productivity/productivity-shop-app.md |    2 +-
 .../optional/productivity/productivity-shopify.md  |    2 +-
 .../optional/productivity/productivity-siyuan.md   |    2 +-
 .../productivity/productivity-telephony.md         |    2 +-
 .../optional/research/research-bioinformatics.md   |    2 +-
 .../research/research-darwinian-evolver.md         |    2 +-
 .../optional/research/research-domain-intel.md     |    2 +-
 .../optional/research/research-drug-discovery.md   |    2 +-
 .../research/research-duckduckgo-search.md         |    2 +-
 .../research/research-gitnexus-explorer.md         |    6 +-
 .../research/research-osint-investigation.md       |    2 +-
 .../optional/research/research-parallel-cli.md     |    2 +-
 .../skills/optional/research/research-qmd.md       |    2 +-
 .../skills/optional/research/research-scrapling.md |    2 +-
 .../optional/research/research-searxng-search.md   |    2 +-
 .../skills/optional/security/security-1password.md |    2 +-
 .../optional/security/security-oss-forensics.md    |    2 +-
 .../skills/optional/security/security-sherlock.md  |    2 +-
 .../software-development-rest-graphql-debug.md     |    2 +-
 .../web-development/web-development-page-agent.md  |    2 +-
 .../current/user-guide/tui.md                      |    4 +-
 .../current/user-guide/windows-native.md           |    2 +-
 .../current/user-guide/windows-wsl-quickstart.md   |    0
 .../current/user-stories.mdx                       |    0
 {website => docs/site}/package-lock.json           |   68 +-
 {website => docs/site}/package.json                |    0
 {website => docs/site}/scripts/extract-skills.py   |   44 +-
 .../site}/scripts/generate-llms-txt.py             |   16 +-
 .../site}/scripts/generate-skill-docs.py           |   51 +-
 {website => docs/site}/scripts/prebuild.mjs        |   10 +-
 {website => docs/site}/sidebars.ts                 |    3 -
 .../src/components/UserStoriesCollage/index.tsx    |    2 +-
 .../UserStoriesCollage/styles.module.css           |    0
 {website => docs/site}/src/css/custom.css          |    0
 {website => docs/site}/src/pages/skills/index.tsx  |    0
 .../site}/src/pages/skills/styles.module.css       |    0
 {website => docs/site}/static/.nojekyll            |    0
 .../site}/static/api/model-catalog.json            |    6 +-
 .../site}/static/img/apple-touch-icon.png          |  Bin
 .../site}/static/img/docs/cli-layout.svg           |    0
 .../docs/dashboard-models/auxiliary-expanded.png   |  Bin
 .../static/img/docs/dashboard-models/overview.png  |  Bin
 .../img/docs/dashboard-models/picker-dialog.png    |  Bin
 .../img/docs/dashboard-models/use-as-dropdown.png  |  Bin
 .../site}/static/img/docs/session-recap.svg        |    0
 .../session-orchestrator-demo.mp4                  |  Bin
 .../session-orchestrator.png                       |  Bin
 .../site}/static/img/favicon-16x16.png             |  Bin
 .../site}/static/img/favicon-32x32.png             |  Bin
 {website => docs/site}/static/img/favicon.ico      |  Bin
 {website => docs/site}/static/img/favicon.svg      |    0
 .../site}/static/img/hermes-agent-banner.png       |  Bin
 .../img/kanban-tutorial/01-board-overview.png      |  Bin
 .../static/img/kanban-tutorial/02-board-flat.png   |  Bin
 .../img/kanban-tutorial/03-drawer-schema-task.png  |  Bin
 .../04b-drawer-retry-history-scrolled.png          |  Bin
 .../kanban-tutorial/06-drawer-crash-recovery.png   |  Bin
 .../img/kanban-tutorial/07-fleet-transcribes.png   |  Bin
 .../img/kanban-tutorial/08-pipeline-auth.png       |  Bin
 .../kanban-tutorial/09-drawer-pipeline-review.png  |  Bin
 .../img/kanban-tutorial/10-drawer-in-flight.png    |  Bin
 .../img/kanban-tutorial/11-drawer-gave-up.png      |  Bin
 {website => docs/site}/static/img/logo.png         |  Bin
 {website => docs/site}/static/img/nous-logo.png    |  Bin
 {website => docs/site}/tsconfig.json               |    0
 docs/upstream-sync.md                              |   67 +
 hermes_cli/__init__.py                             |    6 +-
 hermes_cli/_parser.py                              |   16 +
 hermes_cli/auth.py                                 |  869 +++-
 hermes_cli/auth_commands.py                        |   56 +-
 hermes_cli/backup.py                               |  103 +-
 hermes_cli/banner.py                               |  203 +-
 hermes_cli/browser_connect.py                      |    2 +-
 hermes_cli/build_info.py                           |    2 +-
 hermes_cli/callbacks.py                            |    6 +-
 hermes_cli/claw.py                                 |    6 +-
 hermes_cli/clipboard.py                            |    2 +-
 hermes_cli/codex_runtime_plugin_migration.py       |    5 +-
 hermes_cli/codex_runtime_switch.py                 |    2 +-
 hermes_cli/commands.py                             |   15 +-
 hermes_cli/completion.py                           |   10 +-
 hermes_cli/config.py                               |  532 ++-
 hermes_cli/container_boot.py                       |   76 +-
 hermes_cli/cron.py                                 |   41 +
 hermes_cli/curses_ui.py                            |  940 ++--
 hermes_cli/dashboard_auth/__init__.py              |    2 +
 hermes_cli/dashboard_auth/base.py                  |   62 +
 hermes_cli/dashboard_auth/login_page.py            |  162 +-
 hermes_cli/dashboard_auth/middleware.py            |  183 +-
 hermes_cli/dashboard_auth/routes.py                |  169 +-
 hermes_cli/dashboard_auth/ws_tickets.py            |   96 +-
 hermes_cli/dashboard_register.py                   |  300 ++
 hermes_cli/debug.py                                |  199 +-
 hermes_cli/dep_ensure.py                           |  155 +-
 hermes_cli/doctor.py                               |  139 +-
 hermes_cli/dump.py                                 |    2 +-
 hermes_cli/env_loader.py                           |   10 +-
 hermes_cli/gateway.py                              | 1694 ++++++--
 hermes_cli/gateway_windows.py                      |   53 +-
 hermes_cli/goals.py                                |  154 +-
 hermes_cli/hooks.py                                |    2 +-
 hermes_cli/inventory.py                            |  135 +
 hermes_cli/kanban.py                               |  144 +-
 hermes_cli/kanban_db.py                            |  727 +++-
 hermes_cli/kanban_diagnostics.py                   |   30 +
 hermes_cli/logs.py                                 |   10 +-
 hermes_cli/main.py                                 | 3733 ++++++++++++++--
 hermes_cli/managed_uv.py                           |  282 ++
 hermes_cli/mcp_catalog.py                          |   16 +-
 hermes_cli/mcp_config.py                           |   89 +-
 hermes_cli/mcp_startup.py                          |   59 +
 hermes_cli/memory_setup.py                         |   33 +-
 hermes_cli/model_catalog.py                        |    8 +-
 hermes_cli/model_switch.py                         |  272 +-
 hermes_cli/models.py                               |  407 +-
 hermes_cli/nous_account.py                         |  116 +-
 hermes_cli/nous_subscription.py                    |  440 +-
 hermes_cli/oneshot.py                              |   67 +-
 hermes_cli/package_manager/__init__.py             |    6 +
 hermes_cli/package_manager/cli.py                  |  682 +++
 hermes_cli/package_manager/registry.py             |  215 +
 hermes_cli/package_manager/state.py                |  142 +
 hermes_cli/partial_compress.py                     |  235 +
 hermes_cli/platforms.py                            |   14 +-
 hermes_cli/plugins.py                              |   30 +-
 hermes_cli/plugins_cmd.py                          |  219 +-
 hermes_cli/portal_cli.py                           |   85 +-
 hermes_cli/profile_describer.py                    |    2 +-
 hermes_cli/profile_distribution.py                 |    2 +-
 hermes_cli/profiles.py                             |  174 +-
 hermes_cli/prompt_size.py                          |  153 +
 hermes_cli/providers.py                            |   19 +-
 hermes_cli/proxy/adapters/base.py                  |    7 +-
 hermes_cli/proxy/adapters/nous_portal.py           |   42 +-
 hermes_cli/proxy/server.py                         |   11 +
 hermes_cli/pt_input_extras.py                      |   39 +-
 hermes_cli/pty_bridge.py                           |   43 +-
 hermes_cli/runtime_provider.py                     |   28 +-
 hermes_cli/security_advisories.py                  |    6 +-
 hermes_cli/security_audit.py                       |    2 +-
 hermes_cli/service_manager.py                      |   14 +-
 hermes_cli/setup.py                                |  489 +--
 hermes_cli/skills_hub.py                           |  163 +-
 hermes_cli/skin_engine.py                          |    2 +-
 hermes_cli/slack_cli.py                            |    2 +-
 hermes_cli/status.py                               |    6 +-
 hermes_cli/stdio.py                                |    2 +-
 hermes_cli/tips.py                                 |   13 +-
 hermes_cli/tools_config.py                         |  733 +++-
 hermes_cli/uninstall.py                            |  293 +-
 hermes_cli/voice.py                                |   22 +-
 hermes_cli/web_server.py                           | 4542 ++++++++++++++++++--
 hermes_cli/webhook.py                              |    6 +-
 Dockerfile => infra/docker/Dockerfile              |   51 +-
 .../docker/Dockerfile.dockerignore                 |    6 +-
 {docker => infra/docker}/SOUL.md                   |    0
 .../docker}/cont-init.d/015-supervise-perms        |    0
 .../docker}/cont-init.d/02-reconcile-profiles      |    0
 .../docker/docker-compose.windows.yml              |    8 +-
 .../docker/docker-compose.yml                      |   14 +-
 {docker => infra/docker}/entrypoint.sh             |   12 +-
 .hadolint.yaml => infra/docker/hadolint.yaml       |    8 +-
 {docker => infra/docker}/hermes-exec-shim.sh       |    0
 {docker => infra/docker}/main-wrapper.sh           |    2 +-
 .../docker}/s6-rc.d/dashboard/dependencies.d/base  |    0
 {docker => infra/docker}/s6-rc.d/dashboard/finish  |    0
 {docker => infra/docker}/s6-rc.d/dashboard/run     |    2 +-
 {docker => infra/docker}/s6-rc.d/dashboard/type    |    0
 .../s6-rc.d/main-hermes/dependencies.d/base        |    0
 {docker => infra/docker}/s6-rc.d/main-hermes/run   |    0
 {docker => infra/docker}/s6-rc.d/main-hermes/type  |    0
 .../docker}/s6-rc.d/user/contents.d/dashboard      |    0
 .../docker}/s6-rc.d/user/contents.d/main-hermes    |    0
 {docker => infra/docker}/stage2-hook.sh            |   16 +-
 infra/nanohermes/upstream-base.txt                 |    1 +
 infra/nanohermes/upstream-sync/2026-06-03.md       |  494 +++
 .../upstream-sync/2026-06-18/bucket-summary.md     |   74 +
 .../upstream-sync/2026-06-18/commits.txt           | 2058 +++++++++
 .../nanohermes/upstream-sync/2026-06-18/files.tsv  | 2323 ++++++++++
 .../upstream-sync/2026-06-18/snapshot.env          |    3 +
 {nix => infra/nix}/checks.nix                      |   26 +-
 {nix => infra/nix}/configMergeScript.nix           |    2 +-
 {nix => infra/nix}/devShell.nix                    |    2 +-
 flake.lock => infra/nix/flake.lock                 |    0
 flake.nix => infra/nix/flake.nix                   |   10 +-
 {nix => infra/nix}/hermes-agent.nix                |   31 +-
 {nix => infra/nix}/lib.nix                         |   20 +-
 {nix => infra/nix}/nixosModules.nix                |    2 +-
 {nix => infra/nix}/overlays.nix                    |    2 +-
 {nix => infra/nix}/packages.nix                    |    2 +-
 {nix => infra/nix}/python.nix                      |    4 +-
 {nix => infra/nix}/tui.nix                         |    6 +-
 {nix => infra/nix}/web.nix                         |    6 +-
 .../node/browser-tools/package-lock.json           |    0
 .../node/browser-tools/package.json                |    2 +-
 infra/packaging/build_backend.py                   |   30 +
 {packaging => infra/packaging}/homebrew/README.md  |    2 +-
 .../packaging}/homebrew/hermes-agent.rb            |    6 +-
 infra/packaging/setup.py                           |  277 ++
 .../autonomous-ai-agents/antigravity-cli/SKILL.md  |  177 -
 .../antigravity-cli/references/cli-docs.md         |   64 -
 optional-skills/autonomous-ai-agents/grok/SKILL.md |  301 --
 .../examples/apartment-floor-plan-conversion.md    |  244 --
 .../examples/automated-password-reset-flow.md      |  276 --
 .../examples/autonomous-llm-research-agent-flow.md |  240 --
 .../examples/banana-journey-tree-to-smoothie.md    |  161 -
 .../examples/commercial-aircraft-structure.md      |  209 -
 .../examples/cpu-ooo-microarchitecture.md          |  236 -
 .../examples/electricity-grid-flow.md              |  182 -
 .../examples/feature-film-production-pipeline.md   |  172 -
 .../examples/hospital-emergency-department-flow.md |  165 -
 .../examples/ml-benchmark-grouped-bar-chart.md     |  114 -
 .../examples/place-order-uml-sequence.md           |  325 --
 .../examples/smart-city-infrastructure.md          |  173 -
 .../examples/smartphone-layer-anatomy.md           |  154 -
 .../examples/sn2-reaction-mechanism.md             |  247 --
 .../examples/wind-turbine-structure.md             |  338 --
 plugins/video_gen/xai/plugin.yaml                  |    7 -
 pyproject.toml                                     |   58 +-
 .../acp/registry}/agent.json                       |    4 +-
 {acp_registry => resources/acp/registry}/icon.svg  |    0
 {locales => resources/locales}/af.yaml             |    2 +-
 {locales => resources/locales}/de.yaml             |    2 +-
 {locales => resources/locales}/en.yaml             |    0
 {locales => resources/locales}/es.yaml             |    2 +-
 {locales => resources/locales}/fr.yaml             |    2 +-
 {locales => resources/locales}/ga.yaml             |    2 +-
 {locales => resources/locales}/hu.yaml             |    2 +-
 {locales => resources/locales}/it.yaml             |    2 +-
 {locales => resources/locales}/ja.yaml             |    2 +-
 {locales => resources/locales}/ko.yaml             |    2 +-
 {locales => resources/locales}/pt.yaml             |    2 +-
 {locales => resources/locales}/ru.yaml             |    2 +-
 {locales => resources/locales}/tr.yaml             |    2 +-
 {locales => resources/locales}/uk.yaml             |    2 +-
 {locales => resources/locales}/zh-hant.yaml        |    2 +-
 {locales => resources/locales}/zh.yaml             |    2 +-
 .../optional-mcps}/linear/manifest.yaml            |    0
 .../optional-mcps}/n8n/manifest.yaml               |    0
 .../optional-skills}/DESCRIPTION.md                |    0
 .../autonomous-ai-agents/DESCRIPTION.md            |    0
 .../autonomous-ai-agents/blackbox/SKILL.md         |    0
 .../autonomous-ai-agents/honcho/SKILL.md           |    0
 .../autonomous-ai-agents/openhands/SKILL.md        |    0
 .../optional-skills}/blockchain/evm/SKILL.md       |    0
 .../blockchain/evm/scripts/evm_client.py           |    0
 .../blockchain/hyperliquid/SKILL.md                |    0
 .../hyperliquid/scripts/hyperliquid_client.py      |    0
 .../optional-skills}/blockchain/solana/SKILL.md    |    0
 .../blockchain/solana/scripts/solana_client.py     |    0
 .../optional-skills}/communication/DESCRIPTION.md  |    0
 .../communication/one-three-one-rule/SKILL.md      |    0
 .../optional-skills}/creative/blender-mcp/SKILL.md |    0
 .../creative/concept-diagrams/SKILL.md             |    0
 .../references/dashboard-patterns.md               |    0
 .../references/infrastructure-patterns.md          |    0
 .../references/physical-shape-cookbook.md          |    0
 .../concept-diagrams/templates/template.html       |    0
 .../optional-skills}/creative/hyperframes/SKILL.md |    0
 .../creative/hyperframes/references/cli.md         |    0
 .../creative/hyperframes/references/composition.md |    0
 .../creative/hyperframes/references/features.md    |    0
 .../creative/hyperframes/references/gsap.md        |    0
 .../hyperframes/references/troubleshooting.md      |    0
 .../hyperframes/references/website-to-video.md     |    0
 .../creative/hyperframes/scripts/setup.sh          |    0
 .../creative/kanban-video-orchestrator/SKILL.md    |    0
 .../kanban-video-orchestrator/assets/brief.md.tmpl |    0
 .../kanban-video-orchestrator/assets/setup.sh.tmpl |    0
 .../kanban-video-orchestrator/assets/soul.md.tmpl  |    0
 .../references/examples.md                         |    0
 .../kanban-video-orchestrator/references/intake.md |    0
 .../references/kanban-setup.md                     |    0
 .../references/monitoring.md                       |    0
 .../references/role-archetypes.md                  |    0
 .../references/tool-matrix.md                      |    0
 .../scripts/bootstrap_pipeline.py                  |    0
 .../kanban-video-orchestrator/scripts/monitor.py   |    0
 .../creative/meme-generation/EXAMPLES.md           |    0
 .../creative/meme-generation/SKILL.md              |    0
 .../creative/meme-generation/scripts/.gitignore    |    0
 .../meme-generation/scripts/generate_meme.py       |    0
 .../meme-generation/scripts/templates.json         |    0
 .../optional-skills}/devops/cli/SKILL.md           |    0
 .../devops/cli/references/app-discovery.md         |    0
 .../devops/cli/references/authentication.md        |    0
 .../devops/cli/references/cli-reference.md         |    0
 .../devops/cli/references/running-apps.md          |    0
 .../devops/docker-management/SKILL.md              |    0
 .../optional-skills}/devops/pinggy-tunnel/SKILL.md |    0
 .../optional-skills}/devops/watchers/SKILL.md      |    0
 .../devops/watchers/scripts/_watermark.py          |    0
 .../devops/watchers/scripts/watch_github.py        |    0
 .../devops/watchers/scripts/watch_http_json.py     |    0
 .../devops/watchers/scripts/watch_rss.py           |    0
 .../optional-skills}/dogfood/DESCRIPTION.md        |    0
 .../dogfood/adversarial-ux-test/SKILL.md           |    0
 .../optional-skills}/email/agentmail/SKILL.md      |    0
 .../finance/3-statement-model/SKILL.md             |    0
 .../3-statement-model/references/formatting.md     |    0
 .../3-statement-model/references/formulas.md       |    0
 .../3-statement-model/references/sec-filings.md    |    0
 .../finance/comps-analysis/SKILL.md                |    0
 .../optional-skills}/finance/dcf-model/SKILL.md    |    0
 .../finance/dcf-model/TROUBLESHOOTING.md           |    0
 .../finance/dcf-model/requirements.txt             |    0
 .../finance/dcf-model/scripts/validate_dcf.py      |    0
 .../optional-skills}/finance/excel-author/SKILL.md |    0
 .../finance/excel-author/scripts/recalc.py         |    0
 .../optional-skills}/finance/lbo-model/SKILL.md    |    0
 .../optional-skills}/finance/merger-model/SKILL.md |    0
 .../optional-skills}/finance/pptx-author/SKILL.md  |    0
 .../optional-skills}/finance/stocks/SKILL.md       |    0
 .../finance/stocks/scripts/stocks_client.py        |    0
 .../optional-skills}/health/DESCRIPTION.md         |    0
 .../health/fitness-nutrition/SKILL.md              |    0
 .../fitness-nutrition/references/FORMULAS.md       |    0
 .../health/fitness-nutrition/scripts/body_calc.py  |    0
 .../fitness-nutrition/scripts/nutrition_search.py  |    0
 .../health/neuroskill-bci/SKILL.md                 |    0
 .../health/neuroskill-bci/references/api.md        |    0
 .../health/neuroskill-bci/references/metrics.md    |    0
 .../health/neuroskill-bci/references/protocols.md  |    0
 .../optional-skills}/mcp/DESCRIPTION.md            |    0
 .../optional-skills}/mcp/fastmcp/SKILL.md          |    0
 .../mcp/fastmcp/references/fastmcp-cli.md          |    0
 .../mcp/fastmcp/scripts/scaffold_fastmcp.py        |    0
 .../mcp/fastmcp/templates/api_wrapper.py           |    0
 .../mcp/fastmcp/templates/database_server.py       |    0
 .../mcp/fastmcp/templates/file_processor.py        |    0
 .../optional-skills}/mcp/mcporter/SKILL.md         |    0
 .../optional-skills}/migration/DESCRIPTION.md      |    0
 .../migration/openclaw-migration/SKILL.md          |    0
 .../scripts/openclaw_to_hermes.py                  |    0
 .../optional-skills}/mlops/accelerate/SKILL.md     |    0
 .../mlops/accelerate/references/custom-plugins.md  |    0
 .../accelerate/references/megatron-integration.md  |    0
 .../mlops/accelerate/references/performance.md     |    0
 .../optional-skills}/mlops/chroma/SKILL.md         |    0
 .../mlops/chroma/references/integration.md         |    0
 .../optional-skills}/mlops/clip/SKILL.md           |    0
 .../mlops/clip/references/applications.md          |    0
 .../optional-skills}/mlops/faiss/SKILL.md          |    0
 .../mlops/faiss/references/index_types.md          |    0
 .../mlops/flash-attention/SKILL.md                 |    0
 .../mlops/flash-attention/references/benchmarks.md |    0
 .../references/transformers-integration.md         |    0
 .../optional-skills}/mlops/guidance/SKILL.md       |    0
 .../mlops/guidance/references/backends.md          |    0
 .../mlops/guidance/references/constraints.md       |    0
 .../mlops/guidance/references/examples.md          |    0
 .../mlops/huggingface-tokenizers/SKILL.md          |    0
 .../references/algorithms.md                       |    0
 .../references/integration.md                      |    0
 .../huggingface-tokenizers/references/pipeline.md  |    0
 .../huggingface-tokenizers/references/training.md  |    0
 .../mlops/inference/outlines/SKILL.md              |    0
 .../inference/outlines/references/backends.md      |    0
 .../inference/outlines/references/examples.md      |    0
 .../outlines/references/json_generation.md         |    0
 .../optional-skills}/mlops/instructor/SKILL.md     |    0
 .../mlops/instructor/references/examples.md        |    0
 .../mlops/instructor/references/providers.md       |    0
 .../mlops/instructor/references/validation.md      |    0
 .../optional-skills}/mlops/lambda-labs/SKILL.md    |    0
 .../mlops/lambda-labs/references/advanced-usage.md |    0
 .../lambda-labs/references/troubleshooting.md      |    0
 .../optional-skills}/mlops/llava/SKILL.md          |    0
 .../mlops/llava/references/training.md             |    0
 .../optional-skills}/mlops/modal/SKILL.md          |    0
 .../mlops/modal/references/advanced-usage.md       |    0
 .../mlops/modal/references/troubleshooting.md      |    0
 .../optional-skills}/mlops/nemo-curator/SKILL.md   |    0
 .../mlops/nemo-curator/references/deduplication.md |    0
 .../mlops/nemo-curator/references/filtering.md     |    0
 .../optional-skills}/mlops/peft/SKILL.md           |    0
 .../mlops/peft/references/advanced-usage.md        |    0
 .../mlops/peft/references/troubleshooting.md       |    0
 .../optional-skills}/mlops/pinecone/SKILL.md       |    0
 .../mlops/pinecone/references/deployment.md        |    0
 .../optional-skills}/mlops/pytorch-fsdp/SKILL.md   |    0
 .../mlops/pytorch-fsdp/references/index.md         |    0
 .../mlops/pytorch-fsdp/references/other.md         |    0
 .../mlops/pytorch-lightning/SKILL.md               |    0
 .../pytorch-lightning/references/callbacks.md      |    0
 .../pytorch-lightning/references/distributed.md    |    0
 .../references/hyperparameter-tuning.md            |    0
 .../optional-skills}/mlops/qdrant/SKILL.md         |    0
 .../mlops/qdrant/references/advanced-usage.md      |    0
 .../mlops/qdrant/references/troubleshooting.md     |    0
 .../optional-skills}/mlops/saelens/SKILL.md        |    0
 .../mlops/saelens/references/README.md             |    0
 .../mlops/saelens/references/api.md                |    0
 .../mlops/saelens/references/tutorials.md          |    0
 .../optional-skills}/mlops/simpo/SKILL.md          |    0
 .../mlops/simpo/references/datasets.md             |    0
 .../mlops/simpo/references/hyperparameters.md      |    0
 .../mlops/simpo/references/loss-functions.md       |    0
 .../optional-skills}/mlops/slime/SKILL.md          |    0
 .../mlops/slime/references/api-reference.md        |    0
 .../mlops/slime/references/troubleshooting.md      |    0
 .../mlops/stable-diffusion/SKILL.md                |    0
 .../stable-diffusion/references/advanced-usage.md  |    0
 .../stable-diffusion/references/troubleshooting.md |    0
 .../optional-skills}/mlops/tensorrt-llm/SKILL.md   |    0
 .../mlops/tensorrt-llm/references/multi-gpu.md     |    0
 .../mlops/tensorrt-llm/references/optimization.md  |    0
 .../mlops/tensorrt-llm/references/serving.md       |    0
 .../optional-skills}/mlops/torchtitan/SKILL.md     |    0
 .../mlops/torchtitan/references/checkpoint.md      |    0
 .../mlops/torchtitan/references/custom-models.md   |    0
 .../mlops/torchtitan/references/float8.md          |    0
 .../mlops/torchtitan/references/fsdp.md            |    0
 .../mlops/training/axolotl/SKILL.md                |    0
 .../mlops/training/axolotl/references/api.md       |    0
 .../training/axolotl/references/dataset-formats.md |    0
 .../mlops/training/axolotl/references/index.md     |    0
 .../mlops/training/axolotl/references/other.md     |    0
 .../mlops/training/trl-fine-tuning/SKILL.md        |    0
 .../trl-fine-tuning/references/dpo-variants.md     |    0
 .../trl-fine-tuning/references/grpo-training.md    |    0
 .../trl-fine-tuning/references/online-rl.md        |    0
 .../trl-fine-tuning/references/reward-modeling.md  |    0
 .../trl-fine-tuning/references/sft-training.md     |    0
 .../templates/basic_grpo_training.py               |    0
 .../mlops/training/unsloth/SKILL.md                |    0
 .../mlops/training/unsloth/references/index.md     |    0
 .../mlops/training/unsloth/references/llms-full.md |    0
 .../mlops/training/unsloth/references/llms-txt.md  |    0
 .../mlops/training/unsloth/references/llms.md      |    0
 .../optional-skills}/mlops/whisper/SKILL.md        |    0
 .../mlops/whisper/references/languages.md          |    0
 .../optional-skills}/productivity/canvas/SKILL.md  |    0
 .../productivity/canvas/scripts/canvas_api.py      |    0
 .../productivity/here-now/SKILL.md                 |    0
 .../productivity/here-now/scripts/drive.sh         |    0
 .../productivity/here-now/scripts/publish.sh       |    0
 .../productivity/memento-flashcards/SKILL.md       |    0
 .../memento-flashcards/scripts/memento_cards.py    |    0
 .../memento-flashcards/scripts/youtube_quiz.py     |    0
 .../productivity/shop-app/SKILL.md                 |    0
 .../optional-skills}/productivity/shopify/SKILL.md |    0
 .../optional-skills}/productivity/siyuan/SKILL.md  |    0
 .../productivity/telephony/SKILL.md                |    0
 .../productivity/telephony/scripts/telephony.py    |    0
 .../research/bioinformatics/SKILL.md               |    0
 .../research/darwinian-evolver/SKILL.md            |    0
 .../darwinian-evolver/scripts/parrot_openrouter.py |    0
 .../darwinian-evolver/scripts/show_snapshot.py     |    0
 .../templates/custom_problem_template.py           |    0
 .../research/domain-intel/SKILL.md                 |    0
 .../research/domain-intel/scripts/domain_intel.py  |    0
 .../research/drug-discovery/SKILL.md               |    0
 .../drug-discovery/references/ADMET_REFERENCE.md   |    0
 .../drug-discovery/scripts/chembl_target.py        |    0
 .../research/drug-discovery/scripts/ro5_screen.py  |    0
 .../research/duckduckgo-search/SKILL.md            |    0
 .../duckduckgo-search/scripts/duckduckgo.sh        |    0
 .../research/gitnexus-explorer/SKILL.md            |    4 +-
 .../research/gitnexus-explorer/scripts/proxy.mjs   |    0
 .../research/osint-investigation/SKILL.md          |    0
 .../references/sources/courtlistener.md            |    0
 .../references/sources/gdelt.md                    |    0
 .../references/sources/icij-offshore.md            |    0
 .../references/sources/nyc-acris.md                |    0
 .../references/sources/ofac-sdn.md                 |    0
 .../references/sources/opencorporates.md           |    0
 .../references/sources/sec-edgar.md                |    0
 .../references/sources/senate-ld.md                |    0
 .../references/sources/usaspending.md              |    0
 .../references/sources/wayback.md                  |    0
 .../references/sources/wikipedia.md                |    0
 .../research/osint-investigation/scripts/_http.py  |    0
 .../osint-investigation/scripts/_normalize.py      |    0
 .../osint-investigation/scripts/build_findings.py  |    0
 .../scripts/entity_resolution.py                   |    0
 .../scripts/fetch_courtlistener.py                 |    0
 .../osint-investigation/scripts/fetch_gdelt.py     |    0
 .../scripts/fetch_icij_offshore.py                 |    0
 .../osint-investigation/scripts/fetch_nyc_acris.py |    0
 .../osint-investigation/scripts/fetch_ofac_sdn.py  |    0
 .../scripts/fetch_opencorporates.py                |    0
 .../osint-investigation/scripts/fetch_sec_edgar.py |    0
 .../osint-investigation/scripts/fetch_senate_ld.py |    0
 .../scripts/fetch_usaspending.py                   |    0
 .../osint-investigation/scripts/fetch_wayback.py   |    0
 .../osint-investigation/scripts/fetch_wikipedia.py |    0
 .../osint-investigation/scripts/timing_analysis.py |    0
 .../templates/source-template.md                   |    0
 .../research/parallel-cli/SKILL.md                 |    0
 .../optional-skills}/research/qmd/SKILL.md         |    0
 .../optional-skills}/research/scrapling/SKILL.md   |    0
 .../research/searxng-search/SKILL.md               |    0
 .../research/searxng-search/scripts/searxng.sh     |    0
 .../optional-skills}/security/1password/SKILL.md   |    0
 .../security/1password/references/cli-examples.md  |    0
 .../security/1password/references/get-started.md   |    0
 .../optional-skills}/security/DESCRIPTION.md       |    0
 .../security/oss-forensics/SKILL.md                |    0
 .../oss-forensics/references/evidence-types.md     |    0
 .../references/github-archive-guide.md             |    0
 .../references/investigation-templates.md          |    0
 .../references/recovery-techniques.md              |    0
 .../oss-forensics/scripts/evidence-store.py        |    0
 .../oss-forensics/templates/forensic-report.md     |    0
 .../templates/malicious-package-report.md          |    0
 .../optional-skills}/security/sherlock/SKILL.md    |    0
 .../optional-skills}/security/web-pentest/SKILL.md |    0
 .../web-pentest/references/bypass-techniques.md    |    0
 .../references/exploitation-techniques.md          |    0
 .../web-pentest/references/scope-enforcement.md    |    0
 .../web-pentest/references/vuln-taxonomy.md        |    0
 .../security/web-pentest/scripts/recon-scan.sh     |    0
 .../web-pentest/templates/authorization.md         |    0
 .../web-pentest/templates/exploitation-queue.json  |    0
 .../web-pentest/templates/pentest-report.md        |    0
 .../software-development/code-wiki/SKILL.md        |    6 +-
 .../code-wiki/templates/README.md                  |    0
 .../code-wiki/templates/architecture.md            |    0
 .../code-wiki/templates/getting-started.md         |    0
 .../code-wiki/templates/module.md                  |    0
 .../rest-graphql-debug/SKILL.md                    |    0
 .../web-development/DESCRIPTION.md                 |    0
 .../web-development/page-agent/SKILL.md            |    0
 .../optional-skills}/yuanbao/SKILL.md              |    0
 resources/skills/.no-bundled-sync                  |    3 +
 {skills => resources/skills}/apple/DESCRIPTION.md  |    0
 .../skills}/apple/apple-notes/SKILL.md             |    0
 .../skills}/apple/apple-reminders/SKILL.md         |   32 -
 {skills => resources/skills}/apple/findmy/SKILL.md |    0
 .../skills}/apple/imessage/SKILL.md                |    0
 .../skills}/apple/macos-computer-use/SKILL.md      |    0
 .../skills}/autonomous-ai-agents/DESCRIPTION.md    |    0
 .../autonomous-ai-agents/claude-code/SKILL.md      |    0
 .../skills}/autonomous-ai-agents/codex/SKILL.md    |    0
 .../autonomous-ai-agents/hermes-agent/SKILL.md     |   22 +-
 .../kanban-codex-lane/SKILL.md                     |    0
 .../templates/pmb-codex-lane-prompt.md             |    0
 .../skills}/autonomous-ai-agents/opencode/SKILL.md |    0
 .../skills}/creative/DESCRIPTION.md                |    0
 .../skills}/creative/architecture-diagram/SKILL.md |    0
 .../architecture-diagram/templates/template.html   |    0
 .../skills}/creative/ascii-art/SKILL.md            |    0
 .../skills}/creative/ascii-video/README.md         |    0
 .../skills}/creative/ascii-video/SKILL.md          |    0
 .../ascii-video/references/architecture.md         |    0
 .../creative/ascii-video/references/composition.md |    0
 .../creative/ascii-video/references/effects.md     |    0
 .../creative/ascii-video/references/inputs.md      |    0
 .../ascii-video/references/optimization.md         |    0
 .../creative/ascii-video/references/scenes.md      |    0
 .../creative/ascii-video/references/shaders.md     |    0
 .../ascii-video/references/troubleshooting.md      |    0
 .../baoyu-article-illustrator/PORT_NOTES.md        |    0
 .../creative/baoyu-article-illustrator/SKILL.md    |    0
 .../baoyu-article-illustrator/prompts/system.md    |    0
 .../references/palettes/macaron.md                 |    0
 .../references/palettes/mono-ink.md                |    0
 .../references/palettes/neon.md                    |    0
 .../references/palettes/warm.md                    |    0
 .../references/prompt-construction.md              |    0
 .../references/style-presets.md                    |    0
 .../baoyu-article-illustrator/references/styles.md |    0
 .../references/styles/blueprint.md                 |    0
 .../references/styles/chalkboard.md                |    0
 .../references/styles/editorial.md                 |    0
 .../references/styles/elegant.md                   |    0
 .../references/styles/fantasy-animation.md         |    0
 .../references/styles/flat-doodle.md               |    0
 .../references/styles/flat.md                      |    0
 .../references/styles/ink-notes.md                 |    0
 .../references/styles/intuition-machine.md         |    0
 .../references/styles/minimal.md                   |    0
 .../references/styles/nature.md                    |    0
 .../references/styles/notion.md                    |    0
 .../references/styles/pixel-art.md                 |    0
 .../references/styles/playful.md                   |    0
 .../references/styles/retro.md                     |    0
 .../references/styles/scientific.md                |    0
 .../references/styles/screen-print.md              |    0
 .../references/styles/sketch-notes.md              |    0
 .../references/styles/sketch.md                    |    0
 .../references/styles/vector-illustration.md       |    0
 .../references/styles/vintage.md                   |    0
 .../references/styles/warm.md                      |    0
 .../references/styles/watercolor.md                |    0
 .../baoyu-article-illustrator/references/usage.md  |    0
 .../references/workflow.md                         |    0
 .../skills}/creative/baoyu-comic/PORT_NOTES.md     |    0
 .../skills}/creative/baoyu-comic/SKILL.md          |    0
 .../baoyu-comic/references/analysis-framework.md   |    0
 .../baoyu-comic/references/art-styles/chalk.md     |    0
 .../baoyu-comic/references/art-styles/ink-brush.md |    0
 .../references/art-styles/ligne-claire.md          |    0
 .../baoyu-comic/references/art-styles/manga.md     |    0
 .../references/art-styles/minimalist.md            |    0
 .../baoyu-comic/references/art-styles/realistic.md |    0
 .../baoyu-comic/references/auto-selection.md       |    0
 .../creative/baoyu-comic/references/base-prompt.md |    0
 .../baoyu-comic/references/character-template.md   |    0
 .../baoyu-comic/references/layouts/cinematic.md    |    0
 .../baoyu-comic/references/layouts/dense.md        |    0
 .../baoyu-comic/references/layouts/four-panel.md   |    0
 .../baoyu-comic/references/layouts/mixed.md        |    0
 .../baoyu-comic/references/layouts/splash.md       |    0
 .../baoyu-comic/references/layouts/standard.md     |    0
 .../baoyu-comic/references/layouts/webtoon.md      |    0
 .../baoyu-comic/references/ohmsha-guide.md         |    0
 .../baoyu-comic/references/partial-workflows.md    |    0
 .../references/presets/concept-story.md            |    0
 .../baoyu-comic/references/presets/four-panel.md   |    0
 .../baoyu-comic/references/presets/ohmsha.md       |    0
 .../baoyu-comic/references/presets/shoujo.md       |    0
 .../baoyu-comic/references/presets/wuxia.md        |    0
 .../baoyu-comic/references/storyboard-template.md  |    0
 .../baoyu-comic/references/tones/action.md         |    0
 .../baoyu-comic/references/tones/dramatic.md       |    0
 .../baoyu-comic/references/tones/energetic.md      |    0
 .../baoyu-comic/references/tones/neutral.md        |    0
 .../baoyu-comic/references/tones/romantic.md       |    0
 .../baoyu-comic/references/tones/vintage.md        |    0
 .../creative/baoyu-comic/references/tones/warm.md  |    0
 .../creative/baoyu-comic/references/workflow.md    |    0
 .../creative/baoyu-infographic/PORT_NOTES.md       |    0
 .../skills}/creative/baoyu-infographic/SKILL.md    |    0
 .../references/analysis-framework.md               |    0
 .../baoyu-infographic/references/base-prompt.md    |    0
 .../references/layouts/bento-grid.md               |    0
 .../references/layouts/binary-comparison.md        |    0
 .../baoyu-infographic/references/layouts/bridge.md |    0
 .../references/layouts/circular-flow.md            |    0
 .../references/layouts/comic-strip.md              |    0
 .../references/layouts/comparison-matrix.md        |    0
 .../references/layouts/dashboard.md                |    0
 .../references/layouts/dense-modules.md            |    0
 .../baoyu-infographic/references/layouts/funnel.md |    0
 .../references/layouts/hierarchical-layers.md      |    0
 .../references/layouts/hub-spoke.md                |    0
 .../references/layouts/iceberg.md                  |    0
 .../references/layouts/isometric-map.md            |    0
 .../baoyu-infographic/references/layouts/jigsaw.md |    0
 .../references/layouts/linear-progression.md       |    0
 .../references/layouts/periodic-table.md           |    0
 .../references/layouts/story-mountain.md           |    0
 .../references/layouts/structural-breakdown.md     |    0
 .../references/layouts/tree-branching.md           |    0
 .../references/layouts/venn-diagram.md             |    0
 .../references/layouts/winding-roadmap.md          |    0
 .../references/structured-content-template.md      |    0
 .../references/styles/aged-academia.md             |    0
 .../references/styles/bold-graphic.md              |    0
 .../references/styles/chalkboard.md                |    0
 .../references/styles/claymation.md                |    0
 .../references/styles/corporate-memphis.md         |    0
 .../references/styles/craft-handmade.md            |    0
 .../references/styles/cyberpunk-neon.md            |    0
 .../references/styles/hand-drawn-edu.md            |    0
 .../references/styles/ikea-manual.md               |    0
 .../baoyu-infographic/references/styles/kawaii.md  |    0
 .../references/styles/knolling.md                  |    0
 .../references/styles/lego-brick.md                |    0
 .../references/styles/morandi-journal.md           |    0
 .../baoyu-infographic/references/styles/origami.md |    0
 .../references/styles/pixel-art.md                 |    0
 .../references/styles/pop-laboratory.md            |    0
 .../references/styles/retro-pop-grid.md            |    0
 .../references/styles/storybook-watercolor.md      |    0
 .../references/styles/subway-map.md                |    0
 .../references/styles/technical-schematic.md       |    0
 .../references/styles/ui-wireframe.md              |    0
 .../skills}/creative/claude-design/SKILL.md        |    0
 .../skills}/creative/comfyui/SKILL.md              |    0
 .../creative/comfyui/references/official-cli.md    |    0
 .../creative/comfyui/references/rest-api.md        |    0
 .../comfyui/references/template-integrity.md       |    0
 .../creative/comfyui/references/workflow-format.md |    0
 .../skills}/creative/comfyui/scripts/_common.py    |    0
 .../creative/comfyui/scripts/auto_fix_deps.py      |    0
 .../skills}/creative/comfyui/scripts/check_deps.py |    0
 .../creative/comfyui/scripts/comfyui_setup.sh      |    0
 .../creative/comfyui/scripts/extract_schema.py     |    0
 .../skills}/creative/comfyui/scripts/fetch_logs.py |    0
 .../creative/comfyui/scripts/hardware_check.py     |    0
 .../creative/comfyui/scripts/health_check.py       |    0
 .../skills}/creative/comfyui/scripts/run_batch.py  |    0
 .../creative/comfyui/scripts/run_workflow.py       |    0
 .../skills}/creative/comfyui/scripts/ws_monitor.py |    0
 .../skills}/creative/comfyui/tests/README.md       |    0
 .../skills}/creative/comfyui/tests/conftest.py     |    0
 .../skills}/creative/comfyui/tests/pytest.ini      |    0
 .../creative/comfyui/tests/test_check_deps.py      |    0
 .../comfyui/tests/test_cloud_integration.py        |    0
 .../skills}/creative/comfyui/tests/test_common.py  |    0
 .../creative/comfyui/tests/test_extract_schema.py  |    0
 .../creative/comfyui/tests/test_run_workflow.py    |    0
 .../skills}/creative/comfyui/workflows/README.md   |    0
 .../comfyui/workflows/animatediff_video.json       |    0
 .../comfyui/workflows/flux_dev_txt2img.json        |    0
 .../creative/comfyui/workflows/sd15_txt2img.json   |    0
 .../creative/comfyui/workflows/sdxl_img2img.json   |    0
 .../creative/comfyui/workflows/sdxl_inpaint.json   |    0
 .../creative/comfyui/workflows/sdxl_txt2img.json   |    0
 .../creative/comfyui/workflows/upscale_4x.json     |    0
 .../creative/comfyui/workflows/wan_video_t2v.json  |    0
 .../skills}/creative/creative-ideation/SKILL.md    |    0
 .../references/full-prompt-library.md              |    0
 .../skills}/creative/design-md/SKILL.md            |    0
 .../creative/design-md/templates/starter.md        |    0
 .../skills}/creative/excalidraw/SKILL.md           |    0
 .../creative/excalidraw/references/colors.md       |    0
 .../creative/excalidraw/references/dark-mode.md    |    0
 .../creative/excalidraw/references/examples.md     |    0
 .../skills}/creative/excalidraw/scripts/upload.py  |    0
 .../skills}/creative/humanizer/LICENSE             |    0
 .../skills}/creative/humanizer/SKILL.md            |    0
 .../skills}/creative/manim-video/README.md         |    0
 .../skills}/creative/manim-video/SKILL.md          |    0
 .../references/animation-design-thinking.md        |    0
 .../creative/manim-video/references/animations.md  |    0
 .../manim-video/references/camera-and-3d.md        |    0
 .../creative/manim-video/references/decorations.md |    0
 .../creative/manim-video/references/equations.md   |    0
 .../manim-video/references/graphs-and-data.md      |    0
 .../creative/manim-video/references/mobjects.md    |    0
 .../manim-video/references/paper-explainer.md      |    0
 .../manim-video/references/production-quality.md   |    0
 .../creative/manim-video/references/rendering.md   |    0
 .../manim-video/references/scene-planning.md       |    0
 .../manim-video/references/troubleshooting.md      |    0
 .../references/updaters-and-trackers.md            |    0
 .../manim-video/references/visual-design.md        |    0
 .../skills}/creative/manim-video/scripts/setup.sh  |    0
 .../skills}/creative/p5js/README.md                |    0
 .../skills}/creative/p5js/SKILL.md                 |    0
 .../skills}/creative/p5js/references/animation.md  |    0
 .../creative/p5js/references/color-systems.md      |    0
 .../skills}/creative/p5js/references/core-api.md   |    0
 .../creative/p5js/references/interaction.md        |    0
 .../p5js/references/shapes-and-geometry.md         |    0
 .../creative/p5js/references/troubleshooting.md    |    0
 .../skills}/creative/p5js/references/typography.md |    0
 .../creative/p5js/references/visual-effects.md     |    0
 .../creative/p5js/references/webgl-and-3d.md       |    0
 .../skills}/creative/p5js/scripts/render.sh        |    0
 .../skills}/creative/p5js/scripts/serve.sh         |    0
 .../skills}/creative/p5js/scripts/setup.sh         |    0
 .../skills}/creative/p5js/templates/viewer.html    |    0
 .../skills}/creative/pixel-art/ATTRIBUTION.md      |    0
 .../skills}/creative/pixel-art/SKILL.md            |    0
 .../creative/pixel-art/references/palettes.md      |    0
 .../skills}/creative/pixel-art/scripts/__init__.py |    0
 .../skills}/creative/pixel-art/scripts/palettes.py |    0
 .../creative/pixel-art/scripts/pixel_art.py        |    0
 .../creative/pixel-art/scripts/pixel_art_video.py  |    0
 .../skills}/creative/popular-web-designs/SKILL.md  |    0
 .../popular-web-designs/templates/airbnb.md        |    0
 .../popular-web-designs/templates/airtable.md      |    0
 .../popular-web-designs/templates/apple.md         |    0
 .../creative/popular-web-designs/templates/bmw.md  |    0
 .../creative/popular-web-designs/templates/cal.md  |    0
 .../popular-web-designs/templates/claude.md        |    0
 .../creative/popular-web-designs/templates/clay.md |    0
 .../popular-web-designs/templates/clickhouse.md    |    0
 .../popular-web-designs/templates/cohere.md        |    0
 .../popular-web-designs/templates/coinbase.md      |    0
 .../popular-web-designs/templates/composio.md      |    0
 .../popular-web-designs/templates/cursor.md        |    0
 .../popular-web-designs/templates/elevenlabs.md    |    0
 .../creative/popular-web-designs/templates/expo.md |    0
 .../popular-web-designs/templates/figma.md         |    0
 .../popular-web-designs/templates/framer.md        |    0
 .../popular-web-designs/templates/hashicorp.md     |    0
 .../creative/popular-web-designs/templates/ibm.md  |    0
 .../popular-web-designs/templates/intercom.md      |    0
 .../popular-web-designs/templates/kraken.md        |    0
 .../popular-web-designs/templates/linear.app.md    |    0
 .../popular-web-designs/templates/lovable.md       |    0
 .../popular-web-designs/templates/minimax.md       |    0
 .../popular-web-designs/templates/mintlify.md      |    0
 .../creative/popular-web-designs/templates/miro.md |    0
 .../popular-web-designs/templates/mistral.ai.md    |    0
 .../popular-web-designs/templates/mongodb.md       |    0
 .../popular-web-designs/templates/notion.md        |    0
 .../popular-web-designs/templates/nvidia.md        |    0
 .../popular-web-designs/templates/ollama.md        |    0
 .../popular-web-designs/templates/opencode.ai.md   |    0
 .../popular-web-designs/templates/pinterest.md     |    0
 .../popular-web-designs/templates/posthog.md       |    0
 .../popular-web-designs/templates/raycast.md       |    0
 .../popular-web-designs/templates/replicate.md     |    0
 .../popular-web-designs/templates/resend.md        |    0
 .../popular-web-designs/templates/revolut.md       |    0
 .../popular-web-designs/templates/runwayml.md      |    0
 .../popular-web-designs/templates/sanity.md        |    0
 .../popular-web-designs/templates/sentry.md        |    0
 .../popular-web-designs/templates/spacex.md        |    0
 .../popular-web-designs/templates/spotify.md       |    0
 .../popular-web-designs/templates/stripe.md        |    0
 .../popular-web-designs/templates/supabase.md      |    0
 .../popular-web-designs/templates/superhuman.md    |    0
 .../popular-web-designs/templates/together.ai.md   |    0
 .../creative/popular-web-designs/templates/uber.md |    0
 .../popular-web-designs/templates/vercel.md        |    0
 .../popular-web-designs/templates/voltagent.md     |    0
 .../creative/popular-web-designs/templates/warp.md |    0
 .../popular-web-designs/templates/webflow.md       |    0
 .../creative/popular-web-designs/templates/wise.md |    0
 .../creative/popular-web-designs/templates/x.ai.md |    0
 .../popular-web-designs/templates/zapier.md        |    0
 .../skills}/creative/pretext/SKILL.md              |    0
 .../creative/pretext/references/patterns.md        |    0
 .../creative/pretext/templates/donut-orbit.html    |    0
 .../creative/pretext/templates/hello-orb-flow.html |    0
 .../skills}/creative/sketch/SKILL.md               |    0
 .../creative/songwriting-and-ai-music/SKILL.md     |    0
 .../skills}/creative/touchdesigner-mcp/SKILL.md    |    0
 .../touchdesigner-mcp/references/3d-scene.md       |    0
 .../touchdesigner-mcp/references/animation.md      |    0
 .../touchdesigner-mcp/references/audio-reactive.md |    0
 .../touchdesigner-mcp/references/dat-scripting.md  |    0
 .../touchdesigner-mcp/references/external-data.md  |    0
 .../touchdesigner-mcp/references/geometry-comp.md  |    0
 .../creative/touchdesigner-mcp/references/glsl.md  |    0
 .../references/layout-compositor.md                |    0
 .../touchdesigner-mcp/references/mcp-tools.md      |    0
 .../touchdesigner-mcp/references/midi-osc.md       |    0
 .../references/network-patterns.md                 |    0
 .../touchdesigner-mcp/references/operator-tips.md  |    0
 .../touchdesigner-mcp/references/operators.md      |    0
 .../touchdesigner-mcp/references/panel-ui.md       |    0
 .../touchdesigner-mcp/references/particles.md      |    0
 .../touchdesigner-mcp/references/pitfalls.md       |    0
 .../touchdesigner-mcp/references/postfx.md         |    0
 .../references/projection-mapping.md               |    0
 .../touchdesigner-mcp/references/python-api.md     |    0
 .../touchdesigner-mcp/references/replicator.md     |    0
 .../references/troubleshooting.md                  |    0
 .../creative/touchdesigner-mcp/scripts/setup.sh    |    0
 .../skills}/data-science/DESCRIPTION.md            |    0
 .../data-science/jupyter-live-kernel/SKILL.md      |    0
 .../skills}/devops/kanban-orchestrator/SKILL.md    |    0
 .../skills}/devops/kanban-worker/SKILL.md          |    0
 .../skills}/devops/webhook-subscriptions/SKILL.md  |    0
 .../skills}/diagramming/DESCRIPTION.md             |    0
 {skills => resources/skills}/dogfood/SKILL.md      |    0
 .../skills}/dogfood/references/issue-taxonomy.md   |    0
 .../dogfood/templates/dogfood-report-template.md   |    0
 {skills => resources/skills}/domain/DESCRIPTION.md |    0
 {skills => resources/skills}/email/DESCRIPTION.md  |    0
 .../skills}/email/himalaya/SKILL.md                |    0
 .../email/himalaya/references/configuration.md     |    0
 .../himalaya/references/message-composition.md     |    0
 {skills => resources/skills}/gaming/DESCRIPTION.md |    0
 .../gaming/minecraft-modpack-server/SKILL.md       |    0
 .../skills}/gaming/pokemon-player/SKILL.md         |    0
 {skills => resources/skills}/gifs/DESCRIPTION.md   |    0
 {skills => resources/skills}/github/DESCRIPTION.md |    0
 .../skills}/github/codebase-inspection/SKILL.md    |    0
 .../skills}/github/github-auth/SKILL.md            |    0
 .../skills}/github/github-auth/scripts/gh-env.sh   |    0
 .../skills}/github/github-code-review/SKILL.md     |    0
 .../references/review-output-template.md           |    0
 .../skills}/github/github-issues/SKILL.md          |    0
 .../github/github-issues/templates/bug-report.md   |    0
 .../github-issues/templates/feature-request.md     |    0
 .../skills}/github/github-pr-workflow/SKILL.md     |    0
 .../references/ci-troubleshooting.md               |    0
 .../references/conventional-commits.md             |    0
 .../github-pr-workflow/templates/pr-body-bugfix.md |    0
 .../templates/pr-body-feature.md                   |    0
 .../skills}/github/github-repo-management/SKILL.md |    0
 .../references/github-api-cheatsheet.md            |    0
 .../index-cache/anthropics_skills_skills_.json     |    0
 .../claude_marketplace_anthropics_skills.json      |    0
 .../skills}/index-cache/lobehub_index.json         |    0
 .../skills}/index-cache/openai_skills_skills_.json |    0
 .../skills}/inference-sh/DESCRIPTION.md            |    0
 {skills => resources/skills}/mcp/DESCRIPTION.md    |    0
 .../skills}/mcp/native-mcp/SKILL.md                |    0
 {skills => resources/skills}/media/DESCRIPTION.md  |    0
 .../skills}/media/gif-search/SKILL.md              |    0
 .../skills}/media/heartmula/SKILL.md               |    0
 .../skills}/media/songsee/SKILL.md                 |    0
 .../skills}/media/spotify/SKILL.md                 |    0
 .../skills}/media/youtube-content/SKILL.md         |    0
 .../youtube-content/references/output-formats.md   |    0
 .../youtube-content/scripts/fetch_transcript.py    |    0
 {skills => resources/skills}/mlops/DESCRIPTION.md  |    0
 .../skills}/mlops/evaluation/DESCRIPTION.md        |    0
 .../evaluation/lm-evaluation-harness/SKILL.md      |    0
 .../references/api-evaluation.md                   |    0
 .../references/benchmark-guide.md                  |    0
 .../references/custom-tasks.md                     |    0
 .../references/distributed-eval.md                 |    0
 .../mlops/evaluation/weights-and-biases/SKILL.md   |    0
 .../weights-and-biases/references/artifacts.md     |    0
 .../weights-and-biases/references/integrations.md  |    0
 .../weights-and-biases/references/sweeps.md        |    0
 .../skills}/mlops/huggingface-hub/SKILL.md         |    0
 .../skills}/mlops/inference/DESCRIPTION.md         |    0
 .../skills}/mlops/inference/llama-cpp/SKILL.md     |    0
 .../llama-cpp/references/advanced-usage.md         |    0
 .../llama-cpp/references/hub-discovery.md          |    0
 .../inference/llama-cpp/references/optimization.md |    0
 .../inference/llama-cpp/references/quantization.md |    0
 .../mlops/inference/llama-cpp/references/server.md |    0
 .../llama-cpp/references/troubleshooting.md        |    0
 .../skills}/mlops/inference/obliteratus/SKILL.md   |    0
 .../obliteratus/references/analysis-modules.md     |    0
 .../obliteratus/references/methods-guide.md        |    0
 .../obliteratus/templates/abliteration-config.yaml |    0
 .../obliteratus/templates/analysis-study.yaml      |    0
 .../obliteratus/templates/batch-abliteration.yaml  |    0
 .../skills}/mlops/inference/vllm/SKILL.md          |    0
 .../inference/vllm/references/optimization.md      |    0
 .../inference/vllm/references/quantization.md      |    0
 .../inference/vllm/references/server-deployment.md |    0
 .../inference/vllm/references/troubleshooting.md   |    0
 .../skills}/mlops/models/DESCRIPTION.md            |    0
 .../skills}/mlops/models/audiocraft/SKILL.md       |    0
 .../models/audiocraft/references/advanced-usage.md |    0
 .../audiocraft/references/troubleshooting.md       |    0
 .../skills}/mlops/models/segment-anything/SKILL.md |    0
 .../segment-anything/references/advanced-usage.md  |    0
 .../segment-anything/references/troubleshooting.md |    0
 .../skills}/mlops/research/DESCRIPTION.md          |    0
 .../skills}/mlops/research/dspy/SKILL.md           |    0
 .../mlops/research/dspy/references/examples.md     |    0
 .../mlops/research/dspy/references/modules.md      |    0
 .../mlops/research/dspy/references/optimizers.md   |    0
 .../skills}/mlops/training/DESCRIPTION.md          |    0
 .../skills}/mlops/vector-databases/DESCRIPTION.md  |    0
 .../skills}/note-taking/DESCRIPTION.md             |    0
 .../skills}/note-taking/obsidian/SKILL.md          |    0
 .../skills}/productivity/DESCRIPTION.md            |    0
 .../skills}/productivity/airtable/SKILL.md         |    0
 .../skills}/productivity/google-workspace/SKILL.md |    0
 .../references/gmail-search-syntax.md              |    0
 .../google-workspace/scripts/_hermes_home.py       |    4 +-
 .../google-workspace/scripts/google_api.py         |    0
 .../google-workspace/scripts/gws_bridge.py         |    0
 .../productivity/google-workspace/scripts/setup.py |    0
 .../skills}/productivity/linear/SKILL.md           |    0
 .../productivity/linear/scripts/linear_api.py      |    0
 .../skills}/productivity/maps/SKILL.md             |    0
 .../productivity/maps/scripts/maps_client.py       |    0
 .../skills}/productivity/nano-pdf/SKILL.md         |    0
 .../skills}/productivity/notion/SKILL.md           |    0
 .../productivity/notion/references/block-types.md  |    0
 .../productivity/ocr-and-documents/DESCRIPTION.md  |    0
 .../productivity/ocr-and-documents/SKILL.md        |    0
 .../ocr-and-documents/scripts/extract_marker.py    |    0
 .../ocr-and-documents/scripts/extract_pymupdf.py   |    0
 .../skills}/productivity/powerpoint/LICENSE.txt    |    0
 .../skills}/productivity/powerpoint/SKILL.md       |    0
 .../skills}/productivity/powerpoint/editing.md     |    0
 .../skills}/productivity/powerpoint/pptxgenjs.md   |    0
 .../productivity/powerpoint/scripts/__init__.py    |    0
 .../productivity/powerpoint/scripts/add_slide.py   |    0
 .../productivity/powerpoint/scripts/clean.py       |    0
 .../powerpoint/scripts/office/helpers/__init__.py  |    0
 .../scripts/office/helpers/merge_runs.py           |    0
 .../scripts/office/helpers/simplify_redlines.py    |    0
 .../productivity/powerpoint/scripts/office/pack.py |    0
 .../schemas/ISO-IEC29500-4_2016/dml-chart.xsd      |    0
 .../ISO-IEC29500-4_2016/dml-chartDrawing.xsd       |    0
 .../schemas/ISO-IEC29500-4_2016/dml-diagram.xsd    |    0
 .../ISO-IEC29500-4_2016/dml-lockedCanvas.xsd       |    0
 .../schemas/ISO-IEC29500-4_2016/dml-main.xsd       |    0
 .../schemas/ISO-IEC29500-4_2016/dml-picture.xsd    |    0
 .../ISO-IEC29500-4_2016/dml-spreadsheetDrawing.xsd |    0
 .../dml-wordprocessingDrawing.xsd                  |    0
 .../office/schemas/ISO-IEC29500-4_2016/pml.xsd     |    0
 .../shared-additionalCharacteristics.xsd           |    0
 .../ISO-IEC29500-4_2016/shared-bibliography.xsd    |    0
 .../shared-commonSimpleTypes.xsd                   |    0
 .../shared-customXmlDataProperties.xsd             |    0
 .../shared-customXmlSchemaProperties.xsd           |    0
 .../shared-documentPropertiesCustom.xsd            |    0
 .../shared-documentPropertiesExtended.xsd          |    0
 .../shared-documentPropertiesVariantTypes.xsd      |    0
 .../schemas/ISO-IEC29500-4_2016/shared-math.xsd    |    0
 .../shared-relationshipReference.xsd               |    0
 .../office/schemas/ISO-IEC29500-4_2016/sml.xsd     |    0
 .../schemas/ISO-IEC29500-4_2016/vml-main.xsd       |    0
 .../ISO-IEC29500-4_2016/vml-officeDrawing.xsd      |    0
 .../vml-presentationDrawing.xsd                    |    0
 .../ISO-IEC29500-4_2016/vml-spreadsheetDrawing.xsd |    0
 .../vml-wordprocessingDrawing.xsd                  |    0
 .../office/schemas/ISO-IEC29500-4_2016/wml.xsd     |    0
 .../office/schemas/ISO-IEC29500-4_2016/xml.xsd     |    0
 .../ecma/fourth-edition/opc-contentTypes.xsd       |    0
 .../ecma/fourth-edition/opc-coreProperties.xsd     |    0
 .../schemas/ecma/fourth-edition/opc-digSig.xsd     |    0
 .../ecma/fourth-edition/opc-relationships.xsd      |    0
 .../powerpoint/scripts/office/schemas/mce/mc.xsd   |    0
 .../scripts/office/schemas/microsoft/wml-2010.xsd  |    0
 .../scripts/office/schemas/microsoft/wml-2012.xsd  |    0
 .../scripts/office/schemas/microsoft/wml-2018.xsd  |    0
 .../office/schemas/microsoft/wml-cex-2018.xsd      |    0
 .../office/schemas/microsoft/wml-cid-2016.xsd      |    0
 .../schemas/microsoft/wml-sdtdatahash-2020.xsd     |    0
 .../office/schemas/microsoft/wml-symex-2015.xsd    |    0
 .../productivity/teams-meeting-pipeline/SKILL.md   |    0
 .../skills}/red-teaming/godmode/SKILL.md           |    0
 .../godmode/references/jailbreak-templates.md      |    0
 .../godmode/references/refusal-detection.md        |    0
 .../red-teaming/godmode/scripts/auto_jailbreak.py  |    0
 .../red-teaming/godmode/scripts/godmode_race.py    |    0
 .../red-teaming/godmode/scripts/load_godmode.py    |    0
 .../red-teaming/godmode/scripts/parseltongue.py    |    0
 .../godmode/templates/prefill-subtle.json          |    0
 .../red-teaming/godmode/templates/prefill.json     |    0
 .../skills}/research/DESCRIPTION.md                |    0
 .../skills}/research/arxiv/SKILL.md                |    0
 .../skills}/research/arxiv/scripts/search_arxiv.py |    0
 .../skills}/research/blogwatcher/SKILL.md          |    0
 .../skills}/research/llm-wiki/SKILL.md             |    0
 .../skills}/research/polymarket/SKILL.md           |    0
 .../polymarket/references/api-endpoints.md         |    0
 .../research/polymarket/scripts/polymarket.py      |    0
 .../research/research-paper-writing/SKILL.md       |    0
 .../references/autoreason-methodology.md           |    0
 .../references/checklists.md                       |    0
 .../references/citation-workflow.md                |    0
 .../references/experiment-patterns.md              |    0
 .../references/human-evaluation.md                 |    0
 .../references/paper-types.md                      |    0
 .../references/reviewer-guidelines.md              |    0
 .../research-paper-writing/references/sources.md   |    0
 .../references/writing-guide.md                    |    0
 .../research-paper-writing/templates/README.md     |    0
 .../templates/aaai2026/README.md                   |    0
 .../templates/aaai2026/aaai2026-unified-supp.tex   |    0
 .../aaai2026/aaai2026-unified-template.tex         |    0
 .../templates/aaai2026/aaai2026.bib                |    0
 .../templates/aaai2026/aaai2026.bst                |    0
 .../templates/aaai2026/aaai2026.sty                |    0
 .../research-paper-writing/templates/acl/README.md |    0
 .../research-paper-writing/templates/acl/acl.sty   |    0
 .../templates/acl/acl_latex.tex                    |    0
 .../templates/acl/acl_lualatex.tex                 |    0
 .../templates/acl/acl_natbib.bst                   |    0
 .../templates/acl/anthology.bib.txt                |    0
 .../templates/acl/custom.bib                       |    0
 .../templates/acl/formatting.md                    |    0
 .../templates/colm2025/README.md                   |    0
 .../templates/colm2025/colm2025_conference.bib     |    0
 .../templates/colm2025/colm2025_conference.bst     |    0
 .../templates/colm2025/colm2025_conference.pdf     |  Bin
 .../templates/colm2025/colm2025_conference.sty     |    0
 .../templates/colm2025/colm2025_conference.tex     |    0
 .../templates/colm2025/fancyhdr.sty                |    0
 .../templates/colm2025/math_commands.tex           |    0
 .../templates/colm2025/natbib.sty                  |    0
 .../templates/iclr2026/fancyhdr.sty                |    0
 .../templates/iclr2026/iclr2026_conference.bib     |    0
 .../templates/iclr2026/iclr2026_conference.bst     |    0
 .../templates/iclr2026/iclr2026_conference.pdf     |  Bin
 .../templates/iclr2026/iclr2026_conference.sty     |    0
 .../templates/iclr2026/iclr2026_conference.tex     |    0
 .../templates/iclr2026/math_commands.tex           |    0
 .../templates/iclr2026/natbib.sty                  |    0
 .../templates/icml2026/algorithm.sty               |    0
 .../templates/icml2026/algorithmic.sty             |    0
 .../templates/icml2026/example_paper.bib           |    0
 .../templates/icml2026/example_paper.pdf           |  Bin
 .../templates/icml2026/example_paper.tex           |    0
 .../templates/icml2026/fancyhdr.sty                |    0
 .../templates/icml2026/icml2026.bst                |    0
 .../templates/icml2026/icml2026.sty                |    0
 .../templates/icml2026/icml_numpapers.pdf          |  Bin
 .../templates/neurips2025/Makefile                 |    0
 .../templates/neurips2025/extra_pkgs.tex           |    0
 .../templates/neurips2025/main.tex                 |    0
 .../templates/neurips2025/neurips.sty              |    0
 .../skills}/smart-home/DESCRIPTION.md              |    0
 .../skills}/smart-home/openhue/SKILL.md            |    0
 .../skills}/social-media/DESCRIPTION.md            |    0
 .../skills}/social-media/xurl/SKILL.md             |    0
 .../debugging-hermes-tui-commands/SKILL.md         |   20 +-
 .../hermes-agent-skill-authoring/SKILL.md          |    2 +-
 .../hermes-s6-container-supervision/SKILL.md       |   32 +-
 .../nanohermes-upstream-sync/SKILL.md              |  329 ++
 .../node-inspect-debugger/SKILL.md                 |   18 +-
 .../skills}/software-development/plan/SKILL.md     |    0
 .../software-development/python-debugpy/SKILL.md   |    2 +-
 .../requesting-code-review/SKILL.md                |    0
 .../skills}/software-development/spike/SKILL.md    |    0
 .../subagent-driven-development/SKILL.md           |    0
 .../references/context-budget-discipline.md        |    0
 .../references/gates-taxonomy.md                   |    0
 .../systematic-debugging/SKILL.md                  |    0
 .../test-driven-development/SKILL.md               |    0
 .../software-development/writing-plans/SKILL.md    |    0
 {acp_adapter => runtime/acp_adapter}/__init__.py   |    0
 {acp_adapter => runtime/acp_adapter}/__main__.py   |    0
 {acp_adapter => runtime/acp_adapter}/auth.py       |    0
 .../acp_adapter}/edit_approval.py                  |    0
 {acp_adapter => runtime/acp_adapter}/entry.py      |   16 +-
 {acp_adapter => runtime/acp_adapter}/events.py     |    0
 .../acp_adapter}/permissions.py                    |    0
 {acp_adapter => runtime/acp_adapter}/server.py     |    6 +-
 {acp_adapter => runtime/acp_adapter}/session.py    |    8 +-
 {acp_adapter => runtime/acp_adapter}/tools.py      |   66 +
 runtime/agent/__init__.py                          |    8 +
 {agent => runtime/agent}/account_usage.py          |    0
 {agent => runtime/agent}/agent_init.py             |   12 +-
 {agent => runtime/agent}/agent_runtime_helpers.py  |  126 +-
 {agent => runtime/agent}/anthropic_adapter.py      |   70 +-
 {agent => runtime/agent}/async_utils.py            |    0
 {agent => runtime/agent}/auxiliary_client.py       |  350 +-
 {agent => runtime/agent}/azure_identity_adapter.py |    0
 {agent => runtime/agent}/background_review.py      |    4 +-
 {agent => runtime/agent}/bedrock_adapter.py        |   16 +-
 {agent => runtime/agent}/browser_provider.py       |    0
 {agent => runtime/agent}/browser_registry.py       |   31 +
 .../agent}/chat_completion_helpers.py              |   38 +-
 .../agent}/codex_responses_adapter.py              |    4 +-
 {agent => runtime/agent}/codex_runtime.py          |    2 +-
 {agent => runtime/agent}/context_compressor.py     |  125 +-
 {agent => runtime/agent}/context_engine.py         |   17 +-
 {agent => runtime/agent}/context_references.py     |    2 +-
 .../agent}/conversation_compression.py             |  126 +-
 {agent => runtime/agent}/conversation_loop.py      |  413 +-
 {agent => runtime/agent}/copilot_acp_client.py     |    4 +-
 {agent => runtime/agent}/credential_persistence.py |    0
 {agent => runtime/agent}/credential_pool.py        |   37 +-
 {agent => runtime/agent}/credential_sources.py     |    2 +-
 {agent => runtime/agent}/curator.py                |   57 +-
 {agent => runtime/agent}/curator_backup.py         |    4 +-
 {agent => runtime/agent}/display.py                |    2 +-
 {agent => runtime/agent}/error_classifier.py       |    9 +-
 {agent => runtime/agent}/file_safety.py            |  191 +-
 .../agent}/gemini_cloudcode_adapter.py             |    2 +-
 {agent => runtime/agent}/gemini_native_adapter.py  |    2 +-
 {agent => runtime/agent}/gemini_schema.py          |    0
 {agent => runtime/agent}/google_code_assist.py     |    0
 {agent => runtime/agent}/google_oauth.py           |   14 +-
 {agent => runtime/agent}/i18n.py                   |   15 +-
 {agent => runtime/agent}/image_gen_provider.py     |    2 +-
 {agent => runtime/agent}/image_gen_registry.py     |    0
 {agent => runtime/agent}/image_routing.py          |    0
 {agent => runtime/agent}/insights.py               |    2 +-
 {agent => runtime/agent}/iteration_budget.py       |    4 +-
 {agent => runtime/agent}/jiter_preload.py          |    0
 {agent => runtime/agent}/lmstudio_reasoning.py     |    0
 {agent => runtime/agent}/lsp/__init__.py           |    2 +-
 {agent => runtime/agent}/lsp/cli.py                |   19 +-
 {agent => runtime/agent}/lsp/client.py             |   19 +-
 {agent => runtime/agent}/lsp/eventlog.py           |    0
 {agent => runtime/agent}/lsp/install.py            |   70 +-
 {agent => runtime/agent}/lsp/manager.py            |    0
 {agent => runtime/agent}/lsp/protocol.py           |    0
 {agent => runtime/agent}/lsp/range_shift.py        |    0
 {agent => runtime/agent}/lsp/reporter.py           |    0
 {agent => runtime/agent}/lsp/servers.py            |    0
 {agent => runtime/agent}/lsp/workspace.py          |    0
 .../agent}/manual_compression_feedback.py          |    0
 {agent => runtime/agent}/markdown_tables.py        |    0
 {agent => runtime/agent}/memory_manager.py         |   19 +-
 {agent => runtime/agent}/memory_provider.py        |    7 +-
 {agent => runtime/agent}/message_sanitization.py   |    4 +-
 {agent => runtime/agent}/model_metadata.py         |   66 +-
 {agent => runtime/agent}/models_dev.py             |    4 +-
 {agent => runtime/agent}/moonshot_schema.py        |   44 +-
 {agent => runtime/agent}/nous_rate_guard.py        |    4 +-
 {agent => runtime/agent}/onboarding.py             |    2 +-
 {agent => runtime/agent}/plugin_llm.py             |    0
 {agent => runtime/agent}/portal_tags.py            |    0
 {agent => runtime/agent}/process_bootstrap.py      |    6 +-
 {agent => runtime/agent}/prompt_builder.py         |   47 +-
 {agent => runtime/agent}/prompt_caching.py         |    0
 {agent => runtime/agent}/rate_limit_tracker.py     |    0
 {agent => runtime/agent}/redact.py                 |   21 +-
 {agent => runtime/agent}/retry_utils.py            |    0
 runtime/agent/runtime_cwd.py                       |   62 +
 .../agent}/secret_sources/__init__.py              |    0
 .../agent}/secret_sources/bitwarden.py             |    2 +-
 {agent => runtime/agent}/shell_hooks.py            |    4 +-
 {agent => runtime/agent}/skill_bundles.py          |    2 +-
 {agent => runtime/agent}/skill_commands.py         |   10 +-
 {agent => runtime/agent}/skill_preprocessing.py    |    0
 {agent => runtime/agent}/skill_utils.py            |  104 +-
 {agent => runtime/agent}/stream_diag.py            |    0
 {agent => runtime/agent}/subdirectory_hints.py     |    0
 {agent => runtime/agent}/system_prompt.py          |   19 +-
 {agent => runtime/agent}/think_scrubber.py         |    0
 {agent => runtime/agent}/title_generator.py        |    0
 {agent => runtime/agent}/tool_dispatch_helpers.py  |    4 +-
 {agent => runtime/agent}/tool_executor.py          |  360 +-
 {agent => runtime/agent}/tool_guardrails.py        |    4 +-
 .../agent}/tool_result_classification.py           |    0
 {agent => runtime/agent}/trajectory.py             |    2 +-
 {agent => runtime/agent}/transcription_provider.py |    0
 {agent => runtime/agent}/transcription_registry.py |    0
 {agent => runtime/agent}/transports/__init__.py    |    0
 {agent => runtime/agent}/transports/anthropic.py   |    0
 {agent => runtime/agent}/transports/base.py        |    0
 {agent => runtime/agent}/transports/bedrock.py     |    0
 .../agent}/transports/chat_completions.py          |   39 +-
 {agent => runtime/agent}/transports/codex.py       |    2 +-
 .../agent}/transports/codex_app_server.py          |    0
 .../agent}/transports/codex_app_server_session.py  |    0
 .../agent}/transports/codex_event_projector.py     |    2 +-
 .../agent}/transports/hermes_tools_mcp_server.py   |    6 +-
 {agent => runtime/agent}/transports/types.py       |    2 +-
 {agent => runtime/agent}/tts_provider.py           |    0
 {agent => runtime/agent}/tts_registry.py           |    0
 {agent => runtime/agent}/usage_pricing.py          |    2 +-
 {agent => runtime/agent}/video_gen_provider.py     |    2 +-
 {agent => runtime/agent}/video_gen_registry.py     |    0
 {agent => runtime/agent}/web_search_provider.py    |    0
 {agent => runtime/agent}/web_search_registry.py    |    0
 {cron => runtime/cron}/__init__.py                 |    0
 {cron => runtime/cron}/jobs.py                     |    6 +-
 {cron => runtime/cron}/scheduler.py                |   24 +-
 {gateway => runtime/gateway}/__init__.py           |    0
 .../assets/telegram-botfather-threads-settings.jpg |  Bin
 .../gateway}/builtin_hooks/__init__.py             |    0
 {gateway => runtime/gateway}/channel_directory.py  |    2 +-
 {gateway => runtime/gateway}/config.py             |  162 +-
 {gateway => runtime/gateway}/delivery.py           |   61 +
 {gateway => runtime/gateway}/display_config.py     |    0
 {gateway => runtime/gateway}/hooks.py              |    0
 {gateway => runtime/gateway}/memory_monitor.py     |    0
 {gateway => runtime/gateway}/mirror.py             |    2 +-
 {gateway => runtime/gateway}/pairing.py            |    4 +-
 {gateway => runtime/gateway}/platform_registry.py  |    2 +-
 .../gateway}/platforms/ADDING_A_PLATFORM.md        |   16 +-
 {gateway => runtime/gateway}/platforms/__init__.py |    0
 .../gateway}/platforms/_http_client_limits.py      |    0
 .../gateway}/platforms/api_server.py               |   81 +-
 {gateway => runtime/gateway}/platforms/base.py     |  566 ++-
 .../gateway}/platforms/bluebubbles.py              |   91 +-
 {gateway => runtime/gateway}/platforms/dingtalk.py |    0
 {gateway => runtime/gateway}/platforms/email.py    |    0
 {gateway => runtime/gateway}/platforms/feishu.py   |   71 +-
 .../gateway}/platforms/feishu_comment.py           |    2 +-
 .../gateway}/platforms/feishu_comment_rules.py     |    2 +-
 runtime/gateway/platforms/feishu_meeting_invite.py |  212 +
 {gateway => runtime/gateway}/platforms/helpers.py  |    4 +-
 .../gateway}/platforms/homeassistant.py            |    0
 {gateway => runtime/gateway}/platforms/matrix.py   |   85 +-
 .../gateway}/platforms/msgraph_webhook.py          |    0
 .../gateway}/platforms/qqbot/__init__.py           |    0
 .../gateway}/platforms/qqbot/adapter.py            |    7 +-
 .../gateway}/platforms/qqbot/chunked_upload.py     |    0
 .../gateway}/platforms/qqbot/constants.py          |    0
 .../gateway}/platforms/qqbot/crypto.py             |    0
 .../gateway}/platforms/qqbot/keyboards.py          |    0
 .../gateway}/platforms/qqbot/onboard.py            |    0
 .../gateway}/platforms/qqbot/utils.py              |    0
 {gateway => runtime/gateway}/platforms/signal.py   |   16 +-
 .../gateway}/platforms/signal_rate_limit.py        |    0
 {gateway => runtime/gateway}/platforms/slack.py    |  835 +++-
 {gateway => runtime/gateway}/platforms/sms.py      |    0
 {gateway => runtime/gateway}/platforms/telegram.py |  387 +-
 .../gateway}/platforms/telegram_network.py         |    0
 {gateway => runtime/gateway}/platforms/webhook.py  |   11 +-
 {gateway => runtime/gateway}/platforms/wecom.py    |   15 +-
 .../gateway}/platforms/wecom_callback.py           |    0
 .../gateway}/platforms/wecom_crypto.py             |    0
 {gateway => runtime/gateway}/platforms/weixin.py   |  203 +-
 {gateway => runtime/gateway}/platforms/whatsapp.py |  111 +-
 {gateway => runtime/gateway}/platforms/yuanbao.py  |   73 +-
 .../gateway}/platforms/yuanbao_media.py            |    0
 .../gateway}/platforms/yuanbao_proto.py            |    0
 .../gateway}/platforms/yuanbao_sticker.py          |    0
 {gateway => runtime/gateway}/restart.py            |    0
 {gateway => runtime/gateway}/run.py                | 1408 ++++--
 {gateway => runtime/gateway}/runtime_footer.py     |    0
 {gateway => runtime/gateway}/session.py            |   58 +-
 {gateway => runtime/gateway}/session_context.py    |   23 +-
 {gateway => runtime/gateway}/shutdown_forensics.py |    0
 {gateway => runtime/gateway}/slash_access.py       |    0
 {gateway => runtime/gateway}/status.py             |   92 +-
 {gateway => runtime/gateway}/sticker_cache.py      |    0
 {gateway => runtime/gateway}/stream_consumer.py    |   47 +-
 runtime/gateway/stream_dispatch.py                 |  132 +
 runtime/gateway/stream_events.py                   |  171 +
 {gateway => runtime/gateway}/whatsapp_identity.py  |    2 +-
 runtime/hermes_runtime/__init__.py                 |    5 +
 .../hermes_runtime/batch_runner.py                 |   38 +-
 cli.py => runtime/hermes_runtime/cli.py            | 1160 ++++-
 .../hermes_runtime/hermes_bootstrap.py             |    2 +-
 .../hermes_runtime/hermes_constants.py             |   70 +-
 .../hermes_runtime/hermes_logging.py               |   28 +-
 .../hermes_runtime/hermes_state.py                 |  943 +++-
 .../hermes_runtime/hermes_time.py                  |    2 +-
 .../hermes_runtime/mcp_serve.py                    |    8 +-
 .../hermes_runtime/model_tools.py                  |  359 +-
 .../hermes_runtime/run_agent.py                    |  593 ++-
 .../hermes_runtime/toolset_distributions.py        |    4 +-
 runtime/hermes_runtime/toolsets.py                 |  904 ++++
 .../hermes_runtime/trajectory_compressor.py        |   22 +-
 utils.py => runtime/hermes_runtime/utils.py        |   25 +-
 {plugins => runtime/plugins}/__init__.py           |    0
 .../plugins}/browser/browser_use/__init__.py       |    0
 .../plugins}/browser/browser_use/plugin.yaml       |    0
 .../plugins}/browser/browser_use/provider.py       |   15 +-
 .../plugins}/browser/browserbase/__init__.py       |    0
 .../plugins}/browser/browserbase/plugin.yaml       |    0
 .../plugins}/browser/browserbase/provider.py       |    2 +-
 .../plugins}/browser/firecrawl/__init__.py         |    0
 .../plugins}/browser/firecrawl/plugin.yaml         |    0
 .../plugins}/browser/firecrawl/provider.py         |    0
 .../plugins}/context_engine/__init__.py            |    0
 runtime/plugins/dashboard_auth/basic/__init__.py   |  491 +++
 runtime/plugins/dashboard_auth/basic/plugin.yaml   |    7 +
 .../plugins}/dashboard_auth/nous/__init__.py       |  145 +-
 .../plugins}/dashboard_auth/nous/plugin.yaml       |    0
 .../plugins/dashboard_auth/self_hosted/__init__.py |  736 ++++
 .../plugins/dashboard_auth/self_hosted/plugin.yaml |    8 +
 .../plugins}/disk-cleanup/README.md                |    0
 .../plugins}/disk-cleanup/__init__.py              |    0
 .../plugins}/disk-cleanup/disk_cleanup.py          |   68 +-
 .../plugins}/disk-cleanup/plugin.yaml              |    0
 .../example-dashboard/dashboard/manifest.json      |    0
 .../example-dashboard/dashboard/plugin_api.py      |    6 +-
 {plugins => runtime/plugins}/google_meet/README.md |    4 +-
 {plugins => runtime/plugins}/google_meet/SKILL.md  |    0
 .../plugins}/google_meet/__init__.py               |    0
 .../plugins}/google_meet/audio_bridge.py           |    0
 {plugins => runtime/plugins}/google_meet/cli.py    |    2 +-
 .../plugins}/google_meet/meet_bot.py               |    0
 .../plugins}/google_meet/node/__init__.py          |    0
 .../plugins}/google_meet/node/cli.py               |    2 +-
 .../plugins}/google_meet/node/client.py            |    0
 .../plugins}/google_meet/node/protocol.py          |    0
 .../plugins}/google_meet/node/registry.py          |    2 +-
 .../plugins}/google_meet/node/server.py            |    2 +-
 .../plugins}/google_meet/plugin.yaml               |    0
 .../plugins}/google_meet/process_manager.py        |    2 +-
 .../plugins}/google_meet/realtime/__init__.py      |    0
 .../plugins}/google_meet/realtime/openai_client.py |    0
 {plugins => runtime/plugins}/google_meet/tools.py  |    0
 .../plugins}/hermes-achievements/LICENSE           |    0
 .../plugins}/hermes-achievements/README.md         |    2 +-
 .../hermes-achievements/dashboard/dist/index.js    |   24 +-
 .../hermes-achievements/dashboard/dist/style.css   |    0
 .../hermes-achievements/dashboard/manifest.json    |    0
 .../hermes-achievements/dashboard/plugin_api.py    |    4 +-
 ...achievements-performance-implementation-plan.md |    0
 ...achievements-performance-implementation-spec.md |    0
 .../docs/achievements-performance-spec.md          |    0
 .../docs/assets/achievements-dashboard-hd.png      |  Bin
 .../docs/assets/achievements-tier-showcase-hd.png  |  Bin
 .../tests/test_achievement_engine.py               |    0
 .../plugins}/image_gen/fal/__init__.py             |    0
 .../plugins}/image_gen/fal/plugin.yaml             |    0
 .../plugins}/image_gen/krea/__init__.py            |    0
 .../plugins}/image_gen/krea/plugin.yaml            |    0
 .../plugins}/image_gen/openai-codex/__init__.py    |    0
 .../plugins}/image_gen/openai-codex/plugin.yaml    |    0
 .../plugins}/image_gen/openai/__init__.py          |    0
 .../plugins}/image_gen/openai/plugin.yaml          |    0
 .../plugins}/image_gen/xai/__init__.py             |    0
 .../plugins}/image_gen/xai/plugin.yaml             |    0
 .../plugins}/kanban/dashboard/dist/index.js        |  294 +-
 .../plugins}/kanban/dashboard/dist/style.css       |   44 +
 .../plugins}/kanban/dashboard/manifest.json        |    0
 .../plugins}/kanban/dashboard/plugin_api.py        |  257 +-
 .../systemd/hermes-kanban-dispatcher.service       |    0
 {plugins => runtime/plugins}/memory/__init__.py    |   63 +-
 .../plugins}/memory/byterover/README.md            |    0
 .../plugins}/memory/byterover/__init__.py          |    2 +-
 .../plugins}/memory/byterover/plugin.yaml          |    0
 .../plugins}/memory/hindsight/README.md            |    0
 .../plugins}/memory/hindsight/__init__.py          |    5 +-
 .../plugins}/memory/hindsight/plugin.yaml          |    0
 .../plugins}/memory/holographic/README.md          |    0
 .../plugins}/memory/holographic/__init__.py        |    6 +-
 .../plugins}/memory/holographic/holographic.py     |    0
 .../plugins}/memory/holographic/plugin.yaml        |    0
 .../plugins}/memory/holographic/retrieval.py       |    0
 .../plugins}/memory/holographic/store.py           |    4 +-
 .../plugins}/memory/honcho/README.md               |   21 +-
 .../plugins}/memory/honcho/__init__.py             |  200 +-
 {plugins => runtime/plugins}/memory/honcho/cli.py  |   73 +-
 .../plugins}/memory/honcho/client.py               |   42 +-
 .../plugins}/memory/honcho/plugin.yaml             |    0
 .../plugins}/memory/honcho/session.py              |    0
 {plugins => runtime/plugins}/memory/mem0/README.md |    0
 .../plugins}/memory/mem0/__init__.py               |    5 +-
 .../plugins}/memory/mem0/plugin.yaml               |    0
 .../plugins}/memory/openviking/README.md           |    0
 .../plugins}/memory/openviking/__init__.py         |    0
 .../plugins}/memory/openviking/plugin.yaml         |    0
 .../plugins}/memory/retaindb/README.md             |    0
 .../plugins}/memory/retaindb/__init__.py           |    2 +-
 .../plugins}/memory/retaindb/plugin.yaml           |    0
 .../plugins}/memory/supermemory/README.md          |   32 +-
 .../plugins}/memory/supermemory/__init__.py        |  184 +-
 .../plugins}/memory/supermemory/plugin.yaml        |    2 +-
 .../plugins}/model-providers/README.md             |    0
 .../alibaba-coding-plan/__init__.py                |    2 +-
 .../alibaba-coding-plan/plugin.yaml                |    0
 .../plugins}/model-providers/alibaba/__init__.py   |    0
 .../plugins}/model-providers/alibaba/plugin.yaml   |    0
 .../plugins}/model-providers/anthropic/__init__.py |    0
 .../plugins}/model-providers/anthropic/plugin.yaml |    0
 .../plugins}/model-providers/arcee/__init__.py     |    0
 .../plugins}/model-providers/arcee/plugin.yaml     |    0
 .../model-providers/azure-foundry/__init__.py      |    0
 .../model-providers/azure-foundry/plugin.yaml      |    0
 .../plugins}/model-providers/bedrock/__init__.py   |    0
 .../plugins}/model-providers/bedrock/plugin.yaml   |    0
 .../model-providers/copilot-acp/__init__.py        |    2 +-
 .../model-providers/copilot-acp/plugin.yaml        |    0
 .../plugins}/model-providers/copilot/__init__.py   |    0
 .../plugins}/model-providers/copilot/plugin.yaml   |    0
 .../plugins}/model-providers/custom/__init__.py    |    0
 .../plugins}/model-providers/custom/plugin.yaml    |    0
 .../plugins}/model-providers/deepseek/__init__.py  |    0
 .../plugins}/model-providers/deepseek/plugin.yaml  |    0
 .../plugins}/model-providers/gemini/__init__.py    |    2 +-
 .../plugins}/model-providers/gemini/plugin.yaml    |    0
 .../plugins}/model-providers/gmi/__init__.py       |    2 +-
 .../plugins}/model-providers/gmi/plugin.yaml       |    0
 .../model-providers/huggingface/__init__.py        |    0
 .../model-providers/huggingface/plugin.yaml        |    0
 .../plugins}/model-providers/kilocode/__init__.py  |    0
 .../plugins}/model-providers/kilocode/plugin.yaml  |    0
 .../model-providers/kimi-coding/__init__.py        |    0
 .../model-providers/kimi-coding/plugin.yaml        |    0
 .../plugins}/model-providers/minimax/__init__.py   |    6 +-
 .../plugins}/model-providers/minimax/plugin.yaml   |    0
 .../plugins}/model-providers/nous/__init__.py      |    0
 .../plugins}/model-providers/nous/plugin.yaml      |    0
 .../plugins}/model-providers/novita/__init__.py    |    0
 .../plugins}/model-providers/novita/plugin.yaml    |    0
 .../plugins}/model-providers/nvidia/__init__.py    |    0
 .../plugins}/model-providers/nvidia/plugin.yaml    |    0
 .../model-providers/ollama-cloud/__init__.py       |    0
 .../model-providers/ollama-cloud/plugin.yaml       |    0
 .../model-providers/openai-codex/__init__.py       |    0
 .../model-providers/openai-codex/plugin.yaml       |    0
 .../model-providers/opencode-zen/__init__.py       |    0
 .../model-providers/opencode-zen/plugin.yaml       |    0
 .../model-providers/openrouter/__init__.py         |    0
 .../model-providers/openrouter/plugin.yaml         |    0
 .../model-providers/qwen-oauth/__init__.py         |    2 +-
 .../model-providers/qwen-oauth/plugin.yaml         |    0
 .../plugins}/model-providers/stepfun/__init__.py   |    0
 .../plugins}/model-providers/stepfun/plugin.yaml   |    0
 .../plugins}/model-providers/xai/__init__.py       |    0
 .../plugins}/model-providers/xai/plugin.yaml       |    0
 .../plugins}/model-providers/xiaomi/__init__.py    |    0
 .../plugins}/model-providers/xiaomi/plugin.yaml    |    0
 .../plugins}/model-providers/zai/__init__.py       |    0
 .../plugins}/model-providers/zai/plugin.yaml       |    0
 .../plugins}/observability/langfuse/README.md      |   10 +-
 .../plugins}/observability/langfuse/__init__.py    |    8 +-
 .../plugins}/observability/langfuse/plugin.yaml    |    2 +-
 runtime/plugins/observability/nemo_relay/README.md |  368 ++
 .../plugins/observability/nemo_relay/__init__.py   |  568 +++
 .../plugins/observability/nemo_relay/plugin.yaml   |   20 +
 .../plugins}/platforms/discord/__init__.py         |    0
 .../plugins}/platforms/discord/adapter.py          |  107 +-
 .../plugins}/platforms/discord/plugin.yaml         |    0
 .../plugins}/platforms/google_chat/__init__.py     |    0
 .../plugins}/platforms/google_chat/adapter.py      |    4 +-
 .../plugins}/platforms/google_chat/oauth.py        |   55 +-
 .../plugins}/platforms/google_chat/plugin.yaml     |    0
 .../plugins}/platforms/irc/__init__.py             |    0
 .../plugins}/platforms/irc/adapter.py              |    0
 .../plugins}/platforms/irc/plugin.yaml             |    0
 .../plugins}/platforms/line/__init__.py            |    0
 .../plugins}/platforms/line/adapter.py             |    2 +-
 .../plugins}/platforms/line/plugin.yaml            |    0
 .../plugins}/platforms/mattermost/__init__.py      |    0
 .../plugins}/platforms/mattermost/adapter.py       |    0
 .../plugins}/platforms/mattermost/plugin.yaml      |    0
 .../plugins}/platforms/ntfy/__init__.py            |    0
 .../plugins}/platforms/ntfy/adapter.py             |   15 +-
 .../plugins}/platforms/ntfy/plugin.yaml            |    0
 .../plugins}/platforms/simplex/__init__.py         |    0
 .../plugins}/platforms/simplex/adapter.py          |   44 +-
 .../plugins}/platforms/simplex/plugin.yaml         |    0
 .../plugins}/platforms/teams/__init__.py           |    0
 .../plugins}/platforms/teams/adapter.py            |    0
 .../plugins}/platforms/teams/plugin.yaml           |    0
 .../plugins}/security-guidance/LICENSE             |    0
 .../plugins}/security-guidance/NOTICE              |    0
 .../plugins}/security-guidance/README.md           |    0
 .../plugins}/security-guidance/__init__.py         |    0
 .../plugins}/security-guidance/patterns.py         |    0
 .../plugins}/security-guidance/plugin.yaml         |    0
 {plugins => runtime/plugins}/spotify/__init__.py   |    0
 {plugins => runtime/plugins}/spotify/client.py     |    0
 {plugins => runtime/plugins}/spotify/plugin.yaml   |    0
 {plugins => runtime/plugins}/spotify/tools.py      |    0
 .../plugins}/teams_pipeline/__init__.py            |    0
 {plugins => runtime/plugins}/teams_pipeline/cli.py |    2 +-
 .../plugins}/teams_pipeline/meetings.py            |    0
 .../plugins}/teams_pipeline/models.py              |    0
 .../plugins}/teams_pipeline/pipeline.py            |    2 +-
 .../plugins}/teams_pipeline/plugin.yaml            |    0
 .../plugins}/teams_pipeline/runtime.py             |    0
 .../plugins}/teams_pipeline/store.py               |    2 +-
 .../plugins}/teams_pipeline/subscriptions.py       |    0
 .../plugins}/video_gen/fal/__init__.py             |  140 +-
 .../plugins}/video_gen/fal/plugin.yaml             |    0
 .../plugins}/video_gen/xai/__init__.py             |   89 +-
 runtime/plugins/video_gen/xai/plugin.yaml          |    7 +
 {plugins => runtime/plugins}/web/__init__.py       |    0
 .../plugins}/web/brave_free/__init__.py            |    0
 .../plugins}/web/brave_free/plugin.yaml            |    0
 .../plugins}/web/brave_free/provider.py            |    0
 {plugins => runtime/plugins}/web/ddgs/__init__.py  |    0
 {plugins => runtime/plugins}/web/ddgs/plugin.yaml  |    0
 {plugins => runtime/plugins}/web/ddgs/provider.py  |    0
 {plugins => runtime/plugins}/web/exa/__init__.py   |    0
 {plugins => runtime/plugins}/web/exa/plugin.yaml   |    0
 {plugins => runtime/plugins}/web/exa/provider.py   |    0
 .../plugins}/web/firecrawl/__init__.py             |    0
 .../plugins}/web/firecrawl/plugin.yaml             |    0
 .../plugins}/web/firecrawl/provider.py             |    6 +-
 .../plugins}/web/parallel/__init__.py              |    0
 .../plugins}/web/parallel/plugin.yaml              |    0
 .../plugins}/web/parallel/provider.py              |    0
 .../plugins}/web/searxng/__init__.py               |    0
 .../plugins}/web/searxng/plugin.yaml               |    0
 .../plugins}/web/searxng/provider.py               |    0
 .../plugins}/web/tavily/__init__.py                |    0
 .../plugins}/web/tavily/plugin.yaml                |    0
 .../plugins}/web/tavily/provider.py                |    0
 {plugins => runtime/plugins}/web/xai/__init__.py   |    0
 {plugins => runtime/plugins}/web/xai/plugin.yaml   |    0
 {plugins => runtime/plugins}/web/xai/provider.py   |    0
 {providers => runtime/providers}/README.md         |    2 +-
 {providers => runtime/providers}/__init__.py       |    8 +-
 {providers => runtime/providers}/base.py           |    0
 {tui_gateway => runtime/tui_gateway}/__init__.py   |    0
 {tui_gateway => runtime/tui_gateway}/entry.py      |    4 +-
 .../tui_gateway}/event_publisher.py                |    0
 {tui_gateway => runtime/tui_gateway}/render.py     |    0
 {tui_gateway => runtime/tui_gateway}/server.py     |   62 +-
 .../tui_gateway}/slash_worker.py                   |    4 +-
 {tui_gateway => runtime/tui_gateway}/transport.py  |    0
 {tui_gateway => runtime/tui_gateway}/ws.py         |    0
 scripts/LIVETEST_README.md                         |   45 -
 scripts/analyze_livetest.py                        |  114 -
 scripts/build_model_catalog.py                     |    4 +-
 scripts/build_skills_index.py                      |    4 +-
 scripts/check-windows-footguns.py                  |   20 +-
 scripts/ci/nanohermes_registry_smoke.py            |  283 ++
 scripts/contributor_audit.py                       |    2 +-
 scripts/discord-voice-doctor.py                    |    6 +-
 scripts/footprint_report.py                        |  313 ++
 hermes => scripts/hermes                           |    0
 scripts/install.ps1                                |  750 +++-
 scripts/install.sh                                 |  933 +++-
 mini_swe_runner.py => scripts/mini_swe_runner.py   |   20 +-
 scripts/profile-tui.py                             |    8 +-
 scripts/release.py                                 |    7 +-
 scripts/sample_and_compress.py                     |    2 +-
 setup-hermes.sh => scripts/setup-hermes.sh         |   25 +-
 scripts/sync_upstream.py                           |  116 +
 scripts/tool_search_livetest.py                    |  549 ---
 scripts/upstream_sync_report.py                    |   86 +
 scripts/whatsapp-bridge/package-lock.json          |   31 +-
 setup.py                                           |   28 -
 skills/creative/p5js/references/export-pipeline.md |  566 ---
 skills/creative/p5js/scripts/export-frames.js      |  179 -
 tests/acp/test_edit_approval.py                    |    2 +-
 tests/acp/test_entry.py                            |   20 +-
 tests/acp/test_mcp_e2e.py                          |   10 +-
 tests/acp/test_registry_manifest.py                |    4 +-
 tests/acp/test_server.py                           |   16 +-
 tests/acp/test_session.py                          |   24 +-
 tests/acp_adapter/test_acp_commands.py             |    6 +-
 tests/agent/__init__.py                            |   18 +
 tests/agent/lsp/__init__.py                        |   19 +-
 tests/agent/test_anthropic_oauth_pkce.py           |    7 -
 tests/agent/test_auxiliary_client.py               |   18 +-
 .../test_auxiliary_client_xai_oauth_recovery.py    |  153 -
 tests/agent/test_auxiliary_config_bridge.py        |   14 +-
 tests/agent/test_bedrock_integration.py            |   10 +-
 tests/agent/test_codex_cloudflare_headers.py       |   18 +-
 tests/agent/test_codex_ttfb_watchdog.py            |   28 +-
 tests/agent/test_compression_concurrent_fork.py    |   71 +-
 tests/agent/test_context_engine_host_contract.py   |    2 +-
 tests/agent/test_credential_pool.py                |   43 +-
 tests/agent/test_credential_pool_routing.py        |   12 +-
 tests/agent/test_curator.py                        |    2 +-
 tests/agent/test_curator_backup.py                 |    4 +-
 tests/agent/test_curator_classification.py         |    2 +-
 tests/agent/test_curator_reports.py                |    2 +-
 tests/agent/test_direct_provider_url_detection.py  |    2 +-
 tests/agent/test_display.py                        |    8 +-
 tests/agent/test_display_todo_progress.py          |    3 +
 tests/agent/test_file_safety_cross_profile.py      |    2 +-
 tests/agent/test_gemini_fast_fallback.py           |    2 +-
 tests/agent/test_i18n.py                           |    6 +-
 tests/agent/test_insights.py                       |    2 +-
 tests/agent/test_memory_provider.py                |    8 +-
 tests/agent/test_memory_session_switch.py          |    2 +-
 tests/agent/test_memory_user_id.py                 |    4 +-
 tests/agent/test_minimax_provider.py               |   26 +-
 tests/agent/test_non_stream_stale_timeout.py       |    2 +-
 tests/agent/test_nous_oauth_401_guidance.py        |    4 +-
 tests/agent/test_openrouter_response_cache.py      |    2 +-
 tests/agent/test_prompt_builder.py                 |   52 -
 tests/agent/test_subagent_progress.py              |    4 +-
 tests/agent/test_unsupported_temperature_retry.py  |    9 +-
 tests/agent/transports/__init__.py                 |   18 +
 tests/agent/transports/test_types.py               |    2 +-
 tests/cli/conftest.py                              |   40 +
 tests/cli/test_bracketed_paste_timeout.py          |    8 +-
 tests/cli/test_branch_command.py                   |   26 +-
 tests/cli/test_busy_input_mode_command.py          |    2 +-
 tests/cli/test_cli_approval_ui.py                  |   14 +-
 tests/cli/test_cli_background_status_indicator.py  |    2 +-
 tests/cli/test_cli_background_tui_refresh.py       |    2 +-
 tests/cli/test_cli_bracketed_paste_sanitizer.py    |    2 +-
 tests/cli/test_cli_browser_connect.py              |    4 +-
 tests/cli/test_cli_context_warning.py              |   46 +-
 tests/cli/test_cli_copy_command.py                 |    4 +-
 tests/cli/test_cli_extension_hooks.py              |    3 +-
 tests/cli/test_cli_external_editor.py              |    6 +-
 tests/cli/test_cli_file_drop.py                    |    2 +-
 tests/cli/test_cli_force_redraw.py                 |    4 +-
 tests/cli/test_cli_goal_interrupt.py               |    4 +-
 tests/cli/test_cli_image_command.py                |   10 +-
 tests/cli/test_cli_init.py                         |   15 +-
 tests/cli/test_cli_insights_command.py             |    4 +-
 tests/cli/test_cli_interrupt_subagent.py           |    6 +-
 tests/cli/test_cli_light_mode.py                   |    4 +-
 tests/cli/test_cli_loading_indicator.py            |    4 +-
 tests/cli/test_cli_markdown_rendering.py           |    2 +-
 tests/cli/test_cli_mcp_config_watch.py             |    2 +-
 tests/cli/test_cli_new_session.py                  |    5 +-
 tests/cli/test_cli_prefix_matching.py              |   16 +-
 tests/cli/test_cli_preloaded_skills.py             |    8 +-
 tests/cli/test_cli_provider_resolution.py          |   29 +-
 tests/cli/test_cli_reload_skills.py                |    4 +-
 tests/cli/test_cli_resume_command.py               |   10 +-
 tests/cli/test_cli_save_config_value.py            |   42 +-
 tests/cli/test_cli_secret_capture.py               |    6 +-
 tests/cli/test_cli_shift_enter_newline.py          |    2 +-
 tests/cli/test_cli_shutdown_memory_messages.py     |    8 +-
 tests/cli/test_cli_skin_integration.py             |    4 +-
 tests/cli/test_cli_status_bar.py                   |    4 +-
 tests/cli/test_cli_status_command.py               |    4 +-
 tests/cli/test_cli_steer_busy_path.py              |    4 +-
 tests/cli/test_cli_terminal_response_sanitizer.py  |    2 +-
 tests/cli/test_cli_terminal_shortcuts.py           |   49 -
 tests/cli/test_cli_tools_command.py                |   82 +-
 tests/cli/test_cli_user_message_preview.py         |    3 +-
 tests/cli/test_cli_yolo_toggle.py                  |   18 +-
 tests/cli/test_cprint_bg_thread.py                 |    2 +-
 tests/cli/test_ctrl_enter_newline.py               |   16 +-
 tests/cli/test_cwd_env_respect.py                  |    4 +-
 tests/cli/test_destructive_slash_confirm.py        |   56 +-
 .../cli/test_destructive_slash_inline_skip_e2e.py  |   10 +-
 tests/cli/test_exit_delete_session.py              |    2 +-
 tests/cli/test_exit_summary_resume_hint.py         |    2 +-
 tests/cli/test_fast_command.py                     |    2 +-
 tests/cli/test_gquota_command.py                   |    4 +-
 tests/cli/test_personality_none.py                 |   30 +-
 tests/cli/test_prompt_text_input_thread_safety.py  |    2 +-
 tests/cli/test_quick_commands.py                   |    8 +-
 tests/cli/test_reasoning_command.py                |   40 +-
 tests/cli/test_resume_display.py                   |   34 +-
 tests/cli/test_resume_quiet_stderr.py              |   20 +-
 tests/cli/test_save_conversation_location.py       |    6 +-
 tests/cli/test_session_boundary_hooks.py           |   19 +-
 tests/cli/test_slash_command_interrupt.py          |    4 +-
 tests/cli/test_slash_confirm_windows.py            |    6 +-
 tests/cli/test_stream_delta_think_tag.py           |    4 +-
 tests/cli/test_surrogate_sanitization.py           |   10 +-
 tests/cli/test_tool_progress_scrollback.py         |   15 +-
 tests/cli/test_update_command.py                   |    4 +-
 tests/cli/test_worktree.py                         |   10 +-
 tests/cli/test_worktree_security.py                |   10 +-
 tests/conftest.py                                  |    4 +-
 tests/cron/__init__.py                             |   18 +
 tests/cron/test_codex_execution_paths.py           |    2 +-
 tests/cron/test_cron_inactivity_timeout.py         |    2 +-
 tests/cron/test_cron_no_agent.py                   |    4 +-
 tests/cron/test_cron_profile.py                    |    8 +-
 tests/cron/test_cron_prompt_injection_skill.py     |   10 +-
 tests/cron/test_cron_workdir.py                    |    4 +-
 tests/cron/test_scheduler.py                       |   84 +-
 tests/docker/test_docker_exec_privilege_drop.py    |    2 +-
 tests/docker/test_dump_build_sha.py                |    2 +-
 tests/gateway/__init__.py                          |   18 +
 tests/gateway/_plugin_adapter_loader.py            |    2 +-
 tests/gateway/platforms/__init__.py                |   18 +
 .../platforms/test_yuanbao_recall_db_only.py       |    2 +-
 tests/gateway/test_agent_cache.py                  |   28 +-
 tests/gateway/test_api_server.py                   |    8 +-
 tests/gateway/test_api_server_toolset.py           |   11 +-
 tests/gateway/test_background_command.py           |    4 +-
 tests/gateway/test_complete_path_at_filter.py      |   56 +-
 tests/gateway/test_compress_command.py             |    8 +-
 tests/gateway/test_compress_focus.py               |    4 +-
 tests/gateway/test_compress_plugin_engine.py       |    4 +-
 tests/gateway/test_config.py                       |  183 +-
 tests/gateway/test_config_driven_access_policy.py  |  234 -
 tests/gateway/test_destructive_slash_confirm.py    |    2 +-
 tests/gateway/test_discord_bot_auth_bypass.py      |    2 +-
 tests/gateway/test_discord_channel_prompts.py      |    1 +
 tests/gateway/test_discord_connect.py              |    6 +-
 tests/gateway/test_discord_free_response.py        |    2 +-
 tests/gateway/test_extract_local_files.py          |   32 +-
 tests/gateway/test_fast_command.py                 |    1 +
 tests/gateway/test_feishu.py                       |   63 +-
 tests/gateway/test_load_transcript_db_only.py      |    2 +-
 .../test_matrix_approval_reaction_fail_closed.py   |  130 -
 .../test_mcp_reload_refreshes_cached_agents.py     |    6 +-
 tests/gateway/test_mirror.py                       |    4 +-
 .../test_model_command_flat_string_config.py       |    4 +-
 tests/gateway/test_ntfy_plugin.py                  |    2 +-
 tests/gateway/test_planned_stop_watcher.py         |  144 +-
 tests/gateway/test_platform_base.py                |   50 -
 tests/gateway/test_platform_reconnect.py           |   74 +-
 tests/gateway/test_plugin_platform_interface.py    |    6 +-
 tests/gateway/test_qqbot.py                        |    4 +-
 tests/gateway/test_reasoning_command.py            |   30 +-
 tests/gateway/test_resume_command.py               |   26 +-
 tests/gateway/test_retry_replacement.py            |    2 +-
 tests/gateway/test_run_cleanup_progress.py         |    1 +
 tests/gateway/test_run_progress_interrupt.py       |    1 +
 tests/gateway/test_run_progress_topics.py          |    9 +
 tests/gateway/test_runner_startup_failures.py      |   16 +-
 tests/gateway/test_session.py                      |   14 +-
 tests/gateway/test_session_api.py                  |    2 +-
 tests/gateway/test_session_boundary_hooks.py       |   18 +-
 tests/gateway/test_session_dm_thread_seeding.py    |    2 +-
 tests/gateway/test_session_hygiene.py              |    5 +
 .../gateway/test_session_model_override_routing.py |    2 +
 tests/gateway/test_session_state_cleanup.py        |    2 +-
 tests/gateway/test_signal.py                       |  159 -
 tests/gateway/test_simplex_plugin.py               |   59 +-
 tests/gateway/test_status_command.py               |    2 +-
 tests/gateway/test_step_callback_compat.py         |    2 +-
 tests/gateway/test_telegram_approval_buttons.py    |   17 +-
 tests/gateway/test_telegram_model_picker.py        |   11 +-
 tests/gateway/test_telegram_slash_confirm.py       |    7 +-
 tests/gateway/test_telegram_topic_mode.py          |    2 +-
 tests/gateway/test_telegram_webhook_secret.py      |    2 +-
 tests/gateway/test_title_command.py                |   16 +-
 tests/gateway/test_unavailable_skill_hint.py       |   14 +-
 tests/gateway/test_update_command.py               |   79 +-
 tests/gateway/test_update_streaming.py             |    6 +-
 tests/gateway/test_weixin.py                       |  235 +-
 tests/hermes_cli/__init__.py                       |   18 +
 tests/hermes_cli/test_api_key_providers.py         |   22 +-
 .../test_apply_model_switch_result_context.py      |    2 +-
 tests/hermes_cli/test_arcee_provider.py            |    2 +-
 tests/hermes_cli/test_argparse_flag_propagation.py |    4 +-
 tests/hermes_cli/test_atomic_json_write.py         |    4 +-
 tests/hermes_cli/test_atomic_yaml_write.py         |    4 +-
 tests/hermes_cli/test_auth_commands.py             |  159 +-
 tests/hermes_cli/test_auth_nous_provider.py        |  522 ++-
 tests/hermes_cli/test_backup.py                    |   10 +-
 tests/hermes_cli/test_banner.py                    |    6 +-
 tests/hermes_cli/test_cmd_update.py                |  467 +-
 tests/hermes_cli/test_cmd_update_docker.py         |    4 +-
 tests/hermes_cli/test_codex_models.py              |   18 +-
 tests/hermes_cli/test_config.py                    |    4 +-
 tests/hermes_cli/test_config_drift.py              |   10 +-
 tests/hermes_cli/test_config_env_expansion.py      |    8 +-
 tests/hermes_cli/test_container_aware_cli.py       |   16 +-
 tests/hermes_cli/test_curator_recent_run_notice.py |    2 +-
 tests/hermes_cli/test_curator_status.py            |    2 +-
 tests/hermes_cli/test_dashboard_auth_401_reauth.py |  243 +-
 tests/hermes_cli/test_dashboard_auth_ws_auth.py    |  275 +-
 tests/hermes_cli/test_dashboard_lifecycle_flags.py |   19 +
 .../test_dashboard_profiles_nav_label.py           |    2 +-
 tests/hermes_cli/test_dep_ensure.py                |  137 +-
 tests/hermes_cli/test_desktop_client_command.py    |  331 ++
 .../test_destructive_slash_confirm_gate.py         |    2 +-
 tests/hermes_cli/test_doctor.py                    |   34 +-
 tests/hermes_cli/test_gateway.py                   |    4 +-
 tests/hermes_cli/test_gateway_service.py           |    8 +-
 tests/hermes_cli/test_gateway_wsl.py               |    2 +-
 tests/hermes_cli/test_gemini_provider.py           |   24 +-
 tests/hermes_cli/test_gmi_provider.py              |    2 +-
 .../hermes_cli/test_graphical_browser_detection.py |   96 -
 tests/hermes_cli/test_ignore_user_config_flags.py  |   12 +-
 tests/hermes_cli/test_inventory.py                 |    2 +-
 tests/hermes_cli/test_kanban_blocked_sticky.py     |   31 +-
 tests/hermes_cli/test_kanban_boards.py             |    2 +-
 .../test_kanban_cli_dispatch_passthrough.py        |    4 +-
 tests/hermes_cli/test_kanban_core_functionality.py |    4 +-
 tests/hermes_cli/test_kanban_db.py                 |  357 +-
 .../test_kanban_worker_image_extraction.py         |    2 +-
 tests/hermes_cli/test_launcher.py                  |    6 +-
 tests/hermes_cli/test_managed_installs.py          |    4 +-
 tests/hermes_cli/test_mcp_catalog.py               |   16 +-
 tests/hermes_cli/test_memory_reset.py              |    2 +-
 tests/hermes_cli/test_model_catalog.py             |   32 +-
 tests/hermes_cli/test_model_picker_viewport.py     |    2 +-
 .../test_model_switch_opencode_anthropic.py        |    4 +-
 tests/hermes_cli/test_models.py                    |   12 +-
 .../test_nous_inference_url_validation.py          |   16 +-
 tests/hermes_cli/test_nous_subscription.py         |  300 +-
 tests/hermes_cli/test_ollama_cloud_provider.py     |    8 +-
 tests/hermes_cli/test_pip_install_detection.py     |   25 +-
 tests/hermes_cli/test_plugin_cli_registration.py   |    4 +-
 tests/hermes_cli/test_plugins.py                   |    8 +-
 tests/hermes_cli/test_plugins_cmd.py               |    4 +-
 tests/hermes_cli/test_plugins_cmd_list.py          |   88 -
 tests/hermes_cli/test_postinstall_dep_ensure.py    |   29 +
 tests/hermes_cli/test_profiles.py                  |  197 +-
 tests/hermes_cli/test_proxy.py                     |   25 +-
 tests/hermes_cli/test_reasoning_effort_menu.py     |   33 +-
 tests/hermes_cli/test_resolve_last_session.py      |   14 +-
 tests/hermes_cli/test_session_handoff.py           |    2 +-
 tests/hermes_cli/test_sessions_delete.py           |    8 +-
 tests/hermes_cli/test_setup.py                     |    2 +-
 tests/hermes_cli/test_setup_hermes_script.py       |    4 +-
 tests/hermes_cli/test_setup_model_provider.py      |  199 +-
 tests/hermes_cli/test_setup_reconfigure.py         |    9 +-
 .../test_signal_handler_kanban_worker.py           |   18 +-
 tests/hermes_cli/test_skills_hub.py                |    2 +-
 tests/hermes_cli/test_status.py                    |    2 +-
 tests/hermes_cli/test_suppress_eio_on_interrupt.py |    2 +-
 tests/hermes_cli/test_tencent_tokenhub_provider.py |    2 +-
 tests/hermes_cli/test_terminal_menu_fallbacks.py   |   44 +-
 tests/hermes_cli/test_timeouts.py                  |   12 +-
 tests/hermes_cli/test_tips.py                      |    4 +-
 tests/hermes_cli/test_tool_token_estimation.py     |    4 +-
 tests/hermes_cli/test_tools_config.py              |  321 +-
 tests/hermes_cli/test_tools_disable_enable.py      |   23 +-
 tests/hermes_cli/test_tui_npm_install.py           |   28 +
 tests/hermes_cli/test_tui_resume_flow.py           |   54 +
 .../hermes_cli/test_uninstall_desktop_app_data.py  |  132 +
 tests/hermes_cli/test_update_autostash.py          |    5 +-
 tests/hermes_cli/test_update_check.py              |  171 +-
 .../test_update_concurrent_quarantine.py           |   72 +-
 .../test_update_post_pull_syntax_guard.py          |    2 +-
 .../hermes_cli/test_user_providers_model_switch.py |   68 +-
 tests/hermes_cli/test_web_oauth_dispatch.py        |   38 +-
 tests/hermes_cli/test_web_server.py                |   53 +-
 tests/hermes_cli/test_web_server_cron_profiles.py  |    3 +
 tests/hermes_cli/test_web_ui_build.py              |   10 +-
 tests/hermes_cli/test_xiaomi_provider.py           |    2 +-
 tests/hermes_state/test_get_anchored_view.py       |    2 +-
 tests/hermes_state/test_get_messages_around.py     |    2 +-
 .../hermes_state/test_resolve_resume_session_id.py |    2 +-
 tests/honcho_plugin/test_cli.py                    |   12 +-
 tests/honcho_plugin/test_client.py                 |    2 +-
 tests/honcho_plugin/test_pin_peer_name.py          |   16 +-
 tests/honcho_plugin/test_session.py                |   22 +-
 tests/integration/test_batch_runner.py             |    6 +-
 tests/integration/test_checkpoint_resumption.py    |    8 +-
 tests/integration/test_voice_channel_flow.py       |    2 +-
 tests/package_manager/test_package_manager_cli.py  | 1268 ++++++
 tests/plugins/__init__.py                          |   18 +
 tests/plugins/browser/__init__.py                  |   18 +
 tests/plugins/dashboard_auth/test_nous_provider.py |  127 +-
 tests/plugins/image_gen/__init__.py                |   18 +
 tests/plugins/memory/__init__.py                   |   18 +
 tests/plugins/memory/test_supermemory_provider.py  |   49 +-
 .../model_providers/test_deepseek_profile.py       |    2 +-
 .../model_providers/test_opencode_go_profile.py    |    2 +-
 tests/plugins/test_achievements_plugin.py          |   12 +-
 tests/plugins/test_disk_cleanup_plugin.py          |   16 +-
 tests/plugins/test_google_meet_node.py             |    2 +-
 tests/plugins/test_kanban_dashboard_plugin.py      |   57 +-
 tests/plugins/test_kanban_worker_runs.py           |    2 +-
 tests/plugins/test_langfuse_plugin.py              |    2 +-
 tests/plugins/test_security_guidance_plugin.py     |    4 +-
 tests/plugins/transcription/__init__.py            |   18 +
 tests/plugins/tts/__init__.py                      |   18 +
 tests/plugins/video_gen/__init__.py                |   19 +-
 tests/plugins/video_gen/test_fal_plugin.py         |    2 +-
 tests/plugins/web/__init__.py                      |   18 +
 tests/providers/__init__.py                        |   18 +
 tests/providers/test_plugin_discovery.py           |    4 +-
 tests/providers/test_transport_parity.py           |    2 +-
 tests/run_agent/conftest.py                        |    4 +-
 tests/run_agent/test_1630_context_overflow_loop.py |    8 +-
 tests/run_agent/test_413_compression.py            |   14 +-
 tests/run_agent/test_860_dedup.py                  |   18 +-
 tests/run_agent/test_agent_guardrails.py           |    2 +-
 .../test_anthropic_prompt_cache_policy.py          |    2 +-
 .../test_anthropic_third_party_oauth_guard.py      |   12 +-
 .../test_anthropic_truncation_continuation.py      |    2 +-
 tests/run_agent/test_api_max_retries_config.py     |    4 +-
 tests/run_agent/test_background_review.py          |    4 +-
 .../test_background_review_cache_parity.py         |    6 +-
 tests/run_agent/test_background_review_summary.py  |    2 +-
 .../test_background_review_toolset_restriction.py  |    6 +-
 tests/run_agent/test_callable_api_key.py           |   28 +-
 .../run_agent/test_codex_app_server_integration.py |    6 +-
 tests/run_agent/test_codex_silent_hang_hint.py     |    2 +-
 tests/run_agent/test_codex_xai_oauth_recovery.py   |   36 +-
 .../test_commit_memory_session_context_engine.py   |    2 +-
 .../test_compress_focus_plugin_fallback.py         |    2 +-
 tests/run_agent/test_compression_boundary_hook.py  |    8 +-
 tests/run_agent/test_compression_feasibility.py    |   10 +-
 tests/run_agent/test_compression_persistence.py    |    6 +-
 .../test_compression_trigger_excludes_reasoning.py |    2 +-
 tests/run_agent/test_compressor_fallback_update.py |    2 +-
 tests/run_agent/test_concurrent_interrupt.py       |    2 +-
 tests/run_agent/test_context_token_tracking.py     |    4 +-
 .../test_copilot_native_vision_headers.py          |    4 +-
 .../test_create_openai_client_kwargs_isolation.py  |    4 +-
 .../test_create_openai_client_proxy_env.py         |    8 +-
 tests/run_agent/test_create_openai_client_reuse.py |    6 +-
 tests/run_agent/test_credential_pool_interrupt.py  |   12 +-
 .../test_deepseek_reasoning_content_echo.py        |    2 +-
 tests/run_agent/test_deepseek_v4_thinking_live.py  |    2 +-
 tests/run_agent/test_dict_tool_call_args.py        |   15 +-
 .../test_empty_response_recovery_persistence.py    |    2 +-
 tests/run_agent/test_exit_cleanup_interrupt.py     |    8 +-
 tests/run_agent/test_file_mutation_verifier.py     |    2 +-
 tests/run_agent/test_image_rejection_fallback.py   |    4 +-
 tests/run_agent/test_image_shrink_recovery.py      |    4 +-
 .../test_init_fallback_on_exhausted_pool.py        |   14 +-
 tests/run_agent/test_interactive_interrupt.py      |    6 +-
 tests/run_agent/test_interrupt_propagation.py      |    2 +-
 .../test_invalid_context_length_warning.py         |   18 +-
 tests/run_agent/test_iteration_budget_race.py      |   10 +-
 tests/run_agent/test_jsondecodeerror_retryable.py  |    8 +-
 tests/run_agent/test_last_reasoning_per_turn.py    |    2 +-
 .../run_agent/test_materialize_data_url_cleanup.py |    2 +-
 .../test_memory_nudge_counter_hydration.py         |    8 +-
 tests/run_agent/test_memory_provider_init.py       |   16 +-
 tests/run_agent/test_memory_sync_interrupted.py    |    4 +-
 tests/run_agent/test_message_sequence_repair.py    |    2 +-
 .../test_multimodal_tool_content_recovery.py       |    2 +-
 tests/run_agent/test_openai_client_lifecycle.py    |    2 +-
 .../run_agent/test_partial_stream_finish_reason.py |   20 +-
 tests/run_agent/test_percentage_clamp.py           |    8 +-
 tests/run_agent/test_plugin_context_engine_init.py |   24 +-
 tests/run_agent/test_primary_runtime_restore.py    |   54 +-
 .../run_agent/test_provider_attribution_headers.py |   20 +-
 tests/run_agent/test_provider_fallback.py          |    8 +-
 tests/run_agent/test_provider_parity.py            |  130 +-
 tests/run_agent/test_real_interrupt_subagent.py    |    4 +-
 tests/run_agent/test_repair_tool_call_arguments.py |    2 +-
 tests/run_agent/test_repair_tool_call_name.py      |    2 +-
 tests/run_agent/test_retry_status_buffer.py        |    2 +-
 tests/run_agent/test_review_prompt_class_first.py  |    2 +-
 tests/run_agent/test_run_agent.py                  |  366 +-
 tests/run_agent/test_run_agent_codex_responses.py  |    2 +-
 .../test_run_agent_multimodal_prologue.py          |    2 +-
 tests/run_agent/test_sequential_chats_live.py      |    2 +-
 tests/run_agent/test_session_id_env.py             |    2 +-
 tests/run_agent/test_session_meta_filtering.py     |    4 +-
 tests/run_agent/test_session_reset_fix.py          |    2 +-
 tests/run_agent/test_steer.py                      |    2 +-
 tests/run_agent/test_stream_drop_logging.py        |    2 +-
 tests/run_agent/test_stream_interrupt_retry.py     |   14 +-
 tests/run_agent/test_streaming.py                  |  188 +-
 tests/run_agent/test_streaming_tool_call_repair.py |    4 +-
 tests/run_agent/test_strict_api_validation.py      |    8 +-
 tests/run_agent/test_strip_reasoning_tags_cli.py   |    6 +-
 tests/run_agent/test_switch_model_context.py       |    2 +-
 .../run_agent/test_switch_model_fallback_prune.py  |    2 +-
 tests/run_agent/test_switch_model_rollback.py      |    2 +-
 tests/run_agent/test_thinking_only_sanitizer.py    |    4 +-
 tests/run_agent/test_tls_fd_recycle_corruption.py  |    6 +-
 tests/run_agent/test_token_persistence_non_cli.py  |   12 +-
 tests/run_agent/test_tool_arg_coercion.py          |   44 +-
 tests/run_agent/test_tool_call_args_sanitizer.py   |    2 +-
 .../run_agent/test_tool_call_guardrail_runtime.py  |   26 +-
 .../test_tool_executor_contextvar_propagation.py   |   20 +-
 tests/run_agent/test_tool_name_db_persistence.py   |    8 +-
 tests/run_agent/test_unicode_ascii_codec.py        |    8 +-
 tests/run_agent/test_vision_aware_preprocessing.py |    4 +-
 tests/run_interrupt_test.py                        |    4 +-
 tests/scripts/test_release_acp_registry.py         |    8 +-
 tests/skills/test_darwinian_evolver_skill.py       |    2 +-
 tests/skills/test_fetch_transcript.py              |    4 +-
 tests/skills/test_google_oauth_setup.py            |    6 +-
 tests/skills/test_google_workspace_api.py          |    4 +-
 .../test_google_workspace_credential_files.py      |    2 +-
 tests/skills/test_hyperliquid_skill.py             |    1 +
 tests/skills/test_memento_cards.py                 |    4 +-
 tests/skills/test_openclaw_migration.py            |    1 +
 tests/skills/test_openclaw_migration_hardening.py  |    1 +
 tests/skills/test_telephony_skill.py               |    1 +
 tests/skills/test_youtube_quiz.py                  |    4 +-
 tests/test_atomic_replace_symlinks.py              |    2 +-
 tests/test_base_url_hostname.py                    |    2 +-
 tests/test_batch_runner_checkpoint.py              |    4 +-
 tests/test_bitwarden_secrets.py                    |    2 +-
 tests/test_cli_file_drop.py                        |    2 +-
 tests/test_cli_manual_compress.py                  |    2 +-
 tests/test_cli_skin_integration.py                 |   12 +-
 tests/test_ctx_halving_fix.py                      |    6 +-
 tests/test_docker_home_override_scripts.py         |   41 +-
 tests/test_env_loader_secret_sources.py            |    4 +-
 tests/test_evidence_store.py                       |    2 +-
 tests/test_get_tool_definitions_cache_isolation.py |    2 +-
 tests/test_hermes_bootstrap.py                     |   20 +-
 tests/test_hermes_constants.py                     |    4 +-
 tests/test_hermes_home_profile_warning.py          |    2 +-
 tests/test_hermes_logging.py                       |    2 +-
 tests/test_hermes_state.py                         |   98 +-
 tests/test_hermes_state_compression_locks.py       |    2 +-
 tests/test_hermes_state_wal_fallback.py            |    8 +-
 tests/test_install_sh_runtime_mode.py              |  122 +
 tests/test_ipv4_preference.py                      |   14 +-
 tests/test_lazy_session_regressions.py             |    2 +-
 tests/test_mcp_serve.py                            |  104 +-
 tests/test_mini_swe_runner.py                      |    4 +-
 tests/test_model_tools.py                          |   72 +-
 tests/test_model_tools_async_bridge.py             |   24 +-
 tests/test_ollama_num_ctx.py                       |    2 +-
 tests/test_package_json_lazy_deps.py               |   29 +-
 tests/test_packaging_metadata.py                   |  320 +-
 tests/test_project_metadata.py                     |  115 +-
 tests/test_sanitize_tool_error.py                  |    4 +-
 tests/test_subprocess_home_isolation.py            |   18 +-
 tests/test_termux_all_extra_compat.py              |    2 +-
 tests/test_timezone.py                             |    6 +-
 tests/test_toolset_distributions.py                |    2 +-
 tests/test_toolsets.py                             |   20 +-
 tests/test_trajectory_compressor.py                |    8 +-
 tests/test_trajectory_compressor_async.py          |   16 +-
 tests/test_transform_llm_output_hook.py            |    6 +-
 tests/test_transform_tool_result_hook.py           |    6 +-
 tests/test_tui_gateway_server.py                   |   40 +-
 tests/test_utils_truthy_values.py                  |    2 +-
 tests/test_yuanbao_integration.py                  |    6 +-
 tests/tools/__init__.py                            |   18 +
 tests/tools/test_approval.py                       |    4 +-
 tests/tools/test_browser_chromium_check.py         |   16 +
 tests/tools/test_browser_console.py                |   91 +-
 tests/tools/test_browser_homebrew_paths.py         |   30 +-
 tests/tools/test_browser_lightpanda.py             |    4 +-
 tests/tools/test_clipboard.py                      |   20 +-
 tests/tools/test_code_execution.py                 |   32 +-
 tests/tools/test_code_execution_modes.py           |    4 +-
 tests/tools/test_code_execution_windows_env.py     |   38 +-
 tests/tools/test_computer_use.py                   |   16 +-
 tests/tools/test_computer_use_capture_routing.py   |   14 +-
 tests/tools/test_config_null_guard.py              |    8 +-
 tests/tools/test_cronjob_tools.py                  |   34 +-
 tests/tools/test_cross_profile_guard.py            |    4 +-
 tests/tools/test_delegate.py                       |   82 +-
 tests/tools/test_discord_tool.py                   |   16 +-
 tests/tools/test_dockerfile_node_modules_perms.py  |    8 +-
 tests/tools/test_dockerfile_pid1_reaping.py        |   22 +-
 tests/tools/test_execute_code_approval_cluster.py  |  349 --
 tests/tools/test_file_operations.py                |   20 +-
 tests/tools/test_file_operations_edge_cases.py     |    2 +-
 tests/tools/test_interrupt.py                      |    2 +-
 tests/tools/test_kanban_codex_lane_skill.py        |    4 +-
 tests/tools/test_kanban_tools.py                   |   18 +-
 tests/tools/test_local_env_blocklist.py            |   83 -
 tests/tools/test_local_interrupt_cleanup.py        |    2 +-
 tests/tools/test_managed_browserbase_and_modal.py  |    2 +-
 tests/tools/test_mcp_dynamic_discovery.py          |    4 +-
 tests/tools/test_mcp_stability.py                  |    4 +-
 tests/tools/test_mcp_tool.py                       |   24 +-
 tests/tools/test_modal_sandbox_fixes.py            |    4 +-
 tests/tools/test_process_registry.py               |   14 -
 tests/tools/test_send_message_tool.py              |   16 +-
 tests/tools/test_session_search.py                 |    2 +-
 tests/tools/test_shared_container_task_id.py       |    2 +-
 tests/tools/test_skills_hub.py                     |    4 +-
 tests/tools/test_skills_sync.py                    |  150 +-
 tests/tools/test_stage2_hook_puid_pgid.py          |   10 +-
 tests/tools/test_terminal_config_env_sync.py       |   22 +-
 tests/tools/test_terminal_tool.py                  |   13 +-
 tests/tools/test_terminal_tool_requirements.py     |    4 +-
 tests/tools/test_tool_output_limits.py             |    7 +
 tests/tools/test_tool_search.py                    |  538 ---
 tests/tools/test_transcription_dotenv_fallback.py  |   46 +-
 tests/tools/test_transcription_tools.py            |  193 +-
 tests/tools/test_tts_mistral.py                    |   23 +-
 tests/tools/test_video_analyze.py                  |    4 +-
 tests/tools/test_vision_native_fast_path.py        |   54 -
 tests/tools/test_voice_cli_integration.py          |  154 +-
 tests/tools/test_voice_mode.py                     |   10 +-
 tests/tools/test_watch_patterns.py                 |    2 +-
 tests/tools/test_web_providers.py                  |  181 -
 tests/tools/test_web_tools_config.py               |   43 +-
 tests/tools/test_windows_compat.py                 |    2 +-
 tests/tools/test_windows_native_support.py         |   34 +-
 tests/tools/test_write_deny.py                     |    4 +-
 tests/tools/test_zombie_process_cleanup.py         |   24 +-
 tests/tui_gateway/__init__.py                      |   18 +
 tests/tui_gateway/test_make_agent_provider.py      |   12 +-
 tests/website/test_generate_skill_docs.py          |   19 +-
 tests/website/test_nanohermes_public_docs.py       |   51 +
 tools/approval.py                                  |  436 +-
 tools/browser_camofox.py                           |    2 +-
 tools/browser_camofox_state.py                     |    2 +-
 tools/browser_dialog_tool.py                       |    2 +-
 tools/browser_supervisor.py                        |   36 +-
 tools/browser_tool.py                              |  196 +-
 tools/checkpoint_manager.py                        |    2 +-
 tools/clarify_tool.py                              |    4 +-
 tools/code_execution_tool.py                       |   91 +-
 tools/computer_use/cua_backend.py                  |   31 +
 tools/computer_use/tool.py                         |    8 +-
 tools/credential_files.py                          |    6 +-
 tools/cronjob_tools.py                             |   76 +-
 tools/debug_helpers.py                             |    2 +-
 tools/delegate_tool.py                             |   50 +-
 tools/environments/base.py                         |   63 +-
 tools/environments/docker.py                       |  106 +-
 tools/environments/file_sync.py                    |    2 +-
 tools/environments/local.py                        |   31 +-
 tools/environments/modal.py                        |    2 +-
 tools/environments/modal_utils.py                  |    5 +
 tools/environments/singularity.py                  |    2 +-
 tools/file_operations.py                           |  258 +-
 tools/file_tools.py                                |  235 +-
 tools/kanban_tools.py                              |   52 +-
 tools/lazy_deps.py                                 |   20 +-
 tools/managed_tool_gateway.py                      |   37 +-
 tools/mcp_oauth.py                                 |    4 +-
 tools/mcp_tool.py                                  |  252 +-
 tools/memory_tool.py                               |    4 +-
 tools/process_registry.py                          |   33 +-
 tools/registry.py                                  |   12 +-
 tools/send_message_tool.py                         |   22 +-
 tools/session_search_tool.py                       |    6 +-
 tools/skill_manager_tool.py                        |    6 +-
 tools/skill_provenance.py                          |    6 +-
 tools/skill_usage.py                               |  299 +-
 tools/skills_guard.py                              |  148 +-
 tools/skills_hub.py                                |   83 +-
 tools/skills_sync.py                               |  393 +-
 tools/skills_tool.py                               |   70 +-
 tools/slash_confirm.py                             |    2 +-
 tools/terminal_tool.py                             |   60 +-
 tools/tirith_security.py                           |    2 +-
 tools/tool_backend_helpers.py                      |   13 +-
 tools/tool_output_limits.py                        |   20 +-
 tools/tool_search.py                               |  735 ----
 tools/transcription_tools.py                       |  138 +-
 tools/tts_tool.py                                  |   51 +-
 tools/url_safety.py                                |    2 +-
 tools/video_generation_tool.py                     |    1 +
 tools/vision_tools.py                              |  244 +-
 tools/voice_mode.py                                |   76 +-
 tools/web_tools.py                                 |   36 +-
 tools/website_policy.py                            |    2 +-
 tools/xai_http.py                                  |    2 +-
 tools/yuanbao_tools.py                             |    4 +-
 toolsets.py                                        |  886 +---
 uv.lock                                            |  437 +-
 web/public/fonts/Collapse-Bold.woff2               |  Bin 59144 -> 0 bytes
 web/public/fonts/Collapse-Regular.woff2            |  Bin 62816 -> 0 bytes
 web/public/fonts/Mondwest-Regular.woff2            |  Bin 23828 -> 0 bytes
 web/public/fonts/RulesCompressed-Medium.woff2      |  Bin 38848 -> 0 bytes
 web/public/fonts/RulesCompressed-Regular.woff2     |  Bin 37764 -> 0 bytes
 web/public/fonts/RulesExpanded-Bold.woff2          |  Bin 35012 -> 0 bytes
 web/public/fonts/RulesExpanded-Regular.woff2       |  Bin 33820 -> 0 bytes
 website/docs/user-guide/features/tool-search.md    |  159 -
 website/docs/user-guide/multi-profile-gateways.md  |  332 --
 .../autonomous-ai-agents-antigravity-cli.md        |  195 -
 .../autonomous-ai-agents-grok.md                   |  319 --
 website/src/data/userStories.json                  | 2609 -----------
 3324 files changed, 56037 insertions(+), 25756 deletions(-)
```

## Required verification

```bash
bash -n scripts/install.sh
python3 -m py_compile hermes_cli/main.py scripts/sync_upstream.py scripts/upstream_sync_report.py
uv run --with pytest python -m pytest tests/package_manager/test_package_manager_runtime/hermes_runtime/cli.py -q -o 'addopts='
```
