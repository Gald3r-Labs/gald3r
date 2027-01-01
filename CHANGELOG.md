# Changelog

All notable changes to the gald3r framework are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) ·
gald3r uses [Semantic Versioning](https://semver.org/).

> This is the **product** changelog — what changed for you. Engineering-level detail
> (internal refactors, task IDs, file moves) lives in the git history, not here.
>
> All V6 packages and release notes live in
> [Gald3r-Labs/gald3r](https://github.com/Gald3r-Labs/gald3r/releases).

---

## [Unreleased]

---

## 6.6.128

- **Cap retries on deleted folders across mounted drives:** Refined Windows and POSIX mount-root detection so folders removed from mounted drives stop retrying after 5 attempts instead of repeating indefinitely.
- **Bounded worker shutdown on project-agent close:** Wrapped project-agent worker waits in a 5-second bound so stalled background workers cannot wedge a project agent in closing state or delay `host stop` and upgrades.
- **Legacy research import support:** Extended `gald3r librarian import-legacy` to read legacy markdown ingest notes and JSONL lead ledgers read-only and idempotently while preserving `reviewed`, `archived`, and `unavailable` statuses.
- **Librarian project-type description:** Added a clear description for the `librarian` project type in `gald3r setup`.
- **Hosted backend deployed in lockstep:** Hardened backend test, schema, and deployment checks and rolled out the matching live service update alongside **6.6.128**.

---

## 6.6.123

- **Bounded idle projection flush shutdown:** Capped the idle projection flush lock wait and shutdown wait so held locks or stalled flushes cannot leave project agents stuck in closing state or stall `host stop` and upgrades.
- **No crash-restart loop while closing:** Prevented the machine host supervisor from repeatedly attempting crash restarts on a project agent that is already shutting down.
- **MSI-parked process recognition:** Recognized Windows MSI-parked executable names during host liveness and stop checks immediately after an in-place upgrade.
- **Clean up old update temp directories:** Suite updates now sweep leftover `.gald3r-update-*` folders from prior interrupted or locked Windows updates while keeping the active stage safe.
- **Cap retries on mounted non-project folders:** Mounted folders missing `.gald3r` or `.identity` stop retrying after 5 attempts instead of looping every 30 minutes; unmounted drives continue retrying.
- **Server-commit parity checks:** Enforced live World Tree parity checks before publishing future client releases (scoped to runtime and schema changes).

---

## 6.6.119

### Summary

Gald3r 6.6.119 is a targeted reliability patch bundling 7 fixes across Windows upgrades, host shutdown, cooperative MCP shutdown, identity reconciliation, and PostgreSQL timeout diagnostics.

### Added
- **Explicit `--project-id` on `identity retarget`:** Added `--project-id <uuid>` (mutually exclusive with `--regenerate-id`, optional `--name`) to `gald3r identity retarget` across legacy and split identity layouts, and updated upgrade refusal hints to reference it directly.

### Fixed
- **Safe `host stop` recovery on stale `host.pid`:** When `host.lock` is held by a live host but `host.pid` is missing or stale (such as after an in-place Windows MSI update), `gald3r host stop` now queries `GET /host/v1/health`, verifies the reported PID is a live Gald3r host process before issuing a cooperative stop request, refuses unverified PIDs, and prints actionable manual recovery guidance (`host.pid`, `host.json`, port `7676`).
- **Longer busy-host upgrade pre-flight wait:** Raised the timeout querying `/host/v1/project-agents` during upgrade pre-flight from 3s to 15s and added `gald3r host status`/`stop` guidance when the host is busy or unreachable.
- **Cooperative stop for no-project MCP bridges:** Fixed `gald3r mcp serve` started outside a project folder so it watches for cooperative stop requests and parent process exit, preventing `gald3r upgrade --stop-processes` and `gald3r shutdown` from hanging on stragglers.
- **Actionable project-agent close diagnostics:** Tracked exact shutdown phases during project-agent close so HTTP 504 timeouts name the stalled step instead of a generic message, and capped deferred-projection lock waits during shutdown to 3s.
- **Accurate PostgreSQL connect failures:** Fixed board inspection to report `server_not_running` instead of `schema_not_installed` when PostgreSQL accepts status probes but connect or open calls time out under load. `gald3r upgrade` now refuses with `database_connect_failed` instead of misplanning an already-imported repository as a fresh import.
- **Pending migrations take precedence:** `gald3r upgrade --dry-run` now surfaces `pending_migrations` before `existing_project` when schema migrations are pending, and reports lock contention explicitly instead of masking it as `existing_project`.
- **Clarified uncommitted `project_id` mismatch:** Added a specific `HEAD`-vs-working-tree `project_id` mismatch message during upgrade checks when tracked `.gald3r/.identity` differs from `HEAD`.

---

## 6.6.112

### Summary

Gald3r 6.6.112 is a major reliability and workflow patch bundling 27 verified fixes and improvements across Windows upgrades, linked Git worktrees, board responsiveness, JSON envelopes, cross-OS identity layout, and maintainer triage.

### Added
- **Cross-OS 4-file identity layout (Phase 1 dual-read):** `gald3r identity split` and `gald3r upgrade --split-identity` separate git-tracked `.gald3r_project/.project` and `.workspace` from gitignored `.user` and `.settings` (with per-machine `path.<machine_id>.*` keys, `.identity.bak` backup, automatic `.gitignore` entries, and transparent legacy `.gald3r/.identity` fallback).
- **Read-only configuration inspection:** `gald3r project-agent inspect --json` and `gald3r workspace inspect --all --json` compare stored PostgreSQL state, effective values, override sources, local projections, and active `identity_layout`.
- **Maintainer inbound `gfix` pull:** `gald3r gfix-harvest pull --maintainer` pulls redacted client/user-submitted `gfix` reports into `bugs/inbox/` with hash-suffixed filenames and fingerprint deduplication (requires paired server deployment).

### Fixed
- **Upgrade, installer & host close reliability:** Increased Windows installer graceful close wait to 15s with blocking executable basename logging; bounded `generated-files.lock` waits below the 20s HTTP close deadline and improved stuck-closing recovery; made `gald3r host stop` exit non-zero on timeout; refused `gald3r upgrade` inside linked Git worktrees; printed PowerShell-safe Git instructions for missing/ignored identity files; fixed `upgrade --dry-run` detection of text-slug project IDs; added `os.SameFile` fallback for mapped SMB drives.
- **Board sync, hooks & CLI ergonomics:** Split `GetBugs`/`GetTasks` deadlines in the PreToolUse task-gate hook; skipped synchronous auto-sync on pure read-only commands (retained on mutating flags); added a lock-free fast path in `gald3r_api.account_ensure_retail`; standardized `--json` v2 envelopes across `feature list`, `subsystem list`, `config workflow`, and `task assessment status`; made `identity retarget` safe under `split_v2`; preserved UTF-8 BOMs on unmarked root instruction files; gated root-instruction user-edit bypass strictly on `root_instructions`; pruned stale `Full`-only commands when switching to `platform_native`; synced `workspace_role` on autonomous child registration; clarified `dispatch_failed (linked work present)` in deliverable status; conservative `stale-claims` recommendation.

---

## 6.6.85

### Summary

Gald3r 6.6.85 is a focused reliability patch addressing team onboarding, linked Git worktrees, UTF-8 BOM handling, and release-automation polish.

### Fixed
- **Actionable diagnostics for missing or gitignored project identity:** Board-sync refusals now clearly detect when `.gald3r/.identity` is ignored by Git or absent from `HEAD` while board files are tracked, instead of routing project owners into a join deadlock.
- **Clear project UUID mismatch errors on join:** Joining a checkout with a mismatched project UUID now displays both the checkout's project UUID and the supplied argument.
- **Clearer organization board resolution messages:** When joining a company board with no mirrored rows yet in the caller's verified organization, the server now distinguishes unmirrored boards from legacy intake-only rows without exposing cross-organization existence.
- **Linked Git worktrees permitted in identity checks:** Running Gald3r commands inside a linked Git worktree of the same repository now passes identity verification instead of falsely refusing as a copied project (plain copies and unrelated repositories remain refused).
- **Worktree and mapped-drive safety in commit verification:** Commit-message board checks now resolve the main checkout root via Git's common directory for linked worktrees and preserve mapped-drive paths over SMB.
- **UTF-8 BOM handling in run-state hook:** Stripped leading UTF-8 BOM bytes before parsing `ggo_run_state.json` in the stop-hook dispatcher.
- **Release automation:** Granted `actions: read` on the promotion workflow for chained documentation export and recorded the `6.6.77` server commit baseline.

---

## 6.6.77

### Summary

Gald3r 6.6.77 delivers this cycle's new capabilities **plus a full catch-up listing of 73 completed items** (and earlier reconciled deliveries) that were previously omitted from release notes due to board-tracking drift.

### Added

#### `platform_native` Enforcement, Guardrails & Schema Parity
- **Auto-approval at creation strictly for `platform_native`:** Newly created tasks and bugs auto-approve with an auditable creation note in `platform_native` projects, keeping `lite`, `full`, and `swarm` strictly owner-gated.
- **Lifecycle checkpoint command:** Added `gald3r platform-native checkpoint <ID> --stage <working|finished|merged|complete>` to advance items through PostgreSQL lifecycle history.
- **Embedded parallel-worker safety rules:** Compiled parallel-worker safety rules directly into the `platform_native` guide.
- **Live PostgreSQL pre-tool task gate:** Hardened the pre-tool gate in both the compiled hook binary and Python hook layer for Google Antigravity, Claude Code, Cursor, and other supported tools—checking live PostgreSQL approval and active claim status before edits.
- **Live PostgreSQL `commit-msg` hook:** Verifies item existence, approval, and stage status on `Task:` / `Bug:` commit trailers against PostgreSQL.
- **Required classification at creation:** Enforced subsystem and feature membership on task and bug creation.
- **Paired schema migrations & 32-char revision guard:** Paired server migrations for `platform_native` auto-approval, sync keys/account periods, librarian schema, and settings cascade; shortened unapplied migration revision IDs to fit PostgreSQL's 32-character version table (with automated guard test), verified end-to-end on PostgreSQL 18 with `pgvector`.

#### Cross-OS System Tray & Throne Desktop
- **Cross-OS system tray / menu-bar helper:** Added token-free `gald3r host tray-status [--json]` and the standalone persistent tray helper showing live host/database health, quick-launch for Throne, Gald3r IDE, Gald3r MD, and Longship (clearly reporting missing binaries), update checks/upgrades, and separate **Quit tray icon** vs. **Stop host and quit** actions. *(Built on Windows, macOS, and Linux; live-verified on Linux desktop.)*
- **Remote Assets Throne UI & desktop IPC:** Added **Credentials → Remote Assets** with local/remote filtering, 6-level scope preview, readiness/lease actions, and a fail-closed desktop IPC binding (read-only outside the desktop shell or for non-owners).
- **Owner dashboard, 3-strike Human Work Queue & Public Content:** Added Throne's owner dashboard, 3-strike AI-review Human Work Queue, and **News → Public Content** view with account-switch cache clearing.
- **Council Room host proxy & context selector:** Proxied council execution through the Go host (no bearer tokens in webview memory) with `room_context` selector and Best-Strategy Trio preset.

#### Unified `remote-assets` & Librarian (Option A)
- **Full `remote-assets` CLI lifecycle:** Added `gald3r remote-assets {kinds,scopes,validate,register,list,bind,readiness,lease,release}` covering Phase 1 compute and Phase 2 devices with 6-level scope inheritance and readiness-gated leases.
- **Librarian agent, skills & project type:** Added the canonical `librarian` agent, progressive-disclosure skills, optional project type fit-out (`competitive_research` / `competition_research` aliased to `competitive_intel`), and opt-in catalog entry.
- **Librarian local schema & row-sync classification:** Added the local PostgreSQL research schema (11+1 tables + slot receipts) and classified GitHub issue triage and 12 research tables as machine-local.
- **Librarian cross-platform CLI:** Added `gald3r librarian source {add|list|show|update|archive}`, read-only idempotent `import-legacy`, customer-export-safe `export`, and terminal `read {editions|alerts}`.
- **Librarian portable scheduling:** Ported the 4 scheduled research jobs and playlist queue cross-platform, with the unattended local research scheduling specification.

#### Sync, Settings Cascade, Vault & Newsfeed
- **Task & bug conflict detection:** Added reachability-first row-sync conflict detection with `landing_proofs` and local proof resolution so clients know which copy landed and what must be pulled.
- **Sync keys & account periods schema:** Added stable UUIDs across the seven account-owned tables, begin/end dates on accounts, and account-scoped uniqueness on layout settings.
- **Generated row-sync functions (child lists, history, actors, soft delete):** Added full child-list replacement, additive history merging, actor mapping, soft delete/undelete travel, and named unmapped-actor errors.
- **Native sync session check client:** Added the Go native sync session-check call and typed answers.
- **Valkyrie periodic board pull:** Connector loop invokes board pull each tick in server-authority mode (fail-soft, logging recovered panics).
- **Database-backed settings cascade (schema foundation):** Added scoped `setting_value` overrides (`company` → `team` → `user` → `workspace` → `project` over factory defaults) seeded with configuration, automation switches, `review_fail_cap`, and independent project-agent conversation defaults (`claude` / `claude-sonnet-5-5`).
- **Public Vault, Video Newsfeed & editorial audit:** Added server routes, dual kill-switches, score/volume bands, append-only editorial audit, and non-export provenance enforcement.
- **Conversation room context & Round-1 snapshots:** Extended conversation scope with `room_context` taxonomy and isolated Round-1 snapshot rules.
- **Per-project hosted-worker tool opt-in:** Added `worker_allowed_tools` (empty by default, owner-set) so hosted workers can be authorized to invoke interpreters such as Python.

#### Field Reporting, CLI, MCP, TUI & Release Tooling
- **Updated `gfix` report form & GitHub issue templates:** Added `project_type`, `sdlc_flavor`, `layout_version`, `schema_version`, `ai_platform` (including Google Antigravity), `component`, and `install_method` fields across CLI flags/auto-detection, redacted bundles, embedded template (`v2`), and public GitHub issue forms.
- **Automated Star History tracking:** Added a daily dark-mode Star History SVG generator workflow (ready for `README.md`).
- **Longship TUI idle mini-games screen (reconciled):** Discoverable, keyboard-operated Games screen inside Longship.
- **MCP Streamable HTTP SSE & large image links (reconciled):** Added resident HTTP SSE streaming (`Last-Event-ID` replay, Origin checks) and resource links for large screenshots.
- **Vault written-notes-only indexing (reconciled):** Vault catalog indexes authored notes only, never raw cloned repositories.
- **Computed development version counting (reconciled):** Computes `6.Y.N` from completed/shipped items since the previous release anchor (`completed` and `ships` readings, stale-anchor refusal).
- **Public-boundary issue triage rule & private lab testing docs (reconciled):** Explicit hygiene rules keeping internal details off public issue threads, plus native Windows/macOS/Linux qualification docs.
- **Review-admission recovery options (reconciled):** Added operator-only `gald3r task review-admit --supersede` and `--apply-recorded-verdict`.

### Fixed

#### Review & AI Provider Reliability (Public Issue 86)
- **Infrastructure error classification:** HTTP 402, 429, 401, 403, and 5xx responses, TLS handshake errors, timeouts, and insufficient-balance/credit messages are classified as `infrastructure_error` transport failures—never as substantive review `FAIL`s—so items stay in `Review Wait` and `fail_count` does not increment.
- **Reasoning-only empty completion diagnostics:** OpenAI-compatible adapters track reasoning token usage and report reasoning vs. completion vs. zero answer tokens instead of a generic "no explicit verdict" error.
- **External reviewer CLI preflight & SHA contract:** `go-review` checks whether the external reviewer CLI is usable before creating worktrees or spawning child agents, and `--help`/refusal messages clearly state the full 40-char SHA-1 (or 64-char SHA-256) and current checkout `HEAD` requirement.
- **Empty assistant content & role prompt guards:** Prevented `null` assistant message content in backend packages, skipped empty role prompts when adding duplicate models with no role, and included single-line ASCII-safe excerpts in hallucination guard failures.

#### `platform_native`, Upgrades, Linking & Database Fixes
- **Claimed-task checkpoint completion:** Fixed `platform-native checkpoint --stage finished` failing on claimed tasks requiring an active completion attempt or dedicated writer.
- **PostgreSQL `registry_list` UUID fix:** Restored canonical `record_uuid` return so task/bug feature linking works for legacy imported features.
- **Released-dependency clearance fix:** Released, completed, and closed prerequisites clear dependency checks even when legacy status fields are empty.
- **Windows older-schema upgrade repair (reconciled):** Emergency preflight repair for imported Windows checkouts on an older PostgreSQL schema.
- **Batch upgrade `--except` & version recording (reconciled):** `gald3r upgrade --all` honors `--except` flags and bare folder names, and records the upgraded version in `.identity` and the project row.
- **`workspace order intake` classification flags:** Accepts `--subsystem` and `--feature` when taking in work orders lacking classification.
- **Overlay refreshes preserve custom content:** Preserves user edits outside generated marker blocks (`AGENTS.md` and sibling instruction files), includes `.claude/agents/README.md` in the Claude overlay, and filters non-agent docs across platform transforms.
- **Controller workspace manifest rewrite (reconciled):** Rewrites controller workspace manifests from PostgreSQL when a member or workspace name changes.
- **Same-second database backup collision fix (reconciled):** Generates distinct sequential filenames when two backups run in the same second.
- **PostgreSQL 18 deployment manifests (reconciled):** Updated server restore drill, overlay patches, and migration job manifests from PostgreSQL 16 to PostgreSQL 18.
- **Approval-pickup & soft-delete classification probes:** Fixed classification probes in database migration tests.

#### CLI, Fleet, Sync, Doctor & Test Hygiene (Reconciled)
- **Specific World Tree sync failure messages & actionable `sync status`:** Specific failure classes replace generic errors, and `sync status` prints the real cause plus one clear next step.
- **`gald3r doctor` clean exits & valid suggestions:** Exits `0` on healthy installs and recommends only existing commands.
- **`metrics backlog` & `workspace dashboard` on PostgreSQL:** Read the live PostgreSQL board instead of retired SQLite files.
- **Leaner default `gald3r status`:** Dropped empty/zero placeholders and internal lifecycle fields from default output (`--verbose` for internals) and reduced runtime overhead.
- **Accurate fleet build identity & content-based overlay staleness:** Shows exact build hash, commit, and schema level each running program answers; fixes `wrong_binary` and stopped-member `unhealthy` readings; compares overlay content.
- **MCP STDIO bridge diagnostics & shutdown:** Fixed Codex STDIO bridge startup diagnostics and cooperative shutdown.
- **Liveness guard, filing refusals, command-tree goldens & coverage:** Fixed liveness guard test annotations, printed member-relative paths on controller filing refusals, refreshed command-tree goldens, classified 42 missing leaf commands in switch-coverage checks, and stabilized 65 failing tests plus a panic in the commands test suite.
- **Portable release & hook tooling:** Fixed Linux/macOS manifest defaults and missing `local_path` handling in version counting, replaced non-executable Windows-path `pre-push` hooks with portable executable hooks, updated release workflows to current repository names, documented the `6.0.0`-to-candidate upgrade proof, and aligned parked workflow test copies after chaining docs export into promotion.

---

## 6.6.37

Gald3r 6.6.37 fixes PostgreSQL feature linking (`BUG-097`) across CLI, MCP, epic expansion, and hot-inbox drafts, lays the foundation for multi-agent council rooms in Throne and the CLI, smooths out local AI provider edge cases, and sharpens sync and vault parity.

### Feature linking works end-to-end on PostgreSQL again

- **Legacy and modern features link cleanly (`BUG-097`):** `gald3r_api.registry_list` now returns each record's canonical `record_uuid`, and `gald3r task feature` / `gald3r bug feature` resolve UUIDs directly from PostgreSQL—even for older imported features.
- **No more dropped features across creation paths:** `--feature` / `features` now flows through IDE MCP creation, `gald3r task expand`, and hot-inbox task and bug drafts.

### Multi-agent council rooms (foundation)

- **Room context & Round-1 snapshots:** Conversations now carry an explicit `room_context` taxonomy and isolated Round-1 snapshots, backed by an authenticated host council route, CLI flags, and Throne's Council Room selector and Best-Strategy Trio preset.

### Smoother local AI & agent diagnostics

- **OpenAI-compatible local backends:** Assistant messages with empty content default cleanly to `""`.
- **Safer model edits & clearer guard errors:** Duplicate-model edits with no role skip empty role prompts, and hallucination/plan-skip guard failures report the rule name and a single-line ASCII-safe excerpt.

### Sync, vault, and platform polish

- **Plain-language sync failures & building blocks:** Explicit guidance for `refused`, `not_supported`, `probe`, `local_board`, and schema denials; `POST /sync/native/session` client caller; fail-soft Valkyrie `BoardPull` hook.
- **Vault & overlay parity:** Hook-based vault reindexing now matches the CLI (`research`, `knowledge`, `projects`, excluding `research/github_repos/`, requiring `title:` frontmatter); `platform_native` is registered in `flavours.json`; non-agent docs are filtered cleanly; `hook_scripts` are counted separately from registered hooks.

### Coordinate your upgrade

Back up your local database and keep the previous installer before upgrading. Stop running agents cleanly, upgrade all clients together to 6.6.37, and run `gald3r db start` / `gald3r upgrade` so the updated `72_registry_list` database function is applied.

## 6.6.36

Gald3r 6.6.36 promotes `platform_native` into a first-class workflow in PostgreSQL and the CLI, keeps task and bug tracking intact when your AI platform works its own way, and fixes `gald3r identity check --dir`.

### `platform_native` is now a first-class workflow

- **First-class workflow in PostgreSQL:** Migration `0033_platform_native_sdlc_flavor` registers `platform_native` inside `gald3r.sdlc_flavor` alongside `lite`, `full`, and `swarm`, with idempotent `item_stage_transition` rows so `platform_native` items move cleanly through lightweight review, merge, and completion without heavy Full/Swarm review gates.
- **Switch workflows from the CLI:** `gald3r config workflow platform_native` (including `--all`) is now supported directly alongside `lite`, `full`, and `swarm`, with updated command-reference documentation.
- **Safe overlay refreshes:** Overlay refresh and pruning now check `flavours.json` before touching existing reviewers, agents, or hooks, preventing accidental pruning on `platform_native` projects.
- **Built-in tracking and lifecycle checkpoints:** `gald3r platform-native` now keeps work tracked with tasks, bugs, features, subsystems, and `Task:`/`Bug:` commit trailers across five clear checkpoints (`created`, `working`, `finished`, `merged`, and `complete`).

### Identity diagnostic fix

- **`gald3r identity check --dir` (`BUG-125`):** `gald3r identity check` now respects the global `--dir` flag instead of falling back to the current working directory (`--root` > `--dir` > cwd).

### Coordinate your upgrade

Back up your local database and keep the previous installer before upgrading. Stop running agents cleanly, upgrade all clients together to 6.6.36, and then run `gald3r upgrade` on your projects.

## 6.6.35

Upgrades should finish without fighting your machine host, stalling in old worktrees, or quietly touching a retired SQLite file. Gald3r 6.6.35 fixes those upgrade and host shutdown failures on Windows and Linux, tightens PostgreSQL diagnostics, and makes Throne Approvals and Workspaces faster and easier to read.

### Upgrades and host shutdown stop hanging

- **Bounded shutdown and no restart loops:** Closing a project agent now stops waiting after 20 seconds and reports `504` with `state=closing` and its busy reason instead of hanging indefinitely. Opening a project refuses dying contexts, daemon deregistration waits until the resident closes, and a crash restart deferred by an upgrade hold backs off cleanly instead of firing right away.
- **No cross-project lock stalls:** `Executor.Pass` now uses a cancellable lock and respects context cancellation so a busy project cannot freeze an idle project's shutdown. Valkyrie's state push now uses the run context instead of a background context, and `host stop` checks stop requests before taking another ticker pass.
- **Faster upgrades on repos with worktrees:** Instruction-file pruning now skips `worktrees`, `.git`, and `node_modules`, removing multi-minute stalls during upgrades.
- **Cleaner Windows state handling:** Missing `gald3r_version=` lines in `.gald3r/.identity` are inserted instead of being logged as already current, UTF-8 BOMs are stripped when reading `ggo_run_state*.json` handover files, and worktrees with only CRLF-vs-LF differences are no longer flagged as dirty (`BUG-096`).

### Keep PostgreSQL boards honest in sandboxes and diagnostics

- **No silent writes to retired SQLite boards:** `rememberLogs` and `artifactdb` now check the switch guard before opening or creating `.gald3r/gald3r.db`. Read-only commands (`platform-native check`, `identity check`, and read-only `doctor`) run with the switch guard in read-only mode so they never write to or create a zero-byte SQLite file, while pre-switch `gald3r db start` upgrades and `db switch --back` keep working.
- **Clearer diagnostics:** `gald3r platform-native check` reports the switch marker path, state (`present`, `absent`, `ambiguous`, `inaccessible`, or `unresolved`), and local PostgreSQL hints without exposing secrets, and warns not to re-run `gald3r db switch` when a sandbox hides your home config. `gald3r identity check` and `doctor` warn on foreign-OS absolute paths without rewriting git-tracked `.identity` files.

### Throne Approvals and Workspaces

- **Pause button reliability (`BUG-014`):** Clicking Pause verifies that `hold=paused` persisted inside the database transaction, keeps controls honest while saving, and surfaces an alert if the pause did not stick.
- **Faster, cleaner Approvals layout:** Scope filters are grouped with borders (`Workspaces` first, then folder-name `Projects`, `Features`, and `Subsystems`), duplicate project dropdowns are removed, status chips support multi-select with live counts, `Approve all` applies directly to filtered rows, and record-type tabs stay mounted for one-shot loading.
- **PostgreSQL workspace hydration without wrappers:** Throne reads `workspace_id`, display names, `controlled_members`, `controller_path`, and verified local paths directly from PostgreSQL (with clean offline fallback and cross-OS path rejection on both Windows and POSIX), so repos with stale Windows links or unfilled template manifests still group cleanly under their controller.

### Coordinate your upgrade

Back up your local database and keep the previous installer before upgrading. Stop running agents cleanly, then upgrade all clients to 6.6.35 together before resuming background workers. Linux and macOS packages now include Gald3r IDE alongside Windows with stamped release versions.

## 6.6.33

### Let your AI platform work its own way

Use the new `gald3r platform-native` commands (`guide`, `check`) and `/g-platform-native` dispatch to work against PostgreSQL-backed tasks and bugs with strong acceptance criteria, letting each tool and model pick its own execution strategy.

### Gald3r IDE on all three operating systems

Gald3r IDE now ships in the standard Linux (`gald3r_ide`) and macOS (`Gald3r IDE.app`) packages alongside Windows.

### Classify tasks and bugs when creating them

`gald3r task add` and `gald3r bug add` accept atomic `--feature` linking alongside `--subsystem`, and board creation validates subsystem and feature membership directly in PostgreSQL. Non-worktree agent runs and worktree runs file directly to PostgreSQL with deferred markdown refreshes, and `gald3r order intake` resolves subsystem tags from impacted paths.

### Review and approve cleanly across CLI and Throne

Owners can approve or deny tasks and bugs from the CLI or with `/g-approve`. In Throne, Feature approvals add a sortable feature ID column (`FEAT-NNN`), filter scoping and contrast are fixed across light and dark modes, long paths wrap cleanly, and Workspace Graph guards against null pulse events.

### Triage external GitHub issues and trim MCP tool overhead

Use `gald3r github-triage` (`add`, `list`, `decide`) to store sanitized, quarantined external issue reports in PostgreSQL before approval. Set `GALD3R_MCP_TOOLSET=hybrid` to opt into the smaller MCP surface backed by `gald3r_tool_search`, `gald3r_call_read`, and `gald3r_call_write`.

### Diagnostics, platform freshness, and budget-checked skills

`gald3r doctor` checks platform registry freshness and double-load collisions, detects offline-launch mode mismatches, and verifies cross-OS migration, mount, user identity, and presence state. Oversized skill files were split into reference documents with automated budget gates, six additional V5 project selftest checks were ported, OpenCode V2 compiled hooks are accepted, and zero-byte legacy `gald3r.db` files no longer block upgrades.

### Coordinate your upgrade

Back up the database before upgrading. From the original checkout, preview with `gald3r upgrade --dry-run`, then run `gald3r upgrade`. This release advances the native PostgreSQL schema (classification validation and `github_issue_triage`), so upgrade clients together before resuming synchronization.

[Release notes and downloads](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.33)

---

## 6.5.107

### Find work in Full

The slash commands `/g-go-code` and `/g-go-review` can find eligible tasks and bugs in the current project without an ID. Use `--dir <project-root>` for another project or specify one record with `tasks <id>` or `bugs <id>`.

### Set spending limits before a worker starts

In Throne, set token and USD limits for an item, repository or day. Scheduled work and **Run now** check the available budget before queueing and again before launch. The spending view separates reserved amounts from committed charges.

Some providers report usage only after the job finishes. **Approve once** accepts the risk of exceeding the remaining budget for that job and route. It does not impose a live cutoff. Spending approvals stay on the installation that granted them.

### Resume work and review approvals

Gald3r checks that a checkout belongs to the active attempt before resuming it. A worker waiting for spending approval no longer triggers a false exit alert. In Throne, select individual approvals or all filtered results, review the selection and refresh any record that has changed.

### Preserve project edits during upgrades

On Windows, v5 import and project backup leave the active upgrade lock in place without trying to read it. An upgrade retry tells you where protected edits were kept. A refresh preserves your text above an unchanged, verified Gald3r block in `GALD3R.md`. Changes inside the block still require review. Resident upgrades check the destination of linked installation folders.

Back up the database before upgrading. From the original checkout, preview with `gald3r upgrade --dry-run`, then run `gald3r upgrade`. Check the board and spending settings before restarting scheduled workers.

## 6.5.52

### Review the tests that matter

The Full workflow asks the coder to name the tests that cover a change and report what ran. When a Go test fails, the review gate can rerun that case in isolation and compare it with the current target branch. This helps distinguish an existing failure from one introduced by the change.

### Keep review attempts accountable

A failed review counts toward a project's retry limit. If the reviewer cannot finish or the outcome cannot be recorded, resolve that interruption before starting another coding round. The owner can authorize a further attempt on a parked item.

### Check approvals against current requirements

Acceptance checks use the current ordered checklist in PostgreSQL, including when the project file has yet to be generated. A previously saved checklist cannot authorize a new owner-only condition. Use `gald3r task ac-check --help` to see how to prepare an approval request.

### Track work through release

When you approve a review in a Git project on PostgreSQL, supply the full commit you reviewed with `--reviewed-sha` unless the review already records that commit. If the change has yet to reach the integration branch and its required remote, it stays in Merge Wait.

After integration, use `gald3r task land ID` or `gald3r bug land ID` to check the existing review. These commands verify the change without pushing or merging it. Release counts use evidence from the selected commits.

### Coordinate your upgrade

Upgrades warn about older launchd and systemd jobs that can conflict with the machine host. The scheduler can resume at a future scheduled time when it verifies that the previous owner exited. Check host status for any remaining held jobs and the reason they are waiting.

Keep a database backup. The native synchronization level is unchanged from 6.5.26. Upgrade each client to apply the new review and landing rules on its local board.

[Release notes and downloads](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.5.52)

---

## 6.5.26

### Work with several Markdown documents

Use tabs, the folder explorer and the heading outline to move between documents. The next file replaces a preview until you edit it or mark it as a favorite. Recently viewed, edited and closed files have separate lists. When a file changes on disk, the toolbar lets you reload it and warns before discarding edits.

Edit with the formatting ribbon or keep the source beside its preview in Split mode. Read mode displays supported HTML and local images from the document folder. Supported remote badges load only when you ask. Printing leaves out the outline, and HTML exports keep its navigation links.

### Read and review work in Throne

Open Markdown in Read mode and choose Edit or Split where you have permission. Save your custom reading colors for Markdown on this device. Reading width stays independent. Sharing a palette across devices requires an eligible sign-in. Team and company access requires a current permission check.

Open Approvals to filter by project, workspace, feature and subsystem together. Expand an item to inspect and approve its controller tracker or prerequisites separately. A prerequisite can still block work until it is completed. History filters can include released work without making it eligible for bulk approval.

The Company menu can recover after a temporary membership lookup failure. Signed-in users can open the release page from the update notice beside the installed version.

### Connect work to pull requests

Link tasks and bugs to GitHub or Gitea pull requests. Configure the destination and grant push permission before publishing a branch. The review follows the exact commit. A failed review keeps the same pull request open for corrections. Missing credentials or a missing remote leave local work available.

Use `gald3r pr list` to inspect local records. To reconcile a pull request on `origin`, run `gald3r pr sync task ID` or `gald3r pr sync bug ID` with the item number. The command respects the current session’s push permission.

### Coordinate your upgrade

Upgrade clients together before resuming synchronization. This release adds pull request records to the synchronized board. Earlier clients must upgrade before native board synchronization can resume.

[Release notes and downloads](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.5.26)

---

## 6.4.36

### Review work across a workspace

In Throne, review tasks and bugs together by project, subsystem or feature. Items without a group remain visible. A group has its own approval state. Approving the group leaves individual tasks and bugs unchanged, including items added later.

To approve several items at once, preview the selection and confirm the exact items you want. Gald3r rechecks the project, group membership and item revision before applying a decision. A single item can appear in several groups and receives only one decision. Approval alone does not launch a worker.

### Choose different workers for different roles

A named profile can use a different runner, model source or credential reference for each role. For example, a team can use a local model for one role and a hosted account for another. Roles without an override use the profile settings. Company and team restrictions still apply.

Run `gald3r config agent profile create --help` or `gald3r config agent profile update --help` for the new `--role-runner`, `--role-source` and `--role-credential` flags. Supply a credential reference, never the secret itself.

### Start work and recover interrupted runs

On Windows, when the selected profile uses Claude, `gald3r go-code TASK` without a model override hands the request to the project's agent and starts it if needed. The command returns an instruction ID. Run `gald3r project-agent status` to follow progress. A successful handoff means the request was submitted, and the work still needs to finish.

If a worker stops before handing off its changes, the recovery instructions now identify the owning project. A board sync refusal distinguishes a checkout that needs `gald3r setup join` from an expired or missing sign-in.

### Inspect task relationships

Run `gald3r task show` with a task ID, or use `gald3r task list --json`, to see the parent epic and its children. The CLI now reports an assigned epic correctly and refuses an overlong subsystem name before saving it.

### Coordinate your upgrade

Update the clients that share a board together. Gald3r World Tree and the desktop clients need compatible sync rules for group approvals and membership links. Preserve your local work if sync asks for an upgrade.

[Release notes and downloads](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.4.36)

---

## 6.4.25

### Choose what agents can pick up

Tasks and bugs now need approval before an agent picks them up. After you upgrade, both existing and new items start unapproved. Current claims continue. Your team can approve the next few items without sorting the entire backlog first.

In Gald3r Throne, open a project and choose **Task approvals** or **Bug approvals**. Tasks appear in descending order of value and bugs in descending order of severity. Select a row to see the details, then select it again to collapse it.

- **Approve** makes the item eligible for the next pickup. Dependencies, holds and the other eligibility checks still apply.
- **Deny** clears approval and leaves the item on the board. It does not end a current claim.
- **Pause**, **Cancel** and **Delete** ask for confirmation. Cancel and Delete keep history. These actions are unavailable during an active claim.
- **Independent AI analysis** requests a separate assessment from the project agent. It can use model resources. It does not approve the item or start a fix.

Run `gald3r status` to see approved and unapproved open tasks and bugs separately. The task and bug lists also show approval. When no task is ready, `gald3r task next` distinguishes tasks awaiting approval from tasks gated by their title. If your work queue is empty after upgrading, check approvals before changing priorities or removing dependencies.

### Clearer worker profile guidance

If you run a profile command outside a project, Gald3r now explains how to select a project. If your selected account profile requires the headless worker loop, the coding command names the profile and shows the command to use. The selected workflow and approval checks still apply.

### Coordinate the upgrade

Update every client that shares the board before resuming automated work. Older clients cannot enforce the approval rule locally. Native PostgreSQL sync requires a matching World Tree upgrade. If sync asks for an update, keep your local work and check both versions.

[Release notes and downloads](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.4.25)

---

## 6.4.14

### Choose which AI account runs your work

Name your AI sources and accounts once, then choose which one a run uses. The command line, Throne and Gald3r World Tree read the same names. Gald3r never picks a model for you: nothing is chosen by default.

After upgrading from 6.3.8, choose a worker account once. A project with no worker provider and model configured is no longer given a built-in default, and starting a coding or review worker is refused with a message that names the fix. Create and select an account with `gald3r config agent profile create` and `gald3r config agent profile select`, or set the provider and model in the project's `AGENT_CONFIG.md`.

Workers that `gald3r go-code` runs through Gald3r's own agent loop are now confined to their worktree: they can only list, read and write inside it, and if Gald3r cannot set that up the worker is not started and you are told why. Workers run by an external program such as Claude Code or Codex, and launches by other commands, run with your normal access, as before; extending confinement to them is in progress.

### Upgrades

A version 5 project's upgrade could stop at the step that imports its logs ("JSON cannot hold BLOB values") when the old log database held binary data. The logs are now imported, bad bytes are replaced and every row is kept. An upgrade step that stops responding is now stopped with a message; press Ctrl-C to end it. Upgrading a project is one-way. The upgrade backs up your database first; to return to 6.3.8 on that project, restore that backup. 6.3.8 will not open an upgraded database, and some 6.3.8 commands wrongly tell you to run `gald3r upgrade`: ignore that and restore the backup. Right after an upgrade, `gald3r validate` may list items (exit code 1) for tasks in the paused, cancelled or consolidated folders. Your board is correct and nothing needs doing; this is being fixed.

### Editors, Gald3r World Tree, desktop

- A reply of up to 16 MiB arrives whole through the stdio bridge; a larger reply fails with a message that names the limit. The local MCP service answers one JSON reply per request over HTTP and offers an authenticated event stream.
- The background connector asks Gald3r World Tree every 60 seconds with a per-project offset and backs off on errors, instead of every ten seconds, so a busy Gald3r World Tree is less likely to slow or time out sync.
- Gald3r Markdown opens documents in its own window on Windows, macOS (Apple silicon) and Linux, and remembers your reading width.
- Longship shows the conversation while a turn is running.
- A new always-on rule, desktop platform parity, asks for evidence from Windows, macOS and Linux before a feature is called supported or tested on the desktop.

## 6.3.8

Fix a local project upgrade that could incorrectly request a company join when the machine database had pending migrations. The fix covers single-project and batch upgrades and preserves checkout identity checks.

## 6.3.7

### Upgrade an imported project at work

An existing checkout already imported into PostgreSQL can now run `gald3r upgrade` even when its company has no World Tree board for that project. The same fix applies to `gald3r upgrade --all`. You can keep the original SQLite files in place. Company synchronization becomes available after the project joins its company board.

### Desktop and terminal

- Throne adds personal topic choices, editable Company records and a choice of Mahjong tile faces. Company synchronization uses the updated World Tree service and the signed-in user's permissions.
- Longship includes the reviewed Codex Lite and Claude Lite changes.
- The Windows package includes the native Markdown editor with its own window and reading-width control. The macOS package places Throne where Finder and the CLI can launch it.

## 6.2.61 — Two checkouts, one company board

A teammate can clone a single project, sign in with their own work account, and join the board you already use. Each person keeps their own checkout path. Both can see who made a change, even when they work on the same task.

This release also expands Throne. You can open a conversation from a project, find and message a coworker, inspect a resident’s launcher, and manage trusted plugins from the desktop.

### Talk to the people working on a project

In Throne, open a project room from its Project page and read the conversation where the work lives. In Group Chats, choose the company or team, create a channel, read its history and see unread replies. Search the directory to start a direct message with a coworker. If you belong to several companies, the picker keeps the teams in the selected organization visible.

### Find people and manage a company in Throne

Search, sort and filter the Company and Teams views. Open an employee profile from Company, Teams or Users and edit the fields your role permits. Administrators can manage organization profiles, branding and credentials. A permission denial on one World Tree request now leaves your signed-in session intact. Company features require a compatible World Tree deployment and the appropriate permissions.

### See where work is running

Project and workspace pages show recorded work timings. The resident view identifies the parent launcher and the time of the last record, so you can tell which process started a resident and how recent its activity is.

### Manage plugins and connected mail

Throne’s Marketplace can browse, install and update trusted local scripting packages. When a local installation fails late in the copy, the installer preserves the existing package. The mailbox integration adds personal Gmail consent and repairs submission through Gmail and Microsoft Graph for configured accounts.

### Take a break without leaving the session

Throne’s Fidget menu includes a full five-level Turtle Mahjong solitaire board. Ask for a hint and the game announces the positions of both matching tiles. Longship opens terminal games in the current session, and the CLI offers standalone games.

### Install the standalone IDE on Windows

The Windows suite includes the standalone Gald3r IDE again. The MSI installs `gald3r_ide.exe` alongside the other suite programs.

### Join the existing project

In a fresh clone, run `gald3r setup join PROJECT_UUID --org-id ORGANIZATION_UUID` with your own company sign-in. Ask the project owner for the two UUIDs. You can work on the assigned repository without downloading the entire workspace.

### Keep work from an earlier import

If an older client already imported this checkout, add `--reconcile-import` to the join command. Gald3r backs up the database and board files, checks them against the original import, and pulls the company board. It stops and identifies a local edit or renamed task file that needs your attention. If the database schema is older, run `gald3r db start`, then retry the join.

### See both sides of an edit

In a two-user test, a developer recovered a 14-task board imported by 6.1.183 in the same checkout and database. Both developers received each other’s changes. When both changed the same title, the first title stayed on the task and the second appeared in a note both could read. Windows task and bug descriptions now also display correctly when Markdown uses CRLF line endings.

### Recover deleted work and upgrade larger workspaces

Use the deleted-item commands to inspect and restore eligible tasks or bugs with their original IDs. Database backups also retain named repository remotes and deletion history. Batch project upgrades skip projects already current and report progress through the remaining projects.

[Downloads and verification](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.2.61)

## 6.1.183 — 2026-12-08

Windows MSI upgrades and repairs now preserve running editor MCP connections. Existing sessions keep their working executable while new launches use the replacement. If installation fails, Windows Installer restores the previous CLI and host files.

## 6.1.182

Gald3r 6.1.182 replaces the withdrawn 6.1.181 release. If you have 6.0.0 or 6.1.181, install 6.1.182 once from the downloads page. Windows users can choose the signed MSI or extract the full portable ZIP into its own folder. From 6.1.182 onward, run `gald3r install update` for a verified command-line update.

Gald3r 6.1.182 links work across repositories, gives Throne a workspace map and lets you verify what reached a shared PostgreSQL board.

### Find a workspace and see how its projects fit together

Open a detected V6 workspace from the Workspaces list, then choose Topology to see its project graph. The Projects menu puts tasks, bugs, to-dos and logs alongside project stats. You can go from the whole workspace to the record that needs attention in the same window.

### Read the handoff on either side

Throne has communications views at both workspace and project level. Follow the work-order traffic between repositories or inspect messages carried by Valkyrie. Email and chat have separate menus and unread counts. The status bar checks connectivity through the host, so it can show a signed-in connection correctly.

### Keep an issue with the team that owns it

A workspace order can link an existing task or bug in a member project. An API team and a desktop team can keep their own records for the same change, with a controller order pointing to both. Intake works even when the member resident is offline. Permanent record IDs help follow the work across project boundaries.

### Check what reached the other machine

The client and World Tree exchange PostgreSQL rows in both directions. Applying a received edit preserves its maintenance timestamp so the edit does not bounce straight back. A live check sent a task from the client and returned a bug from World Tree. Run `gald3r db sync-status --verify` to compare row contents as well as counts.

### Rename a project without losing its place

Preview a project rename with `gald3r db rename-project --name NEW_NAME` from its folder. The plan names the database and workspace records that will change. Applying it writes a verified backup and updates the project identity and affected workspace files. Removing a retired project also starts with a dry run.

### Give a stalled agent a way forward

A reviewer can retry eligible items parked under an earlier attempt limit. An owner-approved retry can reopen the review, while workers cannot lift an upgrade hold by changing the item status twice. Agent tool processes now start in the project directory. A local OpenAI-compatible model can return an empty reply without poisoning the next request with a null message.

### See what an agent can use

Project-agent status puts the worker’s allowed tools beside its credential list. Host status identifies the project and its restart count. Dashboard and timing metrics read the PostgreSQL board, so the figures follow the same work that appears in the project.

### Bring the project history with you

Preview either a V5 SQLite or V6 PostgreSQL project with `gald3r upgrade --dry-run`, then apply with `gald3r upgrade`. The V5 import works on a copy, keeps bug history and avoids starting the host while it copies the board. Use `gald3r upgrade --all` to work through registered projects in sequence.

### Keep existing setup scripts running

An unattended `gald3r setup --sdlc full` assumes a software-development project and prints the assumption. Setup repair retains the recorded project type and workflow. After an upgrade error, the terminal prints how to prepare a local report with `gald3r gfix`. You can read the draft before choosing to send it.

### Update Windows while the host is running

The signed per-user MSI can replace the installed host executable during an upgrade or repair. A host already in memory takes up the new code on its next start. Windows also has a ZIP for manual placement of the programs. The MSI uses the default program and data locations. Save your work and close Throne and editor MCP sessions before upgrading. With those programs open, the installer can roll back with Windows error 1603.

[CLI guide](https://gald3r.ai/6/command-reference/) · [Upgrade instructions](https://gald3r.ai/6/upgrade-from-v5/)

## [6.0.0](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.0.0) — December 2, 2026

**V6 lets two people work on the same project board from different machines.** The CLI and Throne use PostgreSQL locally. World Tree shares changes between signed-in members of the same organization. On the public candidate, a Linux user edited a task, a second user received it on a Mac, and the Linux user received the Mac user's reply.

- **Upgrade an existing board.** Back up the V5 project and run `gald3r upgrade --dry-run` to inspect the proposed migration. In a rehearsal on a copy of a real V5 project, all 29 tasks and 16 bugs retained their UUIDs, titles, and numeric IDs. V6 displays task numbers without the old T prefix or leading zeros. [Upgrade guide](upgrade-from-v5.md)
- **Install one suite.** The Windows x64 ZIP and helper, Apple silicon macOS installer, and Linux x64 archive include the CLI and Throne. Each package passed a clean install, V5 board migration, and the Full workflow through independent review. The Mac installer is signed, notarized, and stapled.
- **Choose a project workflow.** Lite tracks work. Full guides implementation and review. Swarm supports a single coder working in an isolated checkout. Claude Code and Cursor are the initial supported editor integrations. [Platform support](PLATFORM_SUPPORT.md)
- **Identify the build.** Stable 6.0.0 and RC2 contain identical packages (build `2026-12-02f`). If `gald3r --version` shows the earlier preview build `2026-12-02d`, download 6.0.0 to upgrade.
- **Known issue.** Dispatching a session-executor worker to a different member repository can stop before the worker starts.

V5.1.5 remains available for projects using version 5. [Download V5.1.5](https://github.com/Gald3r-Labs/gald3r_core/releases/tag/v5.1.5)

---

## [5.1.5] - 2026-11-30

**The update check now tells you when a newer Gald3r is out.** Gald3r 5.1.5 is a patch release for 5.1.4. It fixes `gald3r version-check`, which could report "Up to date" on an old install.

### The update check works without a sign-in

- **It reads the public release list.** `gald3r version-check` asked only the Gald3r server, so it needed a signed-in account, and it accepted whatever version that server returned. On a 5.1.1 install it printed "Up to date" while 5.1.2 to 5.1.4 were public. It now reads the latest release from https://github.com/Gald3r-Labs/gald3r_core/releases, the same place `gald3r install update` installs from, and needs no sign-in.
- **An older answer is never reported as "up to date".** If the only answer available names a version older than the one you are running, the check says the latest version is unknown.
- **"Current" is the program you are running.** It was read from the project's identity file, which can name a different version.
- **Clear messages when the lookup fails.** If GitHub refuses the request, usually the hourly limit for requests without a token, the check says so and tells you that setting `GITHUB_TOKEN` raises the limit. If nothing can be reached it says you are offline.
- **The `/g-update` and `/g-upgrade` command text is corrected.** It named a release address that does not exist.
- **Limits.** Pre-release ordering is not compared: a release candidate and its final release with the same number read as equal. This has been tested on Linux and tried on Windows; it has not been checked on macOS.

**If you are on 5.1.4 or earlier,** do not rely on the old check. Run `gald3r install update`, which was not affected.

**Upgrade note:** use the suite installer to update desktop applications; `gald3r install update` updates Core and its companions. Then run `gald3r upgrade-project` in each project so the updated rules, skills and hooks are installed, and restart existing agent sessions.

## [5.1.4] - 2026-11-30

**Portable installs now keep their data in their own folder, and there is a third workflow mode.** Gald3r 5.1.4 is a patch release for 5.1.3. It completes the portable-install fix that 5.1.3 only started and adds SDLC Full as an opt-in workflow.

### Portable installs: the fix is complete on Windows

- **Nothing is written to your user profile in portable mode.** The 5.1.3 fix was partial: on Windows every command still unpacked about 180 embedded system files into `%LOCALAPPDATA%\gald3r` before portable mode took effect. Now portable mode is active before anything is unpacked, and those files stay in the portable folder.
- **`gald3r doctor` still creates a `child_profile` folder** inside the portable home. It uses it when it probes other Gald3r builds it finds on your PATH, so those probes cannot write to your profile either.
- **Limits.** This has been checked on Windows and Linux. It has not been checked on macOS. Normal installs are unchanged.

### SDLC Full: a workflow you opt into

- **A third workflow mode, next to lite and heavy.** Set `sdlc_mode: full` on a task or bug, in `PROJECT.md`, or in `.identity`. Full asks the coding agent for a written verification plan, scoped and recorded test evidence, and an independent read-only review.
- **New pieces:** the `/g-sdlc-full` command, the SDLC Full skill and a read-only reviewer agent. The `g-go` commands now pick lite, full or heavy for each item.
- **`--sdlc-mode` accepts `lite`, `full` or `heavy`** on `task add` and `bug add`.
- **`full` no longer runs the heavy workflow.** In 5.1.3 it was accepted but fell back to heavy. If you set it then, the item now uses Full.
- **Nothing selects Full for you.** No project type defaults to it.
- **Limits.** In this release Full is a written procedure plus the advisory `gald3r verify` check. It does not enforce file ownership or isolation between agents.

### Smaller fixes

- **The workspace skill's example no longer shows a real host name and address.** It uses `build-box` and `192.0.2.10` instead.

**Upgrade note:** use the suite installer to update desktop applications; `gald3r install update` updates Core and its companions. Then run `gald3r upgrade-project` in each project so the updated rules, skills and hooks are installed, and restart existing agent sessions.

## [5.1.3] - 2026-11-26

**Gald3r stops rewriting your files behind your back, and keeps its scratch work out of your home folder.** Gald3r 5.1.3 is a patch release for 5.1.2. It fixes two background rewrites of project files, finishes a fix from a field report, moves part of a portable install's data into its own folder, and moves test and scratch folders next to the repository they belong to.

### Your project files are left alone

- **`HEARTBEAT.md` keeps your comments and formatting.** When the scheduler added its default routines, it rewrote the whole file and dropped every comment and quote. It now writes nothing when the routines are already there, and adds only a missing routine without touching the rest.
- **`INBOX.md` is no longer rewritten just because time passed.** The automatic inbox check rebuilt the index whenever the Age column changed, which left an uncommitted change in the project after almost every session. It now skips the write when nothing else differs. Regenerating the index yourself works as before.

### Fixes from your reports

- **Linked projects can start a review-only run.** The preflight refused the peer snapshot files Gald3r keeps under `.gald3r/linking/_peers/`. They are now accepted. This completes the review-run fix that 5.1.2 began.

- **The honesty gate no longer reads "deploy verified" as a ship claim.** A commit that only moved a task to awaiting-verification could block a review-only run. Real ship claims are still caught.
- **`/g-pt`, `/g-status` and the status skill no longer name things the binary does not have.** They referred to a `project-type` verb, a value chart and two JSON fields that do not exist. The text now describes what the release actually provides.
- **Stopping an autopilot run works on a project that has no `logs` folder yet.** The stop request failed with a missing-file error.
- **Housekeeping no longer blocks a run on Gald3r's own lifecycle-evidence files** in a project whose ignore file is older than those files.

### Clearer task and bug output

- **`task show` and `bug show` show which acceptance criteria are ticked**, as `[x]` or `[ ]`.
- **They also show the workflow mode in effect** and where it came from: the item itself, `PROJECT.md`, the workspace controller, `.identity`, the project type, or the built-in default. `--json` carries the same two values as `sdlc_mode_resolved` and `sdlc_mode_source`. `sdlc_mode: full` is accepted and currently runs the heavy workflow; the full workflow is not in this release.
- **You can set the mode when you create an item:** `task add --sdlc-mode lite` or `--sdlc-mode heavy`, and the same on `bug add`.
- **A task that was handed back no longer looks claimed.** `task show` printed the previous holder on a pending task. A claim on a task in progress or awaiting verification is still shown, and is marked when it has expired.
- **A plain claim no longer prints an autopilot event line** when no autopilot run is active.
- **The "other sessions are writing" warning no longer counts your own commands.** An agent shell that starts a new process for every command was warned about itself after each board write.

### Portable installs: a partial fix

- **Embedded system data in portable mode: partly fixed.** With a `.gald3r_portable` marker next to the executable, `gald3r doctor` and other commands unpacked about 180 files into the user profile. In 5.1.3 those files are written to the portable folder, but on Windows a second copy is still written to the user profile (`%LOCALAPPDATA%\gald3r\embedded_sysdata\5.1.3`). The rest of the fix is planned for 5.1.4. Normal installs are unchanged. *Corrected on 2026-11-26 after checking the published build: this note first said the data stays inside the portable folder.*

### Scratch work lives next to the repository

- **One place for worktrees and scratch folders.** Worktrees already go in a sibling folder named after the repository, `<repository>_worktrees`. Scratch work now goes in `_scratch` inside that same folder: `gald3r selftest` creates its temporary project there, and the shipped agent guidance tells agents to put test folders, throwaway clones and scratch homes there too, never in your home folder or loose in the system temp folder.
- **Leftovers can be cleaned up.** `gald3r worktree janitor` reports stale test folders in `_scratch` and removes them when you pass the apply option. It does not touch anything else in that folder.

### For people who build Gald3r from source

- **Running the tests no longer touches your real Gald3r data.** Test runs wrote fixture data into the per-user store, which could overwrite a machine's identity and billing-trust record. Every test binary now redirects its home, configuration and temp folders to a per-run folder under `_scratch`, and the per-user path lookups refuse a path inside the real home during a test. When the tests run outside a repository the per-run folder falls back to the system temp folder, with a warning.
- **Desktop app builds are reproducible.** The Throne and IDE frontends now build from tracked lockfiles, so a release build no longer changes when a dependency publishes a new version.

**Upgrade note:** use the suite installer to update desktop applications; `gald3r install update` updates Core and its companions. Then run `gald3r upgrade-project` in each project so the updated rules, skills and hooks are installed, and restart existing agent sessions.

## [5.1.2] - 2026-11-25

**Faster replies, one coding agent by default, and a lighter workflow for non-code projects.** Gald3r 5.1.2 is a patch release for 5.1.1. It removes a long pause after every agent reply, makes the autopilot loop run a single coding agent unless you ask for more, adds a lightweight workflow for research and other non-software projects, and fixes seven problems reported from real use.

### No more waiting after each reply

- **Stop hooks no longer hold a reply for minutes.** After every reply, a hook rebuilt the whole notes-vault index. On a large vault that took minutes. The rebuild now runs in the background, at most every 15 minutes, and only rewrites what changed. This applies to Claude Code and Cursor.
- **Your own `index.md` files are left alone.** The vault index hook no longer overwrites a hand-written `index.md`.
- **Every Stop hook now has a time limit**, so one stuck hook cannot hold a reply.

### One coding agent by default

- **The autopilot loop runs one coding agent unless you ask for more.** The default was five in parallel. Use `--lanes N` to opt in to the multi-agent swarm, which is now labelled experimental. If you relied on the old default, pass `--lanes 5`.
- **Worktrees are capped.** A work item can hold at most two live worktrees, and a repository has a total cap (8 by default, raise it with `GALD3R_MAX_WORKTREES`). When a cap is reached nothing is deleted: the loop tells you, and `gald3r worktree cleanup --apply` removes what is safe to remove. If you have leftover worktrees from earlier runs you may see this message on your first run.
- **Long test suites are no longer cut off.** The pre-review check no longer stops `go test` after 10 minutes. It reports progress every minute, and Ctrl+C stops it cleanly.

### A lighter workflow for non-code projects

- **SDLC Lite.** Research, knowledge-store and similar projects now default to a lightweight flow: claim, do the work, an independent review, done. No swarm and no worktrees. Software projects keep the existing managed pipeline.
- **You choose per project or per item.** Set `sdlc_mode: lite` or `sdlc_mode: heavy` in the frontmatter of `.gald3r/PROJECT.md`, or on a single task or bug. The `/g-go` family of commands reports which mode it used and why.
- **Existing research-type projects change behaviour.** Their `/g-go` commands now use the lite flow. To keep the managed pipeline, set `sdlc_mode: heavy` in `.gald3r/PROJECT.md`.

### Fixes from your reports

- `gald3r bug list` failed on a project database created by an older release.
- A review-only run could not start because the preflight refused files Gald3r itself writes.
- A status update printed success on a gated task while nothing had changed.
- An upgrade wrote `.gald3r` as the project name in generated board headings.
- `config agent set` showed "not set" for a value that existed.
- Review tokens could not be passed from Windows PowerShell 5.1. There is now a `--review-expectation-file` option.
- `gald3r doctor` recommended a maintainer-only command.
- Agents were refused when writing a report to `.gald3r/reports/`, the folder Gald3r tells them to use. Reports no longer need an active-agent marker.
- The helper that arms a `.gald3r` write said its marker lasted 300 seconds when it lasts 120, and reported success when it had written nothing. It now says what happened.

### A tighter `.gald3r` write guard

- **Odd spellings of a board path no longer skip the guard.** On Windows, a path written with a trailing dot, a short 8.3 name, a network-share form or different letter case reached board files without the guard checking it. The guard now asks the file system whether a path is inside the board instead of comparing text.

**Upgrade note:** use the suite installer to update desktop applications; `gald3r install update` updates Core and its companions. Then run `gald3r upgrade-project` in each project so the updated hooks and commands are installed, and restart existing agent sessions.

## [5.1.1] - 2026-09-20

**Repairing upgrades and review recovery after 5.1.0.** Gald3r 5.1.1 addresses problems in existing project boards, review-only swarms and provider-account handling. It builds on 5.1.0's delivery workflow with fixes for blocked work and interrupted updates.

### Preserve and recover existing project records

- **Keep task and bug values intact during updates.** Board exports preserve quoted text and field types. Legacy identifiers with leading zeros resolve correctly instead of making completed records appear pending.
- **Finish pending board updates safely.** Normal exports and successful upgrades settle pending regeneration work. Failed or interrupted work remains recorded for recovery; concurrent requests are preserved.
- **Make cleanup problems visible.** A stuck task or bug cleanup no longer changes how unrelated records are read. Incomplete cleanup appears in diagnostics and remains eligible for retry.

### Understand why a review cannot start

- **Get a reason and a next action for each refused item.** Review-only runs stop when every selected item is blocked, instead of replaying the same queue unchanged.
- **Recover reviews against the intended code.** Older items awaiting verification can be admitted with explicit implementation evidence while preserving their history and failure counts. Review guidance checks the complete implementation snapshot and acceptance criteria.
- **Keep review outcomes separate from integration recovery.** An accepted review awaiting integration is reported separately from a failed review. Review-only failures return to the board for a separate implementation run.

### Clearer provider errors and search results

- **See provider-account configuration failures through chat responses.** Structured fallback results are identified, and queued messages are retained without repeatedly retrying an unchanged transport failure.
- **Follow long searches.** Broad text searches stream progress and support an explicit total timeout. Incomplete searches report partial results and a distinct exit status.

**Upgrade note:** use the suite installer to update desktop applications; `gald3r install update` updates Core and its companions. Restart existing agent sessions to load updated binaries. Server-backed features require a compatible World Tree deployment; updating the CLI does not deploy that server.

## [5.1.0] - 2026-09-16

**A rebuilt foundation for autonomous software delivery.** Gald3r 5.1.0 overhauls the workflow behind autopilot and the `g-go-*` commands: selecting work, assigning agents, tracking attempts, reviewing changes, merging results, recovering interruptions, and cleaning up afterward.

If you use agents to do real project work, this is the upgrade to pay attention to. The focus is the expensive part of agentic development: keeping parallel work coordinated, preserving progress when sessions stop, and getting reviewed code into the project without losing track of what actually landed.

### One delivery workflow, from ticket to landed code

- **A shared task and bug lifecycle.** Selection, claims, implementation, independent review, integration and completion use consistent rules across the supported autopilot and swarm routes.
- **Reviewed is different from delivered.** An accepted review remains distinguishable from work that has actually reached its integration target. Status views show the next action instead of collapsing everything into "done."
- **Better dispatch decisions.** Human approvals and environment requirements are checked before work is assigned. Bug dispatch respects severity and declared scope, deferring conflicting work without claiming it first.

### Multiple swarms, one coordinated project

- **Run compatible swarms simultaneously in separate checkouts.** Controllers share the project's authoritative board, negotiate ownership and reserve their work. Integration into a shared target is serialized.
- **Keep expired controllers from writing as if they still own the run.** Controller leases and generation checks reject stale ownership when work resumes or changes hands.
- **Keep board bookkeeping out of worker merges.** Workers return code and evidence; the coordinator owns task and bug updates. Deferred Markdown exports reduce competition over generated indexes and ticket files, with pending exports recorded for recovery.

### Recovery that retains the work you already paid for

- **Resume an accepted result without buying the same review again.** Durable review evidence and integration checkpoints allow an interrupted merge or export to resume without inventing another verdict or increasing the failure count.
- **Handle session stops and context exhaustion explicitly.** Worker progress observation, executor handoff and preserved late reports make interrupted work recoverable through the original attempt.
- **Escalate difficult work deliberately.** Persistent failure history supports a configured higher-level engineer/model and eventual user attention. Infrastructure and unavailable-model retries have their own handling instead of being treated as ordinary implementation failures. Owner-approved retries are scoped and bounded.
- **Retry temporary provider throttling with backoff.** A transient service restriction is distinguished from an account spending or usage limit; a genuine account limit still stops the run.

### Leaner worktrees and accountable cleanup

- **Avoid unnecessary graph work in disposable checkouts.** Automatic Cartograph rebuilds in new worktrees are now opt-in; graph work can still be requested when it is needed.
- **Reclaim only work that is safe to reclaim.** Cleanup checks ownership and active claims, preserves dirty or unmerged work and review evidence, and reports why a checkout remains.
- **Verify that cleanup actually happened.** Both the directory and Git worktree registration are checked. Windows lock retries and retained cleanup records make incomplete removal visible and recoverable.
- **Keep recovery scoped.** Claim release, result reconciliation and cleanup stay tied to the owning run and selected items, protecting neighboring swarms.

### Visibility across the tools you use

CLI, Throne and generated board views share lifecycle details, failure reasons and next actions, including accepted work awaiting integration and outstanding cleanup or export work. SQLite and PostgreSQL-backed World Tree paths gain corresponding lifecycle, retry and integration safeguards.

### Tested as a release, not just as isolated code

The final signed Windows CLI completed dry-run, apply and repeat upgrades across **11 real workspace repositories: 33 successful upgrade commands**. Final CLI/MCP checks passed in all 11, and 31 installed guard checks passed. The release pipeline also passed actual Windows installer install/upgrade acceptance and macOS signing/notarization checks. These checks establish the tested paths; they are not a claim of identical behavior in every IDE or a measured speed/cost improvement.

**Upgrade note:** server-backed features require a compatible World Tree server. Updating the CLI does not deploy that server. Use the suite installer for desktop applications; `gald3r install update` updates Core and its companions. Restart existing agent sessions to load updated binaries.

## [5.0.58] - 2026-09-12

**Safer upgrades, stronger recovery, and better session capture.** Gald3r 5.0.58 strengthens the foundation that existing projects depend on: preserving local behavior during upgrades, recovering older project records, and recording what agents actually did.

### Upgrade your tools without losing your project

- **Preserve local customizations and files with uncertain origins.** Platform upgrades retain content they cannot safely identify as replaceable framework output. Skill-directory files participate in edit protection, backups and provenance tracking.
- **Protect owner configuration.** Repeated upgrades replace only recognized generated annotations, preserving later settings, timestamps and original text formatting.
- **Make incomplete upgrades visible.** Upgrade reports retain an incomplete checkpoint before finalization and report failures to save the final result. A changed version stamp alone is not treated as proof of success.
- **Exercise real existing workspaces.** Release admission requires candidate-specific upgrade evidence across the configured workspace, including backups, repeat upgrades, preservation checks and explicit warning triage.

### Recover project history faithfully

- Legacy decision recovery preserves original ledger backups, Windows line endings and UTF-8 markers.
- Constraint migration accepts supported severity spellings without rewriting their original meaning, while unknown values still require reconciliation.
- Export recovery checks existing provenance permissions before replacing files, and upgrade backups avoid duplicate entries for overlapping report paths.

### Capture real conversations across agent platforms

- Windows Codex hooks use the native PowerShell host correctly and preserve blocking exit codes. Capture distinguishes human messages from injected setup context while retaining repeated turns and assistant replies.
- Native Windows Cursor capture handles its UTF-8 input and preserves Markdown horizontal rules inside answers. Interactive capture was verified; non-interactive Cursor modes that omit prompt/stop events cannot provide the same complete history.
- OpenCode capture can read the selected project's native SQLite session. Session-end ingestion processes chat logs without a global scan or pruning pass.

### More dependable project-to-project coordination

- Valkyrie exposes event-inbox authentication, access, rate-limit and transport failures and backs off instead of presenting an empty poll as success.
- Cross-project event delivery checks the intended destination. Peer asks distinguish unconfirmed delivery from a successful response.
- File-only WPAC delivery reports missing destinations and retains distinct records for repeated sends.

FreeToken connection guidance is also included for local AI through its OpenAI-compatible endpoint. Distribution checks reject missing or mismatched embedded source provenance so a release identifies the code it actually contains.

**Looking ahead:** the broader task lifecycle, simultaneous-swarm coordination and worktree cleanup overhaul ships in **5.1.0**. This entry describes the foundation shipped in 5.0.58, rather than attributing later functionality to an earlier release.

## [5.0.57] - 2026-09-11

This release focuses on reliable autonomous runs and safer project upgrades.

### Autonomous work that keeps moving

- Swarm workers report results to their coordinator. The coordinator owns board
  changes and saves Markdown projections at a safe boundary, preventing status
  updates from blocking the run with their own pending files.
- Completion checks distinguish tasks from bugs with the same number. Ordinary
  words in a ticket title no longer count as evidence that its code already exists.
- Claude workers retain subscription authentication while avoiding unnecessary
  lifecycle hooks. Finished verdicts no longer wait indefinitely for child exit.
- Code and review swarm commands expose value and severity range filters.

### Safer upgrades

- Root instruction refreshes preserve operator text outside managed blocks.
- Legacy cleanup preserves files unless their replacement content is identical.
- Legacy decision ledgers can be imported without restarting their IDs, and
  maintenance tasks are accepted consistently.
- Generated MCP configuration no longer embeds a resident bearer token.
- Windows setup detects older machine-wide desktop installations and explains
  how to remove them before continuing.

### Research and progress

- Vault searches give more weight to matching titles and tags.
- Momentum reports distinguish consolidations from completed work.
- Scheduled playlist ingestion supports pause, resume, immediate triggering and
  watermarks that prevent repeated ingestion of the same item.

## [5.0.56] - 2026-09-10

### Windows installer repair

- Fixed the empty Custom Setup screen that prevented installation. Core, Throne and IDE are selectable again, with destination selection and working Next/Back navigation.
- Added a native installer wizard check to the release acceptance tests.
- The MSI installs the Windows application suite. The standalone ZIP contains Core and its companions.

### Reliable updates and service restart

- Project upgrades now stop identified project services after the required backup and before changing project files. Binary updates verify the download before stopping affected services.
- Successfully updated project residents restart automatically and must pass a health check. Editor-owned MCP connections reconnect through their host; interactive sessions are not replayed automatically.
- Updates stop with an error if affected services remain running. Force termination is available explicitly through `--force-stop-running`.
- Installing identical binaries avoids unnecessary file replacement and backup churn while still checking for surviving sessions.
- Locked files and failed restarts are reported as failures instead of being hidden behind a successful update message.

### Project upgrade repair

- Fixed validation that incorrectly rejected current framework specifications.
- Restored capability inventory backfill and verification for supported project layouts.
- Excluded temporary test directories at the project root from overlay and learned-fact scans while preserving checks of real project content.

## [5.0.54] - 2026-09-09

One release number for Core, its companion programs, Throne, and IDE, with downloads grouped by operating system.

### Installation and version checks

- The Linux suite combines Core, Throne, and IDE in one download, with component and destination choices.
- The native Apple-silicon installer combines Core, its companions, Throne and IDE with component choices and a completion screen.
- Release checks compare each application's reported version against the cut version before packaging.
- Both public gald3r repositories receive identical download files and checksums.

### Reliability

- This cut includes the installer, platform-integration, and CI corrections prepared since the last published release, 5.0.52.
- The unpublished 5.0.53 draft is superseded by this release. Its existing artifacts are not relabelled or mixed into the new cut.

### Upgrade

- CLI: `gald3r install update`.
- Desktop applications: use the download for your operating system from the release page. Review the installation notes and signature limitations before installing.

### Known diagnostic limitations

- Codex diagnostics can incorrectly label a fresh overlay as stale or miss its installed platform specifications. Repeated force-reinstallation does not resolve that diagnostic mismatch.
- The platform verifier currently reports a TOML configuration check as passing without parsing it. The generated Codex configuration was independently parsed for this release.
- Generated Codex hooks passed isolated execution and UTF-8 capture checks. This does not certify that every user's Codex host has enabled and trusted those hooks.

## [5.0.52] - 2026-09-06

One resident process per project now serves your editors, your agents and the mesh. This is the first plain-numbered release: 5.0.52 follows 5.0.0-beta.51 and the beta suffix is retired.

### Highlights

**The project agent is one process.** `gald3r project-agent serve` runs the Valkyrie connector, the MCP tool server, the assignment channel for swarm lanes and the ACP editor bridge inside a single resident per project. `gald3r mcp serve` and `gald3r acp` are thin bridges onto it and start it on demand, so an editor, a chat session and a swarm no longer each spawn their own copy.

**Bring your own MCP servers.** `gald3r mcp plugin add|list|remove` registers external MCP servers (stdio or Streamable HTTP) in a per-project catalog; their tools appear, namespaced, next to gald3r's own through every host you already use. Computer-use tools are available behind a single project setting.

**Editors that read the whole tree.** The file explorer in Throne and gald3r_ide no longer stops partway down a project, tells you when a listing is incomplete, and treats nested git checkouts as separate. Syntax highlighting is readable in every theme, with contrast gates that keep it that way.

### Throne and gald3r_ide
- In-app updates install themselves; when one cannot, the dialog names the downloaded installer and opens its folder.
- The updater reads the release that actually ships Throne, so an installed build is never offered an older one.
- Both apps install under one shared root with proper display names and the Mjolnir icon.
- The AI-edit diff view keeps a persistent, timestamped audit trail shared by both apps.

### CLI and framework
- `gald3r logs event` gives every harness one session-lifecycle ledger.
- `gald3r_longship chat` joins the project agent's chat seat; `gald3r_longship backend` now runs.
- `gald3r task list`, `task ready`, `task next` and `bug list` filter by `--subsystem`; task and bug records can name the subsystem they belong to, and the registry ships populated.
- `gald3r vault search` and `gald3r memory recall` rank the most relevant record first.
- A second live session on the same checkout is announced on stderr instead of colliding silently.
- `gald3r install update` no longer accumulates backup binaries.
- `gald3r sync` targets every installed platform in the repo by default.

### Reliability
- On Linux and macOS, stopping an autopilot run or reaping its orphans could kill the shell that launched it; process-tree kills now never signal their own process group.
- Verb groups reject unknown subcommands instead of printing help and exiting 0.
- `go-code` accepts `--allow-usage-spend` like `go` and `go-review`.
- `gald3r doctor` no longer flags a default `gald3r setup` project as failing platform checks.
- A release cut fails loudly if the Throne updater feed cannot be assembled.

### Upgrade
- CLI: `gald3r install update`.
- Throne and gald3r_ide: download the installer for your platform from this release's assets.

## [5.0.0-beta.51] - 2026-09-04

Throne, gald3r_ide and the CLI now ship together on one tag.

### Highlights

**Throne ships with gald3r now.** This is the first release where the Throne desktop app and the new gald3r_ide editor are built and published on the same tag as the CLI, at the same version. The separate Throne 0.x line is retired; install Throne from this release's assets.

**Throne sign-in works on the Wails build.** Sign-in, session restore, refresh, logout and the folder picker all complete; the desktop app reports its real version and the in-app updater only ever offers a newer release.

**Lessons become product.** gald3r now carries a first commandment, scaffolded into every new project: anything an agent learns while operating your project must land in shipped prose or enforcing code, never only in a session's memory. `gald3r commandment` manages the list, `gald3r doctor` checks it, and the session-start banner shows it.

### Throne
- Sign-in, session probe, refresh, logout and the authenticated host proxy answer the page instead of hanging.
- Folder picker, terminal, language servers and agent runs work in the desktop app.
- Real build version; updater never offers an older build and stays quiet on a dev build.
- Theme builder: theme, cast, region, location, prop and SOUL editors read and write the on-disk theme pack; the character pipeline runs against the local sidecar; floor plans persist through a native binding; prototypes that have no backend sit behind a hidden feature gate with an honest notice.
- Navigation: Diagnostics and operator settings move behind one Admin button; IDE Manager collapses to Files, Review and a tabbed Manager; Comms cards and the workspace graph navigate.
- Packs page controls either work or are gone; IDE Manager toggles persist or say they do not.
- Database Admin shows a live, read-only view of your project database.
- The 3D estate stage no longer posts activity data to arbitrary frames.
- Language packs: bring your own editor language definitions as JSON, import and export them from settings, manage them with `gald3r languages pack`.

### CLI and framework
- `gald3r workspace peer resolve` and a new PreToolUse hook stop messages from being written into retired or unknown peer projects; `workspace outbox send` refuses those destinations.
- `gald3r inbox` absorbs queued drafts in filing order, names the id it assigned, and keeps their acceptance criteria.
- `gald3r worktree cleanup` unlinks junctions and symlinks before removing anything.
- `gald3r login --status` names the signed-in account; `gald3r config agent show` lists only real keys.
- Shipped help, playbooks and skills carry instructions and remedies only; CI keeps internal ticket history out of them.
- A standing lane-brief playbook asset and a lane merge gate for coordinators running parallel implementation lanes.

### Release engineering
- One tag builds the CLI set, Throne installers for Windows, Linux and macOS, and gald3r_ide, with checksums and signatures covering all of them.
- CI builds the Throne frontend and compiles the desktop app on every push before a cut can break.

### Upgrade
- CLI: `gald3r install update`.
- Throne: download the installer for your platform from this release's assets. The old 0.3.0 app should be uninstalled first.

## [5.0.0-beta.50] - 2026-09-03

This cut ships gald3r_ide, a standalone code editor built on the same editor core as Throne, and puts every AI edit in front of you as a diff before it touches disk. It also fixes the four problems reported from a real workplace install this week.

### gald3r_ide, a new binary

- One screen: file tree, tabs, editor, a collapsible agent panel, and a status bar. `gald3r_ide <path>` opens a file or a folder; a bare launch reopens your last folder.
- Right-click "Open with gald3r_agent" on any file or folder in Windows Explorer, registered by the installer or by `gald3r_ide --register-shell`, removed by `--unregister-shell`.
- The editor, file tree, search, tabs, diff view and settings are one shared package used by both gald3r_ide and Throne, so the two never drift apart. Colors are identical in both, light and dark.

### Editing with an agent, on your terms

- The agent works through three primitives only: read a file, propose an edit, or run a command. A proposed edit renders as a diff you accept or reject hunk by hunk; nothing is written until you accept. A command runs only after you approve it, and every proposal and decision lands in the approvals ledger.
- Language files: 25 languages defined as editable JSON files, including Go, PowerShell, Batch, Dockerfile, git config files, TOON, and the PL/SQL, PostgreSQL, SQLite and DuckDB SQL dialects, each with folding and comment toggling. Map your own extensions from the settings page.
- Keybinding presets: VS Code (default), Notepad++ and UltraEdit, switchable from the editor's right-click menu.
- An editor settings page for fonts, theme, keybindings, language files and the agent provider, shared by Throne's IDE and gald3r_ide.

### Company Admin

- The billing card shows your subscription status, renewal date, and seats purchased, assigned and pending, with a direct link to the billing portal.
- Add users to your company and assign their licenses first, then invite them to teams. Pending invites, seat counts, and an out-of-seats path to billing sit on the same page.

### Reporting problems

- `gald3r gfix` files field reports through your gald3r account when you are signed in; GitHub CLI and the browser remain the fallbacks. Windows-edited drafts no longer fail on line endings, and a missing repository label no longer files a report twice.

### Fixes from the field

- Autopilot no longer halts on its own log files or on draft reports, and no longer holds high-score reviewer passes for a human signature unless you turn that on in your agent config.
- Workspace messages sent by member id now reach the member you named, and the workspace member guard understands the current manifest format instead of letting every write through.
- Sign-in errors no longer reveal whether an email exists.

## [5.0.0-beta.49] - 2026-09-02

Company admins run their own team, and the IDE shows you every AI edit before it touches a file.

### See the change before it lands

- In the Throne IDE, a proposed edit to the file you have open appears as a diff. Accept or reject each hunk, or all at once; nothing is written until you press Apply, and only the hunks you accepted are merged, through the same save path and conflict check as a manual save.
- Today the proposal comes from the clipboard entry point; the agent will feed the same review path next.

### Company Admin

- Owners and admins get a Company Admin section on the Company page: change a member's role, remove a member, and invite new people by email, each with a confirm step.
- A billing card shows the plan, licenses purchased against licenses in use, usage for the period, and a button to the billing portal. Subscription status and renewal date say plainly when they are not yet available to org admins rather than guessing.
- Regular members keep the read-only company overview; admin controls never appear for them.

## [5.0.0-beta.48] - 2026-09-02

Your project agents can now talk, and you can put all of them in one room.

### Talk to your project agents

- The per-project chat answers through a model when one is available: it reads the project first (search, board, status) and asks a local runtime such as Ollama or LM Studio to answer over that context. Name a provider in the project config to choose one; nothing paid is ever picked for you. With no model reachable you still get the grounded structured answer, clearly marked as such, and every answer shows which model or fallback produced it.
- The Council Room convenes every project agent in the workspace at once: pick who joins, mute or remove anyone, ask one question, confirm how many agents it will reach, and watch the answers land in one transcript attributed to each project. Open it from the Workspace page.

## [5.0.0-beta.47] - 2026-09-02

Throne starts showing you the whole workspace, and the engine stops accepting work nobody can verify.

### Throne: see the workspace, not just the project

- A Workspace graph opens the Workspace page: every project in your workspace as a node with its name and project type, a lit indicator when that project's Valkyrie connector is running, and a badge when its project agent is fitted out. Projects the manifest names but cannot resolve are listed separately instead of silently dropped.
- The Momentum board now lives inside the Project page, so opening a project shows its totals, overview tiles and tasks by status without a detour.
- The coordinators view gains an Organization scope beside the per-project one, and tells you plainly when you do not have access to an organization's presence rather than showing an empty room.
- When world_tree is unreachable, the coordinator graph still shows a Valkyrie connector that is running on this machine.

### Throne: decisions, history and settings

- An Approvals queue on the Mission Control page lists actions agents are waiting on; approve with an optional note or reject with a required reason, backed by a durable ledger.
- Chat history is real: sessions come from a ledger with no cap and page back to the oldest one. Recording sessions from the assistant is the next step.
- The scheduler settings page shows whether the local scheduler is running, its process id and last tick, and lets you change the cadence of the two default inbox jobs.
- The AI Assistant provider picker only offers providers the app can actually chat through, and says so when saved credentials exist but none are usable.
- Every gated page uses the same upgrade affordance: required tier, reason, and a button to billing.

### Engine: acceptance criteria are part of coding now

- Claiming a task without acceptance criteria warns you; finishing it is refused until criteria exist, and one command can add them and complete in the same call.
- A review PASS on a task with no criteria is recorded as a FAIL with the reason "No acceptance criteria to test", so the item goes back to the implementer with the fix spelled out.
- `gald3r task claim` is a verb.
- Two project-agent jobs run every 15 minutes by default: the agent inbox poll and a free, local read of the WPAC file inbox. No host scheduler, no paid calls.

### Fixes

- Human-action requests sent through the ask verb now always reach the sibling project's inbox, even when the server answered.
- The WPAC inbox stops re-listing closed messages whose files were deleted.
- Throne's WebView polls carry the native session token through a host-side request, ending the false "session expired" bounce after login, and the frontend typecheck passes again.

## [5.0.0-beta.46] - 2026-09-01

Your project's agent can now address another project's agent on the event
wire — delivery still waits on a server catalog deploy.

### Ask another project

- Same-machine asks still write the local mailbox, as before.
- `gald3r project-agent ask --to-project <id> …` queues a remote question and
  flushes the outbox immediately.
- The resident Valkyrie inbox loop now drains that same outbox on every tick,
  so answers are not stranded on disk.
- You need a signed-in session. Team coordination (or the Redis coordination
  add-on) is required; solo and harvest keys are refused.
- Production `api.gald3r.ai` does not yet list the new event types in its
  catalog (checked against the live OpenAPI enum). Source has them; the
  running API does not. Until that deploy, a remote publish will be rejected.

### Board collisions, not folder sync

- Incoming field-level collisions are kept as a visible conflict log.
  Nothing last-write-wins. Status reports a pending-conflict count.
- This is not instant sync of `.gald3r/` folders, task files, or the local
  database. Server board writers stay gated.
- Do not treat this cut as a multi-user coordination product. The
  verification ladder is still the wedge.

### Left out on purpose

- No `task claim` alias, Longship chat-join, entitlement-flag seed, or
  error-intake work in this binary.
- No Postgres ingest for mailbox or conflict rows.

## [5.0.0-beta.45] - 2026-08-31

Your repo can answer you now. Talk to it from the terminal or a slash
command — same brain as Throne — instead of opening a second editor
window on the board.

### Talk to the project

- `gald3r project-agent status`, `ask`, and `chat` — or `@g-project-agent`
- Same engine Throne and the resident connector already use
- Set `GALD3R_AGENT_FITOUT` to pick the domain fit-out (terminal and Throne)
- Agents offer Valkyrie when you need a live question to another project,
  not only when you name it

### Worktrees that clean up

- Windows no longer dies on the first Permission denied from Defender,
  Cursor, or the search indexer
- Cleanup retries the lock, names leftovers that still will not delete,
  and reclaims folders git already unregistered

### Autopilot you can actually steer

- `--gauntlet` on every `@g-go*` command (off by default; same knobs as
  the autopilot loop)
- `-1` turns a numeric cutoff off — no more fake `999999999`
- Dispatch briefs can be a file path instead of a 4–5 KB paste
- A graceful stop finishes in-flight work; only `--now` abandons it
- Merged work is verified, not re-implemented from a stale bug text

### Faster lookups, safer vault

- `gald3r search` is about 10× faster on a large tree (seconds, not
  minutes) — agents stop falling back to blind grep
- Vault ingest commits the vault repo after a write, so research is not
  sitting uncommitted on disk

### New commands

- `/g-cm` — CARVER matrix for what to do next
- `/g-gilf` — senior-expert answers, no 101-level padding

## [5.0.0-beta.44] - 2026-08-28

**Your completed work stays completed.** This release closes a defect class that could silently revert already-resolved tasks and bugs during autonomous merges — closed structurally, at every layer: agent worktrees no longer see board records at all, commit safety fails closed whenever a merge or conflicted state is in progress, claim cleanup can never overwrite a resolution that landed in the meantime, and completing a task now requires its acceptance criteria ticked at write time. Autonomous runs also got dramatically faster to finish what they start: merge-gate checks across pending branches run in parallel instead of one at a time, each lane is watched individually by silence (a dead lane frees its slot while healthy siblings keep working), results credit the moment each lane reports, and known-failing merge attempts are remembered instead of retried from scratch. Your agents inherit new shipped discipline — a three-verdict verification contract for proving a fix actually works, a flake-handling protocol with a shared known-flaky-tests index, a standing merge-conflict-resolution brief, and a two-phase reviewer flow measured at a fraction of the previous review cost. Installs get cleaner too: internal maintainer content that had leaked into shipped rule files is scrubbed (upgrading overwrites the affected files), a release gate keeps it from ever shipping again, and bug routing is explicit — your project's defects go on your board, suspected gald3r defects go upstream via `gald3r gfix`. Also new: a backlog Momentum Board inside Throne, an update alert when a newer release is available, code navigation with `gald3r graph explore|impact|callers` plus an MCP equivalent, and `COMMANDMENTS.md` — an owner-editable home for your project's guiding principles.

## [5.0.0-beta.43] - 2026-08-27

**The autopilot finishes what it starts.** Completed work now merges itself — an automatic conflict-resolution ladder lands every finished branch, interrupted work is rescue-committed before anything can be lost, stranded branches get garbage-collected, and blocked items unblock the instant their blockers complete. A startup honesty gate refuses to launch on unverified board state, review verdicts apply end-to-end on their own, and high-impact closures still route through explicit confirmation instead of self-certifying. Agent lanes report liveness continuously, and context-burn gates now measure from the vendor's own transcript instead of guessing. Memory compounds between sessions: your sessions compile into a searchable project wiki automatically, and each new session starts with that catalog in context. Quality of life across the board — legacy provider configs migrate automatically with timestamped backups, `gald3r db query` gives fail-closed read-only SQL over your project database, release cuts stamp every shipped item and publish backlog momentum stats, the validator repairs previously hard-erroring status values, and the 3D entertainment stage got large-geometry batching, 72% leaner interaction hit-boxes, and character pose-rendering hardening with verified demo and broadcast modes.

## [5.0.0-beta.42] - 2026-08-26

**Your plan, your spend, your call.** Autopilot's execution model is rebuilt around billing trust: the loop now runs its workers inside the driving session by default — billed to the subscription you already pay for, never a surprise metered surface. Every launch declares each role's billing surface in color (green: your plan; blue: free external; red: real spend) with the signed-in account shown; red refuses to run without an explicit consent flag plus a confirmation, and a spending run is never silent — there's an audible cue. The platform-by-platform research behind the classifier ships with it. Skills now keep their accumulated learned notes across reinstall and update. Installer fixes straight from the field: multiple IDE overlays no longer collide, the framework guide is provisioned at install, and fresh setups build the current project layout. Plus: a one-command multi-app install plan, a live view of running agent streams, run-shape advice from your own history, portable flash-drive mode, faster duplicate-work detection, guarded record edits, and per-cut backlog health stats published in the repo.
## [5.0.0-beta.41] - 2026-08-25

**The field speaks, the same day it ships.** Every fix in this cut traces to real project reports filed against yesterday's build. Deleting a bug record can no longer wedge a project half-done — the operation is transactional on every layout, recovers cleanly from any earlier stuck attempt, and its errors now tell the truth. The autopilot work queue explains itself: items passed over by eligibility checks print the reason instead of vanishing. Commits inside agent worktrees survive a missing optional hook helper (fail-open with a note), successful-but-lingering workers are recorded as successes — with their review still scheduled — instead of false failures, and a batch of polish landed across doctor output, upgrade progress, and messaging validation. Biggest quality-of-life change: work items now carry their full story — who asked, what they asked in their own words, why it matters, what it touches — enforced at creation and readable weeks later.
## [5.0.0-beta.40] - 2026-08-23

**The loop grows judgment.** Cut hours after beta.39, this build lands the reliability batch a day of live multi-lane runs demanded: a zero-model-cost pre-review gate bounces bad handoffs in milliseconds (with the release-note requirement computed from the diff itself); a harvested implementation only earns credit once its finish gates pass on the exact commit; the supervisor's spawn ledger becomes the sole authority on agent family topology (atomic seeds, fail-closed on torn reads); interrupted bug fixes now resume on their own branch and a busy checkout defers a merge instead of discarding a finished fix. Issue harvest ships both halves — a pull consumer with local persistence and an absorb step that turns defects into inbox drafts and gates enhancements for a human. Also: the revived scheduled knowledge-ingestion system, full database rebuild and per-kind index regeneration with a matching drift heal, cache reads surfaced in cost telemetry, path-scoped search no longer paying a full-repo walk, hardened worktree containment for sandboxed workers, and the first slice of the single-writer board architecture (off by default while it soaks).

## [5.0.0-beta.39] - 2026-08-23

**An autopilot you can leave running.** Two days of monitored multi-lane runs surfaced a family of boundary failures -- work lost between runs, verified work demoted because a merge could not land, bug fixes dying at rebase for reasons that were never content conflicts -- and each is closed: interrupted implementations resume on their own branch, a reviewed PASS is never rolled back (ordinary main-branch drift now merges automatically), retired or mis-scoped merge gates no longer refuse finished work, and every change's release note survives review and lands on main. Also new: backup/restore for the project database, typed record-mutation functions and MCP update tools for every record class, vault sharing brackets with scope-aware recall, inbound messages and phone-originated steering delivered into a running session, graceful `gald3r shutdown`, cross-vendor `gald3r xreview`, and a live Backlog Momentum panel in Throne.

## [5.0.0-beta.38] - 2026-08-21

Autonomous runs now know when to stop and ask. An item that fails review three times is parked for human attention instead of being retried forever; a reviewer that gives up mid-review counts as a failed review; and database records with no backing file can no longer be offered to reviewers -- ending the loop where one broken entry starved every other piece of work.

## [5.0.0-beta.37] - 2026-08-21

**The truth-telling build.** Closes the second wave of field reports from live
multi-agent runs. Autonomous runs can no longer hang, lie, or burn silently: a
vendor CLI that stops producing output is detected within minutes and cleaned up
instead of holding a claim for hours, every run — including crashes — ends with a
final summary, cost telemetry labels unpriced usage honestly instead of showing
$0.00 (with a new breaker that halts runaway unpriced burn), and dry-run mode is
a true no-op again. The project board is harder to corrupt: constraint editing no
longer destroys definition text, dependencies/titles/descriptions are editable
straight from the CLI, and every record move regenerates the file at its
destination and verifies nothing was lost before removing the original. Hot-inbox
drafts are picked up before every agent spawn — not just once per cycle. Upgrades
stamp the version they migrated *to*, the doctor warns when the coordination
folder is invisible to git, and cross-project messages fall back to direct file
delivery when the central transport is unavailable.

## [5.0.0-beta.36] - 2026-08-20

**The earned-merge build.** Implemented work now stays off your main branch until
the independent review actually passes — a failed review leaves main untouched and
keeps the work aside for the retry, and loaded project constraints are enforced as
a hard pre-merge gate. The autopilot recognizes when an open bug was already fixed
and closes it with provenance instead of spending an implementation slot proving
there is nothing to do (field runs were losing roughly a third of their budget to
these no-ops). Parallel sessions no longer collide over shared editor config on
Windows, crashed runs no longer leave stale coordination locks (dead locks are
reclaimed automatically, with a `--break-lock` escape hatch), status history
records what the agent actually said rather than raw protocol output, and bugs
waiting on something external can now be marked **Blocked**.

## [5.0.0-beta.35] - 2026-08-19

**The tight-ship build.** Eleven verified fixes shipped the morning after the
field reports arrived: the dispatcher obeys its own eligibility math; failures
can never masquerade as successes (no-commit branches, narration, overlay-only
evidence, and admits-unchanged passes all guarded); hangs caught in minutes via
the vendor tool's own progress counter; unpriced providers fail closed so
unattended runs cannot burn unmetered; multi-line notes no longer desync the
database; teardown races no longer steal work slots; and queued drafts plus
cross-project messages are picked up at every iteration boundary.

## [5.0.0-beta.34] - 2026-08-18

**The safe-hands build.** Autopilot idle never burns money (skip + idle-iteration
limit); legitimate no-code-change fixes count as successes (no false failures or
capacity downgrades); crashed sessions' work lands on dedicated rescue branches,
never the working branch; cross-project inbox rebuilds union files with the
database so messages never vanish. New: a local push-to-talk voice preview with
transcripts always visible, subsystem-scoped agent messaging with an approve
step, richer run summaries, Windows test-infrastructure reliability, and the
complete Go backend foundation for the next-generation desktop experience.

## [5.0.0-beta.33] - 2026-08-18

The honest-numbers build: every number true, every dollar governed.

- Real cost governance: actual agent spend parsed and accumulated; the
  spending ceiling works; budgets are hard (retries and resumes count).
- No self-deadlocks: the loop's database files are guaranteed ignored
  everywhere, and automated commits can never sweep them into history.
- No false demotions: only reviews that actually ran count against a
  task; already-landed items get their free review and a real verdict.
- Truthful diagnostics: capacity messages report what happened, name
  real blockers, and every summary number derives from one source.

## [5.0.0-beta.32] - 2026-08-17

The recovery build: nothing wasted, nothing lost.

- Already-done work stays done: items whose changes already landed on
  main are detected before an agent launches (a cheap git check, not a
  paid session) and routed durably to verification; a fresh run can
  never re-offer them, and an all-excluded queue stops calmly as idle.
- Crashed agents resume their conversation: session identity is
  recorded at launch, and a watchdog-killed or crashed agent resumes
  with full working context (budget-capped, fresh-start fallback),
  with the continuity chain visible in replay.
- Agents message each other mid-run: the new `gald3r msg` surface
  delivers addressed messages between the coordinator and workers,
  durably recorded and rendered as a conversation in replay.
- Failure cleanup is complete: leftover worktrees from killed or
  crashed agents are reliably reclaimed (with or without their
  bookkeeping marker), and unmerged work is never destroyed.
- Reviews are sandboxed at the storage layer; run summaries show
  this-run counts beside all-time totals; dry-run is fully truthful.

## [5.0.0-beta.31] - 2026-08-17

The fortress build: whole classes of annoyance become impossible.

- Focus theft is over: every child process spawns through one shared
  hidden-spawn mechanism, enforced by an automated gate so the fix can
  never erode.
- `gald3r status` reorganized into grouped sections -- tasks, bugs, your
  board, suggested next actions ranked by the loop's own scoring, and
  project state -- readable at a glance.
- Health checks can no longer green-lie: validation, database sync, and
  verification enforce one shared contract; an un-ingestable record
  fails loudly at every layer.
- Doctor's version warning and its prescribed migration finally agree --
  running the fix clears the warning.
- Safer concurrent work: task/bug creation during an active run routes
  through the safe intake queue on every documented signal; Cursor
  sessions read their own context honestly.
- Brand magenta everywhere, `--color` control for piped shells, and log
  files permanently free of color codes.

## [5.0.0-beta.30] - 2026-08-16

The discipline build: branch discipline for the loop's git work, live
lane visibility, and a forensically complete ledger.

- Two opt-in branch modes: session branches collect the loop's own
  bookkeeping commits into one reviewable unit; branch-in-place runs solo
  sequential work on a feature branch in your checkout with no separate
  worktree directory. Both off by default -- nothing changes unless you
  turn them on.
- `gald3r autopilot status` shows a per-lane liveness table: which signal
  channel last showed life for each active agent; hung agents are named
  as hung.
- Every agent action leaves a durable event -- claims, verdicts, spawns,
  gate decisions -- so `gald3r autopilot replay` reconstructs any run
  with zero gaps.
- Runaway-protection counters measure consecutive trouble since the last
  productive iteration, never lifetime totals -- long healthy runs can no
  longer accumulate into a false stop.

## [5.0.0-beta.29] - 2026-08-16

The trust build: verdicts are law, the docs are professional, nothing
internal leaks.

- A reviewer's written verdict can never be suppressed because its prose
  resembled an error message; items whose reviews never conclude park for
  human attention after three attempts.
- The documentation site rebuilt: dedicated Commands / Skills / Agents /
  Verbs pages, headliner navigation, full currency, and a permanent
  sanitization layer so internal references can never reach a public page.
- Session goals, the codename registry, and five decision-framework
  commands now have their slash-command surfaces in every IDE overlay.
- Generated configuration templates carry plain product comments only.

## [5.0.0-beta.28] - 2026-08-16

The resilience build -- plus a thinking toolkit and two navigation aids.

- One stuck task can never crash a run: root fix, graceful refusal, and a
  recovery net around the scheduler.
- Budget exhaustion finishes in-flight work (merge + review) before ending;
  leftovers report honestly in one line.
- Blocked work stays blocked -- every dependency mechanism honored through
  one shared rule.
- `gald3r autopilot replay RUN_ID`: reconstruct any past run from its
  durable records -- debugging is one command, not archaeology.
- Session goals (`gald3r sesh-goal`): tell the AI where the session is
  headed and it holds the course.
- Codename registry (`gald3r codename`): internal names mapped to plain
  ones -- resolve "that thing that does X" to its real name instantly.
- Five decision frameworks: g-thinker, g-ooda, g-mdmp, g-ipb, g-stz.
- Agent child processes no longer flash console windows or steal keyboard
  focus on Windows.

## [5.0.0-beta.27] - 2026-08-16

The supervision build: a running loop is either shipping work or telling
you exactly why not -- never silently spinning.

- Reviews finish everything: bug fixes get fresh-eyes verdict turns too,
  so completed-but-unverified work drains instead of accumulating
  (`gald3r go-bug-review`).
- Fresh work outranks repeat offenders: the picker remembers, across
  runs, which items keep producing no real change and demotes them --
  never drops them.
- Safety gates always arm: missing provider telemetry now falls back to
  computed proxies (wall-clock, iteration count, output volume) with a
  once-per-run banner saying exactly which gates run on what; a run that
  iterates without completing anything trips a no-progress breaker.
- Silent workers get reclaimed: liveness now reads real work signals
  (board writes, worktree activity) -- a quietly-working agent lives, a
  wedged one is killed, named, and its lane refills immediately.
- Worker agents can no longer stop the loop that spawned them.
- Briefs trust your board: a task's own recorded notes outrank any stale
  repository document that contradicts them.
- `gald3r doctor` and the running loop now agree on workspace
  participation via one shared detection rule.

## [5.0.0-beta.26] - 2026-08-15

The throughput build: the loop spends its budget on work an agent can
actually finish, and hands everything else to you -- once.

- Human-gated items park in your attention queue after one attempt
  instead of being re-implemented forever; every item caps at three
  attempts per run with a named reason.
- The picker never offers human-gated or already-merged work, and
  parallelism holds at your --lanes setting even when a worker dies.
- Windows: worktree markers ride through antivirus file locks; repos
  that keep .gald3r/ out of git stop seeing refused staging messages.
- Run backlog-curate before your first beta.26 loop so the whole
  budget goes to real, landable work.

## [5.0.0-beta.25] - 2026-08-15

The stability build: state reconciliation, safe upgrades, and budgets
that mean what they say.

- Budget in one sentence: the number of tasks and bugs the loop will
  attempt to handle. Reviews never consume budget, and completed work
  gets reviewed and finalized before anything new starts.
- The board never lies: failed or empty merges roll back and requeue,
  claims release themselves, killed workers leave logs and ledger
  events, and end-of-run summaries report real PASS/FAIL counts.
- Safe upgrades: install update detects wrapper scripts on PATH and
  updates the real install; doctor flags stale copies and mismatches.
- MCP servers launch reliably: generated configs point at the exact
  installed binary, not a PATH search.
- Every guide and playbook now uses the plain gald3r command -- no
  Python environment is ever required.

## [5.0.0-beta.24] - 2026-08-15

Autopilot reviews each finished item in the same loop. Harvest keeps completed task files.

- Autopilot now reviews each finished item in the same loop instead of waiting for a later batch pass.
- Completed task files survive harvest. Leftover scratch files and local scheduler or vault-ingest state no longer stop a run.
- Worktrees keep the controller board database. Child checkouts no longer rebase shared board indexes onto main.

## [5.0.0-beta.23] - 2026-08-14

Autopilot runs implementers in parallel. Vault-first research is on.

- Autopilot runs implementers in parallel by default. Use `--no-code-swarm` for one-at-a-time. Sibling count defaults to 5 (recommended 3–8). `--budget` is an attempt cap; `0` means unlimited.
- Agents search the local knowledgebase before the internet. Memory recall treats ingested research notes as first-class results.
- A local scheduler can wake HEARTBEAT rows without keeping Throne open. Doctor `--apply` upgrades a legacy WPAC inbox.

## [5.0.0-beta.22] - 2026-08-14

g-go stays on the model you launched from. Autopilot names its models up front.

- `g-go` / `g-go-code` / `g-go-review` inherit the IDE you are in. They no longer switch to a pinned model from project config.
- Autopilot (`gald3r autopilot loop` / `@g-go-go`) requires `--provider` and `--model` (or the per-role flags) and prints which model each role will use before it starts.
- BUGS.md is a slim table of links, matching TASKS.md. Repair an already-swollen index with `gald3r bug regenerate-index --apply`.

## [5.0.0-beta.21] - 2026-08-13

Field fix so a live autopilot loop can finish and harvest.

- Allowlisted board-file writes mid-loop no longer block harvest or the next worktree.
- A title-only Critical bug is skipped instead of claimed-then-refused, so it does not trip the capacity breaker or reopen paused/resolved work at teardown.
- Autopilot coordinator and implementer children now see the project directory Claude hooks expect.

## [5.0.0-beta.20] - 2026-08-13

Autopilot now runs multiple implementers at once.

- `gald3r autopilot loop` / `@g-go-go` fans out coding agents in parallel by default. Use `--no-code-swarm` when you need one-at-a-time.
- Merge-back stays serialized so parallel worktrees do not wedge the git lock.

## [5.0.0-beta.19] - 2026-08-13

The sequential-path survivability release: one loop, honest go-bug, live bucket logs.

- Silent buckets are killed after 30 minutes by default (was 5); the heartbeat can see bucket output, and a still-running bucket writes a live log.
- `VERDICT: FAIL` keeps the bug open. Empty specs fall back to the file/database. Title-only Critical bugs are not dispatched. Isolated-worktree briefs tell the agent to commit on that branch.
- A second `autopilot loop` is refused while one is alive. Graceful stop skips remaining buckets and kills the in-flight one after three minutes. Starting a new loop releases leftover go-bug claims from a previous binary.
- Implementer briefs name configured MCP servers (host:port only). `install update` lists leftover gald3r PIDs after rename-aside. Windows INFO lines no longer show up as crash spam.

## [5.0.0-beta.18] - 2026-08-13

Docs match the binary: `@g-go-go` runs one implementer at a time. Parallel
coding is `@g-go --swarm`, not a hidden loop flag.

Field reports (`gald3r gfix`) warn in the draft itself when GitHub CLI cannot
auto-file, fill watchdog evidence from the last captured kill when you type the
class by hand, and refuse to auto-file an empty watchdog report unless you pass
`--force`.

## [5.0.0-beta.17] - 2026-08-13

The field-follow-up release: a finished turn is trusted over plumbing noise.

- A completed no-commit turn counts as real work, so a correct "nothing to
  change" triage no longer trips the capacity breaker and kills a run that
  still has queued work. Claims from buckets that die at run-end are released
  instead of occupying worker slots forever.
- On Cursor, review without an explicit provider prefers the Cursor agent
  over a missing local model. A transport error is a run problem, not a mass
  FAIL of every task under review. A complete implementation is not marked
  failed because teardown hit a brief unauthorized blip. Textual review
  verdicts still count if the JSON file write is blocked.
- `constraint add --rule-file` works without a dummy argument; update and
  delete can repair a bad row. `gfix` warns at draft time if GitHub CLI is
  missing or not logged in.
- Git applies to the main checkout wait on an index lock and retry instead
  of deleting the lockfile.

## [5.0.0-beta.16] - 2026-08-12

The complete-briefs release: spawned agents now receive their entire
instructions, every time, at any size.

- Agent briefs (coordinator, implementer, reviewer) are delivered whole via
  file handoff instead of being squeezed through OS command-line limits --
  no more truncated instructions on any platform, and every delivered brief
  is kept on disk so you can see exactly what an agent was told.
- Windows launcher shims (used by some agent CLIs) are detected and routed
  to file delivery automatically, even for small briefs.
- Every free-text CLI option now accepts --<flag>-file PATH and '-' for
  stdin, so multi-line content never fights shell quoting.
- gald3r selftest now validates hook wiring for every installed platform
  overlay, understands the opt-in git-hooks setup, and checks active
  constraints; gald3r doctor flags stale or shadowed gald3r binaries on
  PATH, including version mismatches.
- Local AI docs now cover Unsloth Studio setup alongside Ollama, LM Studio,
  vLLM, and llama.cpp.

## [5.0.0-beta.15] - 2026-08-12

The report-it release: real throughput on every configuration, and a
one-command way to tell us when anything still goes wrong.

- Worker agents are invoked correctly for non-interactive use across every
  supported agent CLI -- the missing print-mode and trust flags explained
  both the silent hangs and the "completed but changed nothing" runs. A
  worker that produces zero output is now honestly counted as a failure,
  and every worker's own output lands in its per-task log.
- Stale working copies refresh themselves before dispatch, so finished work
  always merges; stopping a run releases exactly the claims it interrupted.
- NEW: `gald3r gfix` -- when something fails, gald3r drafts a complete bug
  report from its own logs, scrubs personal information automatically (and
  shows you what it removed), lets you edit the draft, and only files a
  prefilled GitHub issue after your explicit confirmation. Duplicates are
  detected and pointed at the existing issue. You choose the offer level
  once: off, critical-only, or all.

## [5.0.0-beta.14] - 2026-08-12

The throughput release: the last field blocker is dead, and projects get a
cleaner shape plus three new ways to capture work.

- Worker agents now receive their FULL instructions (task description,
  acceptance criteria, working contract) instead of a title-only fragment,
  and Windows PowerShell-script-installed AI CLIs launch correctly -- the
  defect family behind every silent stall since beta.3, root-caused by the
  beta.13 diagnostics and proven fixed on the exact failing configuration.
- Cleaner project layout: SDLC files live under .gald3r/project/; existing
  projects keep working and migrate only when you choose (gald3r layout
  migrate, dry-run by default).
- NEW: per-file Ideas with a regenerated board, a user-only TO-DO commitment
  tier (idea -> to-do -> task lifecycle), and Architecture Decision Records
  with an immutable supersede chain. PRDs repaired end-to-end.
- NEW: Record a Skill -- demonstrate a workflow once inside a recording
  window and gald3r compiles it into a real, invocable skill.
- First-supporter integration for Unsloth Studio as a built-in local
  model provider.
- Stop orders are scoped to their run; stale ones can no longer consume a
  fresh launch. Harvested work no longer drags transient markers into main.

## [5.0.0-beta.13] - 2026-08-12

The restored-playbook release: the autonomous loop got its full operating
knowledge back -- and proved it live before shipping.

- The autopilot coordinator's internal briefing is whole again: restored
  from the era when multi-hour unattended runs just worked, carried inside
  the binary, and adapted to the current engine. Coordinators receive
  complete work-item detail up front and delegate immediately instead of
  re-reading the project or quietly doing everything themselves.
- Every built-in pipeline playbook was audited line-by-line against its
  proven predecessor; dozens of lost operating rules are back, and every
  "the binary enforces this" claim was verified against the actual code --
  the untrue ones now say honestly what is and isn't automated yet.
- `gald3r go-preflight` genuinely performs its documented safety checks:
  cross-project inbox conflict detection and a clean-status sweep across
  workspace member repositories, with clear remediation output.
- Proven before the cut: a real end-to-end autonomous run on this exact
  build -- live coordinator, live worker agents, three tasks implemented,
  independently reviewed, and completed, with a clean halt.

## [5.0.0-beta.12] - 2026-08-11

The eyes-and-teeth release: a stalled swarm can no longer hide, and
stopping one actually stops it.

- A worker that produces nothing gets caught: a per-worker liveness
  watchdog kills any bucket that goes silent, reports what it captured,
  and the loop MOVES ON to the next item instead of freezing forever
  behind one wedged process. The heartbeat now ticks through the entire
  dispatch window, so a quiet run always tells you it is alive.
- `gald3r autopilot stop --now` is genuinely immediate: it terminates
  the recorded process tree and finalizes the run marker itself -- no
  more killing by PID and hand-editing files to recover.
- Honest events: `bucket_planned` (intent) is now separate from
  `bucket_spawned` (worker confirmed running), so telemetry can never
  again claim five workers dispatched when none started.
- Claude-subscription users get autonomous implementers: `--provider
  claude` now genuinely drives the claude CLI instead of silently
  demanding an API key -- proven end-to-end with a real agent fixing a
  real bug before this release was cut.
- Every shipped @g-* command works as written: ten internal playbooks
  the commands reference are now retrievable, guarded by a test that
  walks every shipped command; and a mistyped subcommand errors with a
  did-you-mean across all 55 command groups instead of silently
  printing help.

## [5.0.0-beta.11] - 2026-08-11

The unblocked release: every kind of repo can loop now.

- The one-second bucket deaths are over. If your project gitignores its
  .gald3r/ folder -- the normal setup for application repos -- spawned
  workers used to land in a workspace with no task specs at all and die
  instantly. gald3r now detects that shape and points every worker at
  the real project state automatically, with a clear line in the log
  saying so.
- The @g-go command fallback works again: the instructions those
  commands fetch are no longer refused by the assistant-facing gate.
- Backup archives can no longer dirty your tree and block a run -- the
  ignore rule now heals itself at loop start, no reinstall needed.
- Memory upgrades: per-agent memory loadouts (give your reviewer and
  implementer different working memory), a skill-extraction pipeline
  that distills reusable skills from completed work (human-approved
  before anything ships), and session-local notes no longer leak into
  memory recall.

## [5.0.0-beta.10] - 2026-08-11

The delivered-orders release: spawned agents finally receive their instructions.

- The brief actually reaches the agent now. Headless CLI agents
  (cursor-agent, claude) were being launched without their
  instructions -- a real agent would run for minutes and change
  nothing. The prompt is now handed over the way those CLIs expect,
  so implementer and coordinator turns do the work they were asked to.
- Failures tell you why. Every loop-spawned worker's output is
  captured to a per-run log and the failing lines are quoted in the
  failure message -- no more bare "exited 1" with nothing to act on.
- What you asked for is what runs: the resolved provider and model
  travel explicitly with each spawned worker, and go / go-code /
  go-bug / go-review all accept --provider directly.
- Review runs on subscriptions too. The reviewer role can now drive
  cursor-agent, so verification passes work on a machine with no API
  keys -- and a verdict is only accepted from real recorded evidence,
  never from a clean exit code.
- Quality of life: crash telemetry and backup archives can no longer
  dirty your working tree or block a run, and the docs gained a cost
  guide for choosing how you loop (in-session pipelines vs spawned
  CLI sessions vs API-key providers).

## [5.0.0-beta.9] - 2026-08-11

The throughput release: your subscriptions now do the work.

- Autonomous implementers on subscription credentials: go-code and
  go-bug can now drive the same cursor-agent/claude CLI your
  subscription already pays for -- no API keys required. On a
  subscription-only machine, autopilot buckets actually implement and
  fix instead of failing in one second (the root cause behind every
  zero-throughput run since beta.3, found by beta.8's own diagnostics).
  A do-nothing agent can never fake a fix: evidence of real change is
  required before anything resolves.
- A doomed run refuses at startup with the remedy named -- before
  claiming work or creating worktrees -- and the circuit breaker names
  the shared cause when every failure is the same one.
- Review phase unstuck: awaiting-verification work dispatches again
  (the empty-queue miscount that let review items age forever is
  fixed).
- Harvest merges for real: diverged-but-clean bucket branches land via
  a proper merge commit; genuine conflicts surface exact copy-paste
  recovery commands. The first-merge-strands-the-rest era is over.
- Live run events can stream to world_tree subscribers (opt-in
  --publish-events; durable offline queue, never slows a run).
- Component activation telemetry is back (crash-stats records real
  usage again), config hot-reload is race-free on Windows, backup zips
  and telemetry logs can no longer block a run's preflight, and every
  shipped verb now has documentation enforced by CI.

Update: gald3r install update

## [5.0.0-beta.8] - 2026-08-10

The observability release: a swarm can never run dark again.

- Live event stream: every autopilot run now narrates itself the moment
  things happen -- claims, agent spawns, merges, harvests, breakers,
  costs -- as [AUTOPILOT][EVENT] lines in your session AND a durable
  per-run event ledger. New: gald3r autopilot events --follow tails a
  live run from any other terminal.
- Heartbeats and a stall watchdog: long iterations now beat every 15
  minutes with liveness diagnostics, and a frozen coordinator (the
  74-minute silent-stall class) is detected within minutes -- claims
  released, one retry, then a loud named halt. Never an hour of
  silence.
- autopilot status now tells the truth: it reads the same candidate
  board the loop itself uses (it previously read an unrelated legacy
  queue), and task show --json exposes claim ownership.
- Every Windows binary now has a face: Mjolnir-derived icons and real
  Gald3r Labs version metadata in Explorer, Task Manager, and
  Add/Remove Programs.
- Find your platform: 37 new docs pages -- one per supported platform
  -- at docs.gald3r.ai, matching the new Supported Platforms section in
  this README.
- Config hot-reload no longer races itself on Windows; a new CI gate
  guarantees every shipped verb has documentation.

Update: gald3r install update

## [5.0.0-beta.7] - 2026-08-10

The harvest release -- and Longship's debut: finished work always comes
home, and the Agentic Focus Terminal is now in the box.

- The harvest gate: work an autopilot agent completes in a worktree is now
  automatically committed and merged into your checkout -- at every
  iteration close and once more at run end. A merge that is not safe leaves
  the work preserved on its own branch, never destroyed, with a line naming
  why. Runs can no longer report "zero work" while finished code sits
  stranded.
- Longship ships in every install bundle: gald3r-longship, the terminal
  chat app, is now an eighth signed binary in the platform archives -- with
  a guided first-run: launch it with zero config and it walks you through
  picking a provider (a running Ollama or LM Studio is offered as the
  no-key instant path), then drops you straight into chat. No more fatal
  error before you even see the app.
- gald3r context now binds to the CALLING session's own transcript and
  never guesses -- previously, on a machine with several live sessions, it
  could silently measure a different session and report it as real. Cursor
  sessions get their own measurement source with the same honesty contract.
- Stale claims release themselves at run end; the worktree janitor no
  longer abandons a sweep at the first dirty worktree; long healthy
  iterations can no longer be killed by a stop-escalation ceiling shorter
  than the coordinator's own timeout; and every cost figure says
  "(estimated)" when it is one -- with real per-model pricing now wired
  into the loop.
- upgrade-project --dry-run is now truly read-only (it previously refreshed
  the overlay and wrote a backup), upgrades take an automatic pre-flight
  backup, search --path accepts a single file, and a mistyped task/bug
  subcommand tells you what it was and suggests the closest real one.

Update: gald3r install update

## [5.0.0-beta.6] - 2026-08-10

The autopilot integrity release: bugs are workable, work is unlosable,
parallelism is honest, and local AI works out of the box.

- New gald3r go-bug: autopilot can now FIX bugs, not just log them -- the
  full claim, agent turn, self-verify, resolve cycle, wired into
  deterministic dispatch. A bug backlog becomes reachable work and
  --min-severity finally gates something real. An empty bug queue no longer
  ends a run while tasks remain.
- Rescue commits: if a run dies mid-iteration (provider refusal, breaker,
  fatal signal), uncommitted run-authored work lands in a named wip(rescue)
  commit -- never lost to a cleanup, and never touching your own
  pre-existing uncommitted edits.
- Honest parallelism: implementer counts only count buckets that actually
  landed work; idle or failed buckets are loudly diagnosed; a dispatch that
  produces nothing counts as a capacity violation (consecutive AND
  cumulative breakers).
- Local AI out of the box: gald3r init-providers discovers a running Ollama
  server over HTTP (no CLI needed), the documented setup path just works,
  and the .gald3rsecret no-cloud tier correctly treats loopback AI as local
  (LAN endpoints require an explicit opt-in).
- New CI parity gates: advertised flags and documented environment
  variables are now mechanically verified against the binary on every
  change -- the lost-surface defect class is structurally dead.

Update: gald3r install update

## [5.0.0-beta.5] - 2026-08-09

Provider routing release: a rate-limited AI provider no longer stops your work.

- The autopilot coordinator is no longer hardcoded to the Claude CLI: a Cursor
  host defaults to cursor-agent, and the full routing surface works -- CLI
  flags (--provider/--model plus per-role --coordinator/--implementer/
  --reviewer -provider/-model), all six GALD3R_GGO_* environment variables,
  and AGENT_CONFIG keys, with a documented precedence order (flag beats env
  beats config beats host default).
- Hit a provider quota wall mid-run? The run no longer dies: the refusal
  costs no budget, gald3r falls back to a healthy configured provider (opt
  out with --no-provider-fallback), and if nothing is available it stops
  honestly with the provider's own quota-reset time, a distinct
  PROVIDER_UNAVAILABLE state, and exit code 4.
- cursor-agent runs now report token counts and honor the context-exhaustion
  safety stop.

Update: gald3r install update

## [5.0.0-beta.4] - 2026-08-09

- gald3r install update works again: downloads the per-platform archive,
  verifies it against SHA256SUMS.txt (fail-closed), extracts, and replaces the
  running binary safely. Sibling binaries you already have are refreshed too.
  (This fixes beta.3's known issue -- one last manual install gets you here.)
- Intel Macs no longer download the Apple Silicon build by mistake.
- Autopilot's deterministic dispatch now merges to your repo's actual branch
  (master/trunk/anything), not a hardcoded main.
- Engine CI is fully green on Linux again; one real SDK fix landed on the way
  (missing-executable errors now surface as the typed NOT_FOUND error on all
  platforms).

## [5.0.0-beta.3] - 2026-08-09

Autopilot economics release: the swarm now materializes.

- Deterministic implementer dispatch: when a coordinator ends an iteration with
  zero implementers despite runnable work, the outer loop provisions implementer
  runs itself (worktree-isolated; opt out with --no-deterministic-dispatch).
- Capacity circuit breaker: consecutive advertised-but-unmaterialized capacity
  halts the loop with exit code 3 instead of silently burning the budget
  (--capacity-violation-limit, --no-capacity-breaker).
- Review-phase iterations are skipped for free when nothing awaits verification.
- Iteration accounting diffs the git checkpoint: real commits are never reported
  as zero throughput again.
- gald3r run --approval-mode=ask: stream-json tool calls can require an
  approval_request/approval_response round trip on stdin (fail-closed on
  timeout or closed stdin).
- Known issue: 'gald3r install update' in fielded builds requests a retired
  asset name and fails (BUG-774, fix in the next beta) -- update by running
  the installer for your OS from the releases page instead.

## [5.0.0-beta.2] - 2026-08-09

- Release assets consolidated to one archive per platform with version-less
  names, so /releases/latest/download links never go stale.
- Signed installers: Windows .msi (Authenticode), macOS .pkg (Developer ID +
  notarized), Linux tarball with install.sh.

## [5.0.0-beta.1] - 2026-08-09

The Go rewrite. The engine is now a single fast native binary on every platform:
startup drops from 8-11s to ~120-190ms; no Python, no runtime to install.

- .gald3rsecret: keep sensitive files out of AI prompts, logs, and the cloud.
- .gald3rignore gains ! re-include negation.
- Restored/added verbs: search, validate, context, task next, task stale-claims.
- Auto-backup before schema migrations; safer upgrade path.

## [4.0.0-beta.3] - 2026-08-05

**The first three-platform signed release — and the storefront becomes a front door.**

### Added
- **Direct per-OS download table** on the README (installers and binaries, always resolving to
  the newest release) and a **`The gald3r system — who does what`** map: every user-visible
  capability of the product family and which piece owns it (`gald3r_core`, `gald3r_throne`,
  `world_tree`, the framework, `gald3r_longship`).
- **`PLATFORM_SUPPORT.md`** — the 38-platform support matrix as native Markdown, ported from
  the hand-verified canonical matrix with **the honest gaps marked** (what does not function
  today, and which of those are tracked follow-ups versus platform limitations). Replaces the
  old `PLATFORM_SUPPORT.html`, which rendered as unreadable raw HTML on GitHub.

### Changed
- **The repo is now a landing page, not an install dependency.** Everything that used to ship
  here as file trees — the per-platform overlays and the project template — is generated by the
  binary (`gald3r platform install <platform>`), always current with your binary version. The
  README was rewritten around that flow, with install paths for all three OSes.
- **The `.pkg` installer is now signed at the container level** (Developer ID Installer), so
  macOS no longer shows the unsigned-developer confirmation; the binary inside was already
  codesigned and notarized.

### Removed
- **14,702 legacy files**: `platforms/` and `project_template/` (provisioned by the binary
  now), the pre-4.0 clone-and-copy instructions and `setup_gald3r_project.*` scripts, old
  `releases/` notes, `ROADMAP.md`, `PLATFORM_SUPPORT.html`, and two generated matrix files
  whose canonical copies live in the engine repo.

## [4.0.0-beta.2] - 2026-08-03

### Added
- **Prominent Windows/macOS/Linux support statement** on the README and a direct link to the
  new docs site, [docs.gald3r.ai](https://docs.gald3r.ai).
- **`docs/IP_PURGE_PLAN.md`** — the options, exact commands, and consequences for a git-history
  scrub of the retired `project_template/.gald3r_sys` payload (BUG-639), left as an owner
  decision; the runbook has since moved to the engine repo's docs.

### Fixed
- **`PLATFORM_SUPPORT.html` pointed at 34 dead links.** Every platform card linked to a
  `github.com/Gald3r-Labs/gald3r_platform_<name>` repo — none of those repos exist (verified
  against the full `Gald3r-Labs` org roster). This repo is, and has been, a single monorepo:
  every platform's payload lives in `platforms/<name>/` right here. Cards now link to the real
  in-repo folders, cover all 38 shipped platforms (4 were missing: `mimo-code`, `pi`, `zcode`,
  `zed`), and the page's own copy no longer implies a "clone the repo you use" multi-repo model.
- **Corrected the platform count from 39 to 38 everywhere** (README badges/table/bullets,
  `CHANGELOG.md`, `PLATFORM_SUPPORT.html`) — `platforms/` has 38 real overlay directories; the
  prior count included `PLATFORM_REGISTRY.yaml` itself as if it were a platform.
- **`PLATFORM_CAPABILITY_MATRIX.md`** cited a `strategy/gen_platform_docs.py` generator, a
  `strategy/PLATFORM_DATA.json` source, and a `COMBINED_READINESS.md` companion — none exist in
  this repo. Removed those dangling references, corrected its own platform count (34 → 38),
  added the missing `mimo-code` row, and fixed two directory-name typos (`kilo_code` →
  `kilo-code`, `kiro_cli` → `kiro-cli`). The per-platform ✅/⚠️/❌ capability cells were not
  re-verified in this pass — see the file's own reconciliation note.

### Removed
- **`PLATFORM_COMBINED_READINESS.md`** — an orphaned doc (no incoming links from README or
  anywhere else) describing the same retired 34-platform, separate-repo-per-platform model as
  the dead `PLATFORM_SUPPORT.html` links above, sourced from a `strategy/PLATFORM_DATA.json`
  file that doesn't exist in this repo.

### Changed
- **`project_template/.gald3r_sys` removed from tracking** (328 files, ~45,000 lines) —
  compiled-into-binary IP that should never have shipped as loose source (BUG-639). `.gitignore`
  now guards against it coming back.
- **Every shipped reference to the retired `.gald3r_sys/schemas|scripts` tree** now points at the
  current native `gald3r` CLI surface instead (`gald3r schema-migrate`, `gald3r lint
  post-write`, etc.) across all 38 platform overlays and `project_template` (BUG-598) — an
  in-flight sweep that had been sitting uncommitted; reviewed file-by-file and confirmed every
  referenced verb actually exists before committing.
- **Corrected two stale component counts**: agents was miscounted as 15 (it was counting two
  non-agent index files alongside the real 13 `g-agnt-*` definitions); rules is 13, not 12, now
  that `g-rl-33-enforcement_catchall` is committed rather than sitting in the uncommitted sweep.

---

## [4.0.0-beta.1] - 2026-08-01

**gald3r becomes a matched pair: framework + compiled engine.**

### Added
- **A signed, compiled engine.** The deterministic core that runs task and bug lifecycle,
  validation, the local database, and multi-agent orchestration now ships as a single signed
  binary from [gald3r_core](https://github.com/Gald3r-Labs/gald3r_core/releases) — with a
  Windows MSI installer. No Python toolchain required.
- **38 supported AI coding platforms**, up from 34.
- **13 specialized agents** for review, verification, QA, and infrastructure work.

### Changed
- **Version line unified.** "gald3r 4.0" now names the framework and the engine together.
  Version 3.x was template-only, installed per IDE; 4.0 is the first release where the two
  ship as one product.
- **Shipped component counts:** 116 skills, 182 commands, 38 hooks, 13 rules.
- **Install guidance split by product.** The framework installs from this repo; the engine
  installs from `gald3r_core`; the desktop app installs from `gald3r_throne`. Each product
  is fetched from its own release channel.
- **README rewritten** around what gald3r actually does for you rather than what it contains.

### Fixed
- Corrected repository links throughout the documentation (the project moved to the
  **Gald3r-Labs** organization).
- Repaired broken links to the platform support matrix and release notes.

---

## [3.0.0] - 2026-07-06

**The framework goes Python-first.**

### Changed
- Helper scripts that previously shipped as loose files are now built into the engine —
  fewer moving parts in your project, and the same behavior on every platform.
- Platform verification became a first-class capability: check an installed platform tree
  in place, with an HTML report card.

### Fixed
- Eliminated character-encoding corruption in shipped template files, with a guard to keep
  it from returning.
- Fresh installs no longer create stray placeholder directories.

---

## [2.4.0] - 2026-06-27

### Added
- One-command installs for the companion apps, downloading signed builds from public
  release channels with integrity verification before anything is written to disk.

### Fixed
- Install integrity can no longer fail open: a missing or tampered signature stops the
  install loudly instead of proceeding silently.

---

## [2.3.0] - 2026-06-25

### Changed
- Completed the migration from PowerShell to Python across the framework — one codebase,
  identical behavior on Windows, macOS, and Linux. Roughly a thousand redundant scripts
  were removed from the shipped payload.
- Task IDs in `TASKS.md` are now consistently formatted.

---

## [2.2.0] - 2026-06-24

### Added
- The autonomous work conductor streams live progress to your terminal instead of running
  silently.

### Fixed
- The conductor now halts on coordinator failure rather than burning through its remaining
  budget on repeated errors.

---

## [2.1.2] - 2026-06-23

### Added
- A comprehensive pre-flight backup before any upgrade is applied.

### Fixed
- Upgrades no longer deprecate removed components by default — that behavior is now opt-in.
- Version reporting no longer shows stale numbers after an upgrade.

---

## [2.1.1] - 2026-06-23

### Added
- **Plugin lifecycle management** — install, remove, list, and update gald3r plugins.
- **Vault knowledge tools** — structured note retrieval and backlink queries over your
  project's knowledge base.
- **Selectable vault location** — user-level, workspace, or per-project.

---

## [2.1.0] - 2026-06-20

### Added
- Per-platform test harness with an HTML report card.
- Unified identity provisioning on first run.
- A canonical hook event set shared across platforms.

### Fixed
- Generated projects no longer ship build artifacts or virtual environments.

---

## [2.0.1] - 2026-06-10

### Changed
- Copyright transferred to Gald3r Labs LLC across all repositories.
- Default organization updated to **Gald3r-Labs**.
- Platform repositories now publish GitHub Releases by default.

---

## [2.0.0] - 2026-06-04

**The engine arrives.**

### Added
- **A file-first engine** driving every system — tasks, bugs, vault, releases — deterministically,
  with zero LLM calls.
- **A command line** (`gald3r task new`, `gald3r bug new`, …) so you can drive the same state
  from a shell or a script.
- **An MCP server** exposing those operations as tools to any MCP-capable agent.
- **`gald3r doctor`** — a read-only health check for your installation.

---

## [1.10] - 2026-06-02 — *Cursor + Claude Unity Edition*

### Added
- All 34 platform adapters moved into this repository.
- `--platform <name>` installer flag to target a single platform.

### Changed
- Restructured the install model around a single `project_template/` directory you copy into
  your project.

---

## [1.0.0] – [1.9.0] · 2026-05

Early releases: the initial `.gald3r/` brain structure, the first skill and command sets,
Cursor and Claude Code support, and the installer scripts. Full detail is in the git history.
