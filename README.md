<p align="center">
  <img src="logo/Gald3r_Logo_Big.jpg" alt="Gald3r" width="400" />
</p>

<h1 align="center">gald3r — give your AI coding tools one shared brain</h1>

<p align="center">
  Your AI assistants each start from zero, every session, in every tool.<br />
  gald3r drops a persistent brain into your project — tasks, bugs, plans,
  and constraints that <strong>every</strong> AI tool reads and writes.<br />
  Plan in one tool. Code in another. Nothing is lost between them.
</p>

<p align="center">
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.112"><img src="https://img.shields.io/github/v/release/Gald3r-Labs/gald3r?label=version&color=blue" alt="latest gald3r version" /></a>
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.112"><img src="https://img.shields.io/badge/release-V6-6f42c1" alt="Gald3r V6" /></a>
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.112"><img src="https://img.shields.io/badge/OS-Windows%20%C2%B7%20macOS%20%C2%B7%20Linux-informational" alt="Windows, macOS, Linux" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-FSL--1.1--Apache-green" alt="license" /></a>
</p>

<p align="center">
  <a href="https://gald3r.ai/6/">Docs</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="PLATFORM_SUPPORT.md">Platform support</a>
</p>

<p align="center"><strong>Gald3r 6.6.112</strong><br />
Install the Windows suite with the signed MSI, or download the Apple silicon macOS package or Linux x64 archive.
Upgrade an imported project locally with <code>gald3r upgrade</code>. Join its company board when you are ready to sync.</p>

<p align="center"><a href="https://gald3r.ai/apps/">Apps and tools</a> · <a href="https://gald3r.ai/6/command-reference/">CLI commands</a> · <a href="https://gald3r.ai/6/commands/">Editor commands</a> · <a href="https://github.com/Gald3r-Labs/gald3r_core/releases/tag/v5.1.5">V5 downloads</a></p>

<h3 align="center">⬇️ &nbsp;Get gald3r</h3>

<p align="center">
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.112"><img src="https://img.shields.io/badge/DOWNLOAD%20HERE-v6.6.112-2ea44f?style=for-the-badge&logo=github&logoColor=white" alt="Download gald3r - version 6.6.112" /></a>
</p>

<p align="center">
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-windows-amd64.msi"><img src="https://img.shields.io/badge/Windows-MSI%20installer-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Download gald3r for Windows" /></a>
  &nbsp;
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-darwin-arm64.pkg"><img src="https://img.shields.io/badge/macOS-.pkg%20installer-111111?style=for-the-badge&logo=apple&logoColor=white" alt="Download gald3r for macOS" /></a>
  &nbsp;
  <a href="https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-linux-amd64.tar.gz"><img src="https://img.shields.io/badge/Linux-.tar.gz-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Download gald3r for Linux" /></a>
</p>

<p align="center">
  <strong><a href="#downloads">↓ Every file, every OS — packages and checksums</a></strong>
</p>


## Inside Gald3r 6.6.112

Gald3r **6.6.112** is a major reliability and workflow patch bundling 27 verified fixes and improvements across Windows upgrades, linked Git worktrees, board responsiveness, JSON envelopes, cross-OS identity layout, and maintainer triage:

- **Upgrade, installer & host close reliability:** 15s graceful Windows close wait with blocking executable basename logging; bounded generated-file lock waits below the 20s HTTP close deadline and stuck-closing recovery; honest non-zero `host stop` timeout exit; linked-worktree guard on `upgrade`; PowerShell-safe identity instructions and text-slug `--dry-run` detection; `os.SameFile` fallback for mapped SMB drives.
- **Cross-OS identity split (Phase 1 dual-read):** 4-file `.gald3r_project/.{project,workspace,user,settings}` layout (`gald3r identity split`, `gald3r upgrade --split-identity`) with per-machine OS path keys (`path.<machine_id>.*`), `.identity.bak` backup, automatic `.gitignore` entries, and transparent legacy `.gald3r/.identity` fallback; `split_v2`-safe `identity retarget`; read-only `project-agent inspect --json` and `workspace inspect --all --json` exposing `identity_layout`.
- **Board sync, hooks & CLI ergonomics:** Split `GetBugs`/`GetTasks` deadlines in the task-gate hook; skip auto-sync on pure read-only commands (kept on mutating flags); lock-free fast path in `gald3r_api.account_ensure_retail`; standardized `--json` v2 envelopes (`feature list`, `subsystem list`, `config workflow`, `task assessment status`); `gald3r gfix-harvest pull --maintainer` with hash-suffixed inbox filenames and fingerprint dedup; UTF-8 BOM preservation on unmarked root instruction files; `root_instructions`-only bypass gate; `Full` → `platform_native` command pruning; `workspace_role` sync on child registration; clarified `dispatch_failed (linked work present)`; conservative `stale-claims` guidance.

