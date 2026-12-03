# Platform Support — the full platform list, with the honest gaps marked

> **One binary, every platform.** Download `gald3r` from [gald3r releases](https://github.com/Gald3r-Labs/gald3r/releases/tag/v6.0.0), run `gald3r setup` in your project, then `gald3r platform install <name>` — the binary generates the exact, always-current overlay for a retained editor.

The columns spell **C.R.A.S.H.** — **C**ommands, **R**ules, **A**gents, **S**kills, **H**ooks — plus **MCP** and engine tier (that's the "CRASH+"). This matrix is generated from the engine repo's canonical capability matrix; it deliberately marks what does **not** function today, not just what does.

Version 6 retains 22 platforms. The launch column records end-to-end verification. Capability cells on version 5 rows describe the historical integration.

Legend: ✅ available in the profile · ⚠️ partial · ❌ not supported today · ❓ untested.

| Platform | **C**ommands | **R**ules | **A**gents | **S**kills | **H**ooks | MCP | Engine tier | Launch status |
|---|---|---|---|---|---|---|---|---|
| [aider](https://docs.gald3r.ai/6/reference/platforms/aider/) | ⚠ | ✅ | ❌ | ❌ | ⚠ | ❌ | CLI (L1) | Version 5 only |
| [amp](https://docs.gald3r.ai/6/reference/platforms/amp/) | ❓ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [antigravity](https://docs.gald3r.ai/6/reference/platforms/antigravity/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [astrbot](https://docs.gald3r.ai/6/reference/platforms/astrbot/) | ❓ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [augment](https://docs.gald3r.ai/6/reference/platforms/augment/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Version 5 only |
| [claude](https://docs.gald3r.ai/6/reference/platforms/claude/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Verified end to end |
| [cline](https://docs.gald3r.ai/6/reference/platforms/cline/) | ✅ | ✅ | ❌ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [codebuddy](https://docs.gald3r.ai/6/reference/platforms/codebuddy/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [codex](https://docs.gald3r.ai/6/reference/platforms/codex/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [continue](https://docs.gald3r.ai/6/reference/platforms/continue/) | ✅ | ✅ | ✅ | ⚠ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [copilot](https://docs.gald3r.ai/6/reference/platforms/copilot/) | ✅ | ✅ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [cursor](https://docs.gald3r.ai/6/reference/platforms/cursor/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Verified end to end |
| [deepcode](https://docs.gald3r.ai/6/reference/platforms/deepcode/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [goose](https://docs.gald3r.ai/6/reference/platforms/goose/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [hermes](https://docs.gald3r.ai/6/reference/platforms/hermes/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [junie](https://docs.gald3r.ai/6/reference/platforms/junie/) | ✅ | ✅ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [kilo_code](https://docs.gald3r.ai/6/reference/platforms/kilo-code/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [kimi](https://docs.gald3r.ai/6/reference/platforms/kimi/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [kiro](https://docs.gald3r.ai/6/reference/platforms/kiro/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [kiro_cli](https://docs.gald3r.ai/6/reference/platforms/kiro-cli/) | ⚠ | ✅ | ⚠ | ✅ | ⚠ | ✅ | MCP (L2) | Version 5 only |
| [mimo-code](https://docs.gald3r.ai/6/reference/platforms/mimo/) | ✅ | ✅ | ✅ | ⚠ | ⚠ | ✅ | MCP (L2) | Retained |
| [mistral](https://docs.gald3r.ai/6/reference/platforms/mistral/) | ⚠ | ⚠ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [openclaw](https://docs.gald3r.ai/6/reference/platforms/openclaw/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [opencode](https://docs.gald3r.ai/6/reference/platforms/opencode/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [openhands](https://docs.gald3r.ai/6/reference/platforms/openhands/) | ⚠ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Version 5 only |
| [pi](https://docs.gald3r.ai/6/reference/platforms/pi/) | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | CLI (L1) | Retained |
| [qoder](https://docs.gald3r.ai/6/reference/platforms/qoder/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [qwen](https://docs.gald3r.ai/6/reference/platforms/qwen/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [replit](https://docs.gald3r.ai/6/reference/platforms/replit/) | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [roo](https://docs.gald3r.ai/6/reference/platforms/roo/) | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [trae](https://docs.gald3r.ai/6/reference/platforms/trae/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [void](https://docs.gald3r.ai/6/reference/platforms/void/) | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [warp](https://docs.gald3r.ai/6/reference/platforms/warp/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [windsurf](https://docs.gald3r.ai/6/reference/platforms/windsurf/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [zcode](https://docs.gald3r.ai/6/reference/platforms/zcode/) | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [zed](https://docs.gald3r.ai/6/reference/platforms/zed/) | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [subq](https://docs.gald3r.ai/6/reference/platforms/subq/) | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | files-only (L0) | Version 5 only |
| [gald3r](https://docs.gald3r.ai/6/reference/platforms/gald3r/) | ❌ | ❌ | — | ❌ | ❌ | ❌ | native (direct) | Native engine |

## Reading the CRASH columns

- **C — Commands** — `/g-*` / `@g-*` slash commands or the platform's equivalent.
- **R — Rules** — persistent always-apply instructions/memory for the platform.
- **A — Agents** — the `g-agnt-*` specialist agents (review, verification, QA, infrastructure) installed as that platform's native subagents/custom agents. ✅ means the install emits agent definitions in the platform's real agent format. ⚠ means something is emitted but doesn't reach the real mechanism (see the gap list). ❌ means no agent pack ships for that platform today — including several platforms with perfectly good native agent systems gald3r simply hasn't wired yet.
- **S — Skills** — `g-skl-*` skill discovery and invocation.
- **H — Hooks** — native lifecycle-hook wiring. ✅ means the install emits a real per-event registration reaching the platform's actual hook mechanism; ⚠ means hook *scripts* are delivered but registration doesn't reach the real mechanism; ❌ means nothing hook-related ships.
- **MCP** — the platform can host the gald3r MCP server (37 engine tools).
- **Engine tier** — how the deterministic engine reaches the platform: **L2 MCP** (native MCP server), **L1 CLI** (`gald3r` invoked directly), **L0 files-only** (markdown fallback). Even where a native column is ❌/⚠, the engine supplies the same behavior via MCP/CLI on nearly every platform — the *effective* readiness is higher than the native columns alone.

## The honest gaps, in one list

Tracked as tasks, not hidden:

- **Agents unwired (❌)** — codex (native TOML subagents), antigravity (dynamic subagents), cline (SDK subagents/teams), goose (native subagents), kimi (YAML sub-agent specs), hermes (`delegate_task`), warp (Oz orchestration), zed (ACP `agent_servers`) — all have real native agent systems gald3r hasn't wired. Follow-ups filed; nothing fabricated.
- **kiro_cli (Agents ⚠)** — agent files are emitted as markdown role files, not kiro-cli's real JSON custom-agent format (tracked bug).
- **cline / copilot (Hooks ⚠)** — both have a real native hook system; gald3r doesn't emit registrations for them yet. Follow-ups filed.
- **kiro_cli (Hooks ⚠)** — receives kiro's `.kiro.hook` adapter mechanically, but that adapter doesn't reach kiro-cli's real lifecycle-hook mechanism (embedded agent-config JSON `hooks` field). Follow-up filed.
- **hermes / kimi / openclaw (Hooks ❌)** — real native hook systems exist, but wiring them honestly is blocked (user-global-only config surfaces, or an unverified event mapping). Follow-ups filed.
- **roo (Hooks ❌)** — Roo Code was discontinued upstream (2026-05-15); entry kept for existing installs.
- **codebuddy / kilo_code / qoder (Agents ❓)** — agent packs are emitted, but the platform's real agent surface isn't verified yet (curated, not live-tested).

> **Retired:** `gemini` (Gemini Code Assist shut down 2026-06-18 for individual/Pro/Ultra tiers — removed entirely, no EOL row).


---
*Capability data comes from the embedded platform matrix. The launch column follows the version 6 release roster.*
