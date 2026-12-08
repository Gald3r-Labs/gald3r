# Choose your Gald3r integration

Gald3r 6.1.181 runs on Windows x64, Apple silicon Macs and Linux x86-64. Choose the installer for the machine that holds your project, then install a profile for each coding assistant you use there. Your terminal, desktop and editor work from the same project board. [Downloads and processor guide](https://gald3r.ai/download) · [Browse editor integrations](https://gald3r.ai/platforms)

## Start with the editor you use

- **Claude Code and Cursor** passed the end-to-end release check. Both profiles supply project rules, commands, agents, skills, hooks and access to the board through MCP.
- **Codex, Antigravity and OpenCode** ship in V6. The release roster calls for further work before full support. See each profile for the functions available today.
- **Sixteen other external profiles** ship with different combinations of features. For example, Pi uses the CLI to reach the board. Cline and GitHub Copilot have partial hook support.
- **The native Gald3r profile** reaches the engine directly. Together with the 21 external profiles, it makes up the 22 entries retained for V6.
- **Maintaining a V5 integration?** Rows marked “Version 5 only” apply to the older release. [Final V5 packages](https://gald3r.ai/download/#version-5) · [V5 manual](https://gald3r.ai/5/)

For example, from the project directory, run:

```sh
gald3r setup
gald3r platform install cursor
```

Run setup once for a new project. To connect another editor to an existing board, install its profile in the same directory. [Claude Code setup](https://gald3r.ai/6/platforms/claude/) · [Cursor setup](https://gald3r.ai/6/platforms/cursor/) · [Codex setup](https://gald3r.ai/6/platforms/codex/)

## Compare the profiles

✅ indicates an available capability, ⚠ a partial implementation, ❌ an unavailable capability and ❓ an unverified capability. Launch status records a separate end-to-end release check.


| Platform | **C**ommands | **R**ules | **A**gents | **S**kills | **H**ooks | MCP | Engine tier | Launch status |
|---|---|---|---|---|---|---|---|---|
| [aider](https://gald3r.ai/6/reference/platforms/aider/) | ⚠ | ✅ | ❌ | ❌ | ⚠ | ❌ | CLI (L1) | Version 5 only |
| [amp](https://gald3r.ai/6/reference/platforms/amp/) | ❓ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [antigravity](https://gald3r.ai/6/reference/platforms/antigravity/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [astrbot](https://gald3r.ai/6/reference/platforms/astrbot/) | ❓ | ✅ | ❌ | ❓ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [augment](https://gald3r.ai/6/reference/platforms/augment/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Version 5 only |
| [claude](https://gald3r.ai/6/reference/platforms/claude/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Verified end to end |
| [cline](https://gald3r.ai/6/reference/platforms/cline/) | ✅ | ✅ | ❌ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [codebuddy](https://gald3r.ai/6/reference/platforms/codebuddy/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [codex](https://gald3r.ai/6/reference/platforms/codex/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [continue](https://gald3r.ai/6/reference/platforms/continue/) | ✅ | ✅ | ✅ | ⚠ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [copilot](https://gald3r.ai/6/reference/platforms/copilot/) | ✅ | ✅ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [cursor](https://gald3r.ai/6/reference/platforms/cursor/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Verified end to end |
| [deepcode](https://gald3r.ai/6/reference/platforms/deepcode/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [gald3r](https://gald3r.ai/6/reference/platforms/gald3r/) | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | native (direct) | Native engine |
| [goose](https://gald3r.ai/6/reference/platforms/goose/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [hermes](https://gald3r.ai/6/reference/platforms/hermes/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [junie](https://gald3r.ai/6/reference/platforms/junie/) | ✅ | ✅ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [kilo_code](https://gald3r.ai/6/reference/platforms/kilo-code/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [kimi](https://gald3r.ai/6/reference/platforms/kimi/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [kiro](https://gald3r.ai/6/reference/platforms/kiro/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [kiro_cli](https://gald3r.ai/6/reference/platforms/kiro-cli/) | ⚠ | ✅ | ⚠ | ✅ | ⚠ | ✅ | MCP (L2) | Version 5 only |
| [mimo-code](https://gald3r.ai/6/reference/platforms/mimo/) | ✅ | ✅ | ✅ | ⚠ | ⚠ | ✅ | MCP (L2) | Retained |
| [mistral](https://gald3r.ai/6/reference/platforms/mistral/) | ⚠ | ⚠ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [openclaw](https://gald3r.ai/6/reference/platforms/openclaw/) | ⚠ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Version 5 only |
| [opencode](https://gald3r.ai/6/reference/platforms/opencode/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [openhands](https://gald3r.ai/6/reference/platforms/openhands/) | ⚠ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Version 5 only |
| [pi](https://gald3r.ai/6/reference/platforms/pi/) | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | CLI (L1) | Retained |
| [qoder](https://gald3r.ai/6/reference/platforms/qoder/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [qwen](https://gald3r.ai/6/reference/platforms/qwen/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [replit](https://gald3r.ai/6/reference/platforms/replit/) | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [roo](https://gald3r.ai/6/reference/platforms/roo/) | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [trae](https://gald3r.ai/6/reference/platforms/trae/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [void](https://gald3r.ai/6/reference/platforms/void/) | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [warp](https://gald3r.ai/6/reference/platforms/warp/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [windsurf](https://gald3r.ai/6/reference/platforms/windsurf/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [zcode](https://gald3r.ai/6/reference/platforms/zcode/) | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [zed](https://gald3r.ai/6/reference/platforms/zed/) | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Version 5 only |
| [subq](https://gald3r.ai/6/reference/platforms/subq/) | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | files-only (L0) | Version 5 only |

## How the six capabilities affect a session

| Capability | What you use it for |
| --- | --- |
| Commands | Start common workflows through the editor’s own command interface. |
| Rules | Load standing project instructions when a session begins. |
| Agents | Delegate a specialist role using native agent definitions installed for the editor. |
| Skills | Discover reusable workflows and apply them when a task calls for them. |
| Hooks | Connect editor lifecycle events to project actions. Partial coverage can mean scripts ship without a matching native event registration. |
| MCP | Call board tools through the Model Context Protocol. The engine tier shows how the profile reaches Gald3r. |

For exact installation details and current limits, open the platform name in the table. [Browse setup guides and compare capabilities](https://gald3r.ai/platforms)