*No breaking local board migrations beyond 6.6.85.* See the [6.6.112 release notes](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.112) or the [6.6.85 release notes](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.85).

### Included from 6.6.77

- **Enforced `platform_native` workflow:** Auto-approval at creation strictly on `platform_native` (`lite`, `full`, and `swarm` stay owner-gated), `gald3r platform-native checkpoint`, embedded parallel-worker safety rules, live PostgreSQL pre-tool task gate (compiled binary + Python hooks across Antigravity, Claude Code, Cursor, and more), live PostgreSQL `commit-msg` hook, required classification on create, paired server migrations, and 32-character revision-length guard.
- **Cross-OS system tray & Throne desktop:** Token-free `gald3r host tray-status [--json]`, standalone persistent tray helper (Linux live-verified; Windows & macOS native builds passing), **Credentials → Remote Assets** UI with fail-closed desktop IPC, owner dashboard, 3-strike Human Work Queue, **News → Public Content**, and Council Room host proxy (`room_context` + Best-Strategy Trio preset).
- **Unified `remote-assets` & Librarian (Option A):** Full `gald3r remote-assets` CLI lifecycle (Phase 1 compute + Phase 2 devices), `librarian` agent/skills/project type (`competitive_research` alias), local PostgreSQL research schema, `gald3r librarian` CLI (`source`, `import-legacy`, `export`, `read`), portable 4-job scheduling, and unattended scheduling spec.
- **Review & AI provider reliability:** HTTP 402/429/401/403/5xx, TLS, timeout, and insufficient-balance errors classified as `infrastructure_error` (never substantive review `FAIL`), reasoning-only empty completion diagnostics, external reviewer CLI preflight, clear full-SHA + `HEAD` contract, `worker_allowed_tools` opt-in, empty assistant content fix, empty role prompt guard, and hallucination guard excerpts.
- **Sync, settings cascade, Vault & Newsfeed:** Task/bug conflict detection with `landing_proofs`, sync keys & account periods schema, generated child-list/history/actor/soft-delete row-sync functions, native sync session check client, specific World Tree sync failures, actionable `sync status`, Valkyrie periodic board pull, database-backed settings cascade schema foundation (plus independent conversation defaults), Public Vault & Video Newsfeed controls, and `room_context` / Round-1 snapshots.
- **Reconciled CLI, upgrades, diagnostics & release engineering:** Updated `gfix` template (`v2`) & GitHub issue forms, `registry_list` UUID fix, released-dependency clearance, Windows older-schema upgrade repair, `upgrade --all --except` & version recording, `workspace order intake` classification flags, custom-content overlay preservation, manifest rewrite, same-second backup collision fix, `doctor` clean exits, PostgreSQL-backed `metrics backlog`/`workspace dashboard`, leaner `status`, exact fleet build identity, MCP STDIO bridge diagnostics & HTTP SSE streaming, liveness guard fix, command-tree goldens & 42 switch-coverage classifications, member-relative filing refusals, written-notes-only vault indexing, Longship idle mini-games, computed version counting, portable `pre-push` hooks, PG 18 manifests, lab testing docs, public-boundary triage rules, commands test suite stabilization (65 tests + panic fixed), and automated Star History workflow.

Back up the database and preview the upgrade with `gald3r upgrade --dry-run` from the original checkout. Upgrade clients together before resuming sync. See the [6.6.85 release notes](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.6.85).

[Explore the complete changelog](CHANGELOG.md) · [Find your app](https://gald3r.ai/apps/)

---

<h2 align="center">🎬 COMING SOON — your AI team gets a face. And a stage. And a show.</h2>

<p align="center">
  <img src="https://img.shields.io/badge/status-in%20the%20studio-ff2d78?style=for-the-badge" alt="in the studio" />
  <img src="https://img.shields.io/badge/going-LIVE%20soon-8a2be2?style=for-the-badge" alt="going live soon" />
  <img src="https://img.shields.io/badge/24%2F7-broadcast-ffb400?style=for-the-badge" alt="24/7 broadcast" />
</p>

<p align="center">
  <img src="img/Coming_Soon.png" alt="" width="85%" />
</p>

<p align="center"><strong>Stop watching scrolling logs.</strong><br/>
gald3r's next act puts your entire AI crew inside a living, walkable 3D world —<br/>
characters with names, faces, voices, and desks, performing your project's <em>real work</em> in real time.<br/>
Watch them huddle over a bug. Argue in the war room. Celebrate a release by the pool.<br/>
Then step in yourself — on screen or in VR — and run the room.</p>

<p align="center">
  <img src="img/Coming_Soon_2.png" alt="the whole estate at night — cast roster, room-by-room navigation, walk mode, creator studio" width="85%" />
</p>

<!-- STUDIO SHOTS: drop captures into assets/studio/ and uncomment
<p align="center">
  <img src="assets/studio/shot_01.jpg" width="49%" alt="the estate, live" />
  <img src="assets/studio/shot_02.jpg" width="49%" alt="the war room at work" />
</p>
<p align="center">
  <img src="assets/studio/shot_03.jpg" width="49%" alt="poolside, off hours" />
  <img src="assets/studio/shot_04.jpg" width="49%" alt="night shift" />
</p>
-->

<p align="center">And it's bigger than code. The same stage is built for <strong>every kind of project gald3r runs</strong> —<br/>
podcasts and newscasts with an anchor desk, music and video productions, episodic shows, skits,<br/>
choose-your-own-adventure worlds — describe your set in plain words, drop in reference pictures,<br/>
and the creator studio builds the world, the cast, and the show around <em>your</em> project.<br/>
Any project type. Any theme. Yours. Broadcast it 24/7.</p>

<p align="center"><em>Built on the gald3r engine below — the shared brain becomes a shared world.<br/>
First look is coming to the stream. Watch this space.</em></p>

---

<!-- BEGIN: gald3r-release-highlights -->
## Install the Windows suite with an MSI

Windows x64 users can now install Gald3r with a native wizard. The MSI installs the CLI and Throne together and adds the suite to your user PATH.

## One board across your tools

The CLI and Throne share a PostgreSQL board. Pick a [workflow](https://gald3r.ai/6/workflows/) for your project, or [bring your version 5 board forward](https://gald3r.ai/6/upgrade-from-v5/).

## New in 5.1.0: a rebuilt foundation for autonomous software delivery

**From selecting a ticket to landing reviewed code, Gald3r's SDLC and swarm workflow has been overhauled.** Run compatible swarms simultaneously against one coordinated project board, retain accepted reviews across interrupted integration, escalate difficult work to a configured higher-level model, and recover unfinished work with a recorded next action.

Worktrees are leaner: disposable checkouts no longer rebuild code graphs by default. Cleanup verifies ownership and actual removal while preserving dirty or unmerged work. The release's final signed CLI passed 33 upgrade checks across 11 real repositories.

[Explore the 5.1.0 release](https://github.com/Gald3r-Labs/gald3r/releases/tag/v5.1.0) · [5.1.1 repair release](https://github.com/Gald3r-Labs/gald3r/releases/tag/v5.1.1) · [5.1.2 patch release](https://github.com/Gald3r-Labs/gald3r/releases/tag/v5.1.2) · [5.1.3 patch release](https://github.com/Gald3r-Labs/gald3r/releases/tag/v5.1.3) · [5.1.4 patch release](https://github.com/Gald3r-Labs/gald3r/releases/tag/v5.1.4) · [5.1.5 patch release](https://github.com/Gald3r-Labs/gald3r/releases/tag/v5.1.5) · [Read the changelog](CHANGELOG.md)
<!-- END: gald3r-release-highlights -->

<!-- BEGIN: gald3r-downloads -->
## Downloads

**gald3r 6.6.112 — choose the download for your computer.**

On Windows, open the signed MSI. For a portable installation, extract the full Windows ZIP into its own folder and keep its files together. [Download the v6.6.112 checksum manifest](https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/SHA256SUMS).

| System | File | Size (bytes) | SHA-256 |
|---|---|---:|---|
| Windows x64 portable ZIP | [gald3r-6.6.112-windows-amd64.zip](https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-windows-amd64.zip) | 624,297,389 | <!-- sha256 gald3r-6.6.112-windows-amd64.zip -->`8148f009ba46f6717cd6df8bb6bf84ba732f721d72d91812633ffbf37bc9a4ae`<!-- /sha256 --> |
| Windows x64 installer | [gald3r-6.6.112-windows-amd64.msi](https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-windows-amd64.msi) | 559,718,400 | <!-- sha256 gald3r-6.6.112-windows-amd64.msi -->`40fe67edb433cc425822f7f5f35a3d6c0ff49ea6eac1de1e6ed5353b5b7da74f`<!-- /sha256 --> |
| macOS on Apple Silicon | [gald3r-6.6.112-darwin-arm64.pkg](https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-darwin-arm64.pkg) | 624,296,819 | <!-- sha256 gald3r-6.6.112-darwin-arm64.pkg -->`ecf900f043d07b17e9dabae7b145e5d08857825dc1e41a75e007b8f86a8a5fb2`<!-- /sha256 --> |
| Linux x86-64 | [gald3r-6.6.112-linux-amd64.tar.gz](https://github.com/Gald3r-Labs/gald3r/releases/download/v6.6.112/gald3r-6.6.112-linux-amd64.tar.gz) | 592,379,886 | <!-- sha256 gald3r-6.6.112-linux-amd64.tar.gz -->`48972d052ae453171ccb2963c3be95f60be25a7a0cb55b233fc9a7e6e758c23d`<!-- /sha256 --> |

### Before installing

Verify your download against the release checksum list. On Windows x64, open the MSI and follow the wizard. Then open a new terminal and run `gald3r --version`. On Apple silicon, open the signed and notarized package. On Linux x86-64, extract the archive and add the suite directory to your PATH.

<!-- END: gald3r-downloads -->

---

## The problem

You use Cursor for one thing and Claude Code for another. Maybe Copilot at work, Codex
on a side project, a local model when you're offline. Each one opens with no idea what
you decided yesterday, what's already broken, or what you told the last one never to touch.

So you re-explain. Every time. In every tool.

## What gald3r does

gald3r keeps your project board in PostgreSQL. Every AI coding tool you use reads
and writes the same records through the engine:

- **Tasks and bugs** with a shared history and readable Markdown views
- **Constraints** your AI agents must follow — user-authored, per-project law
- **Plans and PRDs** that survive restarts, tool swaps, and team changes
- **A deterministic engine** (`gald3r`) that runs the boring parts with zero LLM calls

World Tree sign-in is optional for local work.

---

## Quick start

**1. Install Gald3r:** follow the [instructions for your system](#before-installing).

Open a new terminal and verify with `gald3r --version`.

**2. Put the brain in your project:**

```bash
cd /path/to/your/project
gald3r setup --platform cursor    # or select your editor during interactive setup
```

**3. Open your AI tool and go.** `/g-setup` in Claude Code, `@g-setup` in Cursor —
the brain is live and every AI you point at the repo can see it.

**4. Your first five minutes** — everything works from any terminal, any tool:

```bash
gald3r status                     # where the project stands, at a glance
gald3r task add "Ship the login fix" --description "Repair the login redirect after sign-in" --origin owner-verbatim --requestor-verbatim "Ship the login fix" \
  --objective "Fix the redirect loop on login and prove it with a test" \
  --why "Users bounce on every failed login" --impacted src/auth
gald3r task list                  # the board, priority-sorted
gald3r doctor                     # health check: config, PATH, platform overlays
```

Tasks carry their full story by design — who asked, what for, why, and what it
touches — so an AI (or a teammate) reading the task three weeks from now doesn't
have to re-derive your intent. Bugs work the same way: `gald3r bug add`.

---

## Keeping gald3r up to date

New releases ship frequently. Install the suite for your system, then check `gald3r --version`.

Back up the project and its hidden state, then install the v6 suite. In the **existing project**, run `gald3r upgrade --dry-run`. Read the proposed import and machine-wide PostgreSQL switch before running `gald3r upgrade` interactively. The import backs up the target database first. The project file refresh takes a ZIP snapshot under `.gald3r_backups/`. The upgrade report lists recovery paths for retired instructions and edited files that need attention. Compare the migrated board with your original before resuming work. [Upgrade guide](https://gald3r.ai/6/upgrade-from-v5/)


---

<!-- BEGIN: gald3r-platform-list -->
## Supported Platforms

The 22 retained platforms share a task board and bug tracker. The list also preserves the version 5 guides. For retained editors, use one binary, `gald3r platform install <name>`, and the files that platform actually reads land in your project. Full capability breakdown: [PLATFORM_SUPPORT.md](PLATFORM_SUPPORT.md).

- **[Aider](https://gald3r.ai/6/platforms/aider/)** — also searched as aider-chat, Aider AI — version 5 only
- **[Amp](https://gald3r.ai/6/platforms/amp/)** — also searched as Amp Code, Sourcegraph Amp — version 5 only
- **[AstrBot](https://gald3r.ai/6/platforms/astrbot/)** — version 5 only
- **[Augment Code](https://gald3r.ai/6/platforms/augment/)** — also searched as Auggie, Auggie CLI — version 5 only
- **[Claude Code](https://gald3r.ai/6/platforms/claude/)** — also searched as Claude, Anthropic Claude Code
- **[Cline](https://gald3r.ai/6/platforms/cline/)**
- **[Continue.dev](https://gald3r.ai/6/platforms/continue/)** — also searched as Continue — version 5 only
- **[Cursor](https://gald3r.ai/6/platforms/cursor/)** — also searched as Cursor IDE
- **[Deep Code CLI](https://gald3r.ai/6/platforms/deepcode/)** — also searched as Deep Code, deepcode-cli
- **[Devin Desktop](https://gald3r.ai/6/platforms/windsurf/)** — also searched as Windsurf, Cascade IDE
- **[GitHub Copilot](https://gald3r.ai/6/platforms/copilot/)** — also searched as Copilot, GitHub Copilot CLI
- **[Google Antigravity](https://gald3r.ai/6/platforms/antigravity/)** — also searched as Antigravity IDE, Antigravity
- **[Goose](https://gald3r.ai/6/platforms/goose/)** — also searched as Block Goose, Goose AI agent
- **[Hermes Agent](https://gald3r.ai/6/platforms/hermes/)** — also searched as Nous Hermes Agent, Nous Research Hermes
- **[JetBrains Junie](https://gald3r.ai/6/platforms/junie/)** — also searched as Junie
- **[Kilo Code](https://gald3r.ai/6/platforms/kilo-code/)** — also searched as KiloCode
- **[Kimi Code](https://gald3r.ai/6/platforms/kimi/)** — also searched as Kimi Code CLI, Moonshot Kimi Code, kimi-cli
- **[Kiro](https://gald3r.ai/6/platforms/kiro/)** — also searched as Kiro IDE, Amazon Kiro
- **[Kiro CLI](https://gald3r.ai/6/platforms/kiro-cli/)** — also searched as Amazon Q Developer CLI, Q Developer CLI — version 5 only
- **[Mistral Vibe CLI](https://gald3r.ai/6/platforms/mistral/)** — also searched as mistral-vibe, Mistral Code
- **[OpenAI Codex](https://gald3r.ai/6/platforms/codex/)** — also searched as Codex CLI, Codex
- **[OpenClaw](https://gald3r.ai/6/platforms/openclaw/)** — version 5 only
- **[OpenCode](https://gald3r.ai/6/platforms/opencode/)** — also searched as sst/opencode
- **[OpenHands](https://gald3r.ai/6/platforms/openhands/)** — also searched as All Hands AI, OpenDevin — version 5 only
- **[Pi](https://gald3r.ai/6/platforms/pi/)** — also searched as badlogic/pi-mono, Pi coding agent
- **[Qoder](https://gald3r.ai/6/platforms/qoder/)** — also searched as Alibaba Qoder
- **[Qwen Code](https://gald3r.ai/6/platforms/qwen/)** — also searched as Alibaba Qwen Code
- **[Replit Agent](https://gald3r.ai/6/platforms/replit/)** — also searched as Replit — version 5 only
- **[Roo Code](https://gald3r.ai/6/platforms/roo/)** — also searched as Roo Cline — version 5 only
- **[SubQ Code](https://gald3r.ai/6/platforms/subq/)** — also searched as SubQ — version 5 only
- **[Tencent CodeBuddy Code](https://gald3r.ai/6/platforms/codebuddy/)** — also searched as CodeBuddy — version 5 only
- **[TRAE](https://gald3r.ai/6/platforms/trae/)** — also searched as ByteDance TRAE, TRAE IDE — version 5 only
- **[Void](https://gald3r.ai/6/platforms/void/)** — also searched as Void IDE — version 5 only
- **[Warp](https://gald3r.ai/6/platforms/warp/)** — also searched as Warp terminal, Warp Oz
- **[Xiaomi MiMo-Code](https://gald3r.ai/6/platforms/mimo-code/)** — also searched as MiMo-Code, MiMo Code
- **[ZCode](https://gald3r.ai/6/platforms/zcode/)** — also searched as Z.ai ZCode, GLM ZCode — version 5 only
- **[Zed](https://gald3r.ai/6/platforms/zed/)** — also searched as Zed Editor — version 5 only

- **[gald3r](https://gald3r.ai/6/reference/platforms/gald3r/)** — native engine

<!-- END: gald3r-platform-list -->

---

## Works With

gald3r doesn't just live *inside* Claude Code and Cursor — it can drive them headlessly for
autonomous pipelines, and it talks straight to your model backend of choice, local or cloud:

| Backend | What it is | Docs |
|---|---|---|
| **[Claude Code](https://gald3r.ai/6/platforms/claude/)** | Anthropic's terminal coding agent — `g-go`/`g-go-go` drive it headlessly for autonomous coding | [Platform guide](https://gald3r.ai/6/platforms/claude/) |
| **[Cursor](https://gald3r.ai/6/platforms/cursor/)** | The `cursor-agent` CLI — same headless autopilot story, one flag away | [Platform guide](https://gald3r.ai/6/platforms/cursor/) |
| **[Ollama](https://ollama.com)** | Local model runtime — `gald3r init-providers` auto-discovers every model you've pulled | [Provider docs](https://gald3r.ai/6/providers/) |
| **[LM Studio](https://lmstudio.ai)** | Local model runtime with a GGUF library and its own local server | [Provider docs](https://gald3r.ai/6/providers/) |
| **[OpenRouter](https://openrouter.ai)** | One API key, every hosted model — `openai_compat`, no adapter needed | [Provider docs](https://gald3r.ai/6/providers/) |
| **Unsloth Studio** ![NEW](https://img.shields.io/badge/NEW-orange?style=flat-square) | Built-in `unsloth` provider id, bearer-token auth, `localhost:8888/v1` by default — gald3r's first-supporter, day-one integration | [Provider docs](https://gald3r.ai/6/providers/) |

Full local + cloud provider setup: **[Models & Providers](https://gald3r.ai/6/providers/)**.

---

## Autopilot — one loop, any brain

`gald3r autopilot loop` claims work off your board, implements it, reviews it, and
repeats — unattended. Every role (coordinator / implementer / reviewer) takes an
explicit provider **and** model; nothing is silently defaulted. `--budget` caps
implementation starts, `--lanes` caps parallel implementers. Start with one lane; the three-lane examples below opt into experimental multi-coder Swarm.

**Cursor** (all three roles on Cursor's hosted Grok):

```bash
gald3r autopilot loop --budget 8 --lanes 3 --coordinator-provider cursor-agent --coordinator-model cursor-grok-4.6-high-fast --implementer-provider cursor-agent --implementer-model cursor-grok-4.6-high-fast --reviewer-provider cursor-agent --reviewer-model cursor-grok-4.6-high-fast
```

> Cursor slug caveat: `cursor-agent` doesn't validate model names — an unrecognized
> slug silently runs (and bills) against a fallback model. Probe a new slug first:
> `cursor-agent -p "reply OK" --model <slug>`.

**Claude Code** (all three roles on Anthropic):

```bash
gald3r autopilot loop --budget 8 --lanes 3 --coordinator-provider claude --coordinator-model claude-sonnet-5 --implementer-provider claude --implementer-model claude-sonnet-5 --reviewer-provider claude --reviewer-model claude-sonnet-5
```

**OpenRouter — Ox Alpha workers** (1M-context stealth model, free tier; the
coordinator role currently requires a CLI agent — expansion to every provider is
on the roadmap):

```bash
gald3r autopilot loop --budget 8 --lanes 3 --coordinator-provider claude --coordinator-model claude-sonnet-5 --implementer-provider openrouter --implementer-model stealth/ox-alpha --reviewer-provider openrouter --reviewer-model stealth/ox-alpha
```

**Ollama — Qwen 3.8 27B on your own GPU** (4-bit fits a 24 GB card; workers cost $0):

```bash
gald3r autopilot loop --budget 8 --lanes 3 --coordinator-provider claude --coordinator-model claude-sonnet-5 --implementer-provider ollama --implementer-model qwen3.8:27b --reviewer-provider ollama --reviewer-model qwen3.8:27b
```

**Ollama — Ornith 1.5 9B on your own GPU** (small, fast, fine for light lanes):

```bash
gald3r autopilot loop --budget 8 --lanes 3 --coordinator-provider claude --coordinator-model claude-sonnet-5 --implementer-provider ollama --implementer-model ornith:9b --reviewer-provider ollama --reviewer-model ornith:9b
```

**Unsloth Studio — Qwen 3.8 27B implementing, DeepSeek-V4-Flash reviewing**
(Unsloth's [Dynamic 3.0 GGUFs](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs) and
[DeepSeek-V4](https://unsloth.ai/docs/models/deepseek-v4) — match the model ids to
what your Unsloth Studio instance lists; `UNSLOTH_API_KEY` required):

```bash
gald3r autopilot loop --budget 8 --lanes 3 --coordinator-provider claude --coordinator-model claude-sonnet-5 --implementer-provider unsloth --implementer-model Qwen3.8-27B-GGUF --reviewer-provider unsloth --reviewer-model DeepSeek-V4-Flash-GGUF
```

Mix freely: a hosted frontier coordinator with local $0 workers is the
cost-efficient default. Register your endpoints once in `providers.yaml`
(`gald3r init-providers`, then `gald3r providers add`) and every example above
routes through it.

---

## The gald3r system — who does what

One product family, five pieces. ● owns it · ◐ involved in it.

| What you see | In plain terms | gald3r_core (engine) | gald3r_throne (desktop) | world_tree (cloud) | Framework (CRASH) | Longship (agent) | Docs |
|---|---|---|---|---|---|---|---|
| **Task, bug & plan tracking** | A shared project board every AI reads and writes | ● owns the verbs + database | ◐ displays it | ◐ syncs it | ◐ defines the format | | [docs](https://gald3r.ai/6/) |
| **Rules & constraint enforcement** | Always-on behavioral guardrails + your own per-project law | ● owns the checker + `constraint` verbs | | | ● ships the rule packs | | [docs](https://gald3r.ai/6/) |
| **22 retained platforms** | Cursor, Claude Code, Codex, Copilot & 18 more, from one binary | ● generates every overlay | | | ● the content itself | | [matrix](PLATFORM_SUPPORT.md) |
| **Autonomous pipelines** | `g-go` / `g-go-go` — claim, implement, verify, review, unattended | ● owns the orchestration | | | ◐ defines the playbooks | ◐ execution plane | [docs](https://gald3r.ai/6/) |
| **Desktop workbench** | A native GUI over the same brain and engine | | ● owns it | | | | [throne](https://github.com/Gald3r-Labs/gald3r_throne) |
| **Cross-project coordination** | Projects ask/order/sync with each other (WPAC) | ◐ the client | | ◐ the registry | ● the protocol | | [docs](https://gald3r.ai/6/) |
| **Live coordination backbone (Valkyrie)** | Agents message you and each other mid-run; the local brain syncs to the cloud | ◐ the `gald3r valk` connector | ◐ its inbox | ● the sync target | ◐ the ledger format | | [docs](https://gald3r.ai/6/) |
| **Cloud sync & identity** | Multi-device sync and sign-in for teams | ◐ `gald3r valk` client | | ● owns it | | | [docs](https://gald3r.ai/6/) |
| **Memory & knowledge vault** | Scoped cross-session memory (project/user/client), stash & reload for long runs, Obsidian-compatible vault | ● owns it | | ◐ sync (roadmap) | | | [docs](https://gald3r.ai/6/) |
| **Personality system** | A startup team of Norse gods voices your agents — Thor on performance, Sindri on craft, Loki on creative breakage | ◐ activation layer | ◐ shows it | | ● the persona packs | | [docs](https://gald3r.ai/6/) |
| **Skill packs** | Curated capability bundles per project type — install a pack, get its skills locked to it | ● owns `skill-pack` / `skills-lock` | | | ● the bundles | | [docs](https://gald3r.ai/6/) |
| **Third-party plugins** | Install plugins from any git repo; enable/disable per project | ● owns `gald3r plugin` | | | ◐ SKILL.md format | | [docs](https://gald3r.ai/6/) |
| **Themed reports** | Status, review, and backlog reports rendered in your chosen theme | ● the render engine | ◐ displays it | | ● theme definitions | | [docs](https://gald3r.ai/6/) |
| **Workspace-Control** | One control project governs many repos, with guarded member boundaries | ● owns it | | | ◐ the manifest format | | [docs](https://gald3r.ai/6/) |
| **Experiments framework** | Hypotheses with measurable gates and failure autopsies, tracked like code | ● owns it | | | ◐ the experiment format | | [docs](https://gald3r.ai/6/) |
| **Generated CRASH reference** | The full user-facing catalog of every command, skill, rule, agent, and hook shipped | ● generates it from source | | | ● the corpus | | [docs](https://gald3r.ai/6/) |
| **Multi-format output** | The same reports as markdown, HTML, JSON, or TOON — for humans and agents | ● owns it | | | | | [docs](https://gald3r.ai/6/) |
| **QA, review & security gates** | Deterministic validation that blocks bad state before it lands | ● owns the gates | | | ◐ the hooks that call them | | [docs](https://gald3r.ai/6/) |
| **Release & code signing** | One tag → signed binaries for all three OSes | ● owns the pipeline | | | | | [docs](https://gald3r.ai/6/) |
| **MCP server** | Other AI tools query your gald3r brain as MCP tools | ● owns it | | | | | [docs](https://gald3r.ai/6/) |

`gald3r_core`, `gald3r_throne`, and `gald3r_longship` ship publicly as compiled
binaries; `world_tree` is private — this repo carries the framework
they all serve, plus everything below.

### In the forge — honestly unfinished

Marketable, on the way, and labeled as such:

| In the forge | What it becomes | Where it lives today |
|---|---|---|
| **Marketplace** | A curated, signed plugin registry on world_tree | Design (blocked on the cloud registry); git-installed plugins work today |
| **Custom themes** | A visual editor for your own report themes | Theme definitions ship; editor in progress |
| **Scoped memory sync** | Your memory follows you across machines | Local memory shipped; cloud sync on the roadmap |

---

## What's in this repo

This repo is gald3r's **front door** — a landing page, not an install dependency:

| Path | What it is |
|---|---|
| `README.md` | This page |
| `PLATFORM_SUPPORT.md` | The full platform support matrix — with the honest gaps marked |
| `platforms/` | Per-platform reference docs — how each tool's project structure and extension surfaces actually work |
| `CHANGELOG.md` | Release history |
| `LICENSE`, `NOTICE` | License (FSL-1.1-Apache-2.0) |
| `VERSION` | Current version marker |

Everything that used to live here as file trees — the per-platform skill/command/rule
overlays and the project template — now **ships inside the binary** and is generated
by it: `gald3r platform install <platform>` writes the exact overlay for your AI tool,
always current with your binary version, on **the retained editor platforms**. One binary,
every tool, no template copies to drift.

- **The engine**: [gald3r_core](https://github.com/Gald3r-Labs/gald3r_core) (releases)
- **The docs**: [docs.gald3r.ai](https://gald3r.ai/6/)
- **The desktop app**: [gald3r_throne](https://github.com/Gald3r-Labs/gald3r_throne)
- **Contributing**: development happens in the private engine repo — see
  [gald3r_core](https://github.com/Gald3r-Labs/gald3r_core) for the public mirror.

---

## License

[FSL-1.1-Apache-2.0](LICENSE) — free to use; converts to Apache 2.0 on the same
schedule. See [NOTICE](NOTICE) for attribution.
