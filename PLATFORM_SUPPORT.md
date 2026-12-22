# Choose your Gald3r integration

Gald3r 6.6.35 runs on Windows x64, Apple silicon Macs and Linux x86-64. Choose the installer for the machine that holds your project, then install a profile for each coding assistant you use there. Your terminal, desktop and editor work from the same project board. [Downloads and processor guide](https://gald3r.ai/download) · [Browse editor integrations](https://gald3r.ai/platforms)

## Fully compatible platforms

These profiles passed the end-to-end release check with full Commands, Rules, Agents, Skills, Hooks, and MCP support:

- **Claude Code** (`claude`) — verified end-to-end.
- **Cursor** (`cursor`) — verified end-to-end.

**Full support rolling out next:** **Codex** (`codex`), **Antigravity** (`antigravity`), and **OpenCode** (`opencode`) ship in V6 today, with remaining native subagent packs and full end-to-end qualification following launch.

From your project directory, install Gald3r and connect your editor in two commands:

```sh
gald3r setup
gald3r platform install cursor
```

Run `gald3r setup` once per project. To connect another editor to the same board, run `gald3r platform install <name>` in the same directory. [Claude Code setup](https://gald3r.ai/6/platforms/claude/) · [Cursor setup](https://gald3r.ai/6/platforms/cursor/) · [Codex setup](https://gald3r.ai/6/platforms/codex/)

## Compare the 22 V6 profiles

✅ indicates an available capability, ⚠ a partial implementation, ❌ an unavailable capability and ❓ an unverified capability. Launch status records the separate end-to-end release check. *(The `gald3r` row represents the native engine itself rather than an editor overlay, which is why its overlay columns show ❌.)*

| Platform | **C**ommands | **R**ules | **A**gents | **S**kills | **H**ooks | MCP | Engine tier | Launch status |
|---|---|---|---|---|---|---|---|---|
| [antigravity](https://gald3r.ai/6/reference/platforms/antigravity/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [claude](https://gald3r.ai/6/reference/platforms/claude/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Verified end to end |
| [cline](https://gald3r.ai/6/reference/platforms/cline/) | ✅ | ✅ | ❌ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [codex](https://gald3r.ai/6/reference/platforms/codex/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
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
| [mimo-code](https://gald3r.ai/6/reference/platforms/mimo/) | ✅ | ✅ | ✅ | ⚠ | ⚠ | ✅ | MCP (L2) | Retained |
| [mistral](https://gald3r.ai/6/reference/platforms/mistral/) | ⚠ | ⚠ | ✅ | ✅ | ⚠ | ✅ | MCP (L2) | Retained |
| [opencode](https://gald3r.ai/6/reference/platforms/opencode/) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | MCP (L2) | Retained; full support follows launch |
| [pi](https://gald3r.ai/6/reference/platforms/pi/) | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | CLI (L1) | Retained |
| [qoder](https://gald3r.ai/6/reference/platforms/qoder/) | ✅ | ✅ | ❓ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [qwen](https://gald3r.ai/6/reference/platforms/qwen/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |
| [warp](https://gald3r.ai/6/reference/platforms/warp/) | ⚠ | ✅ | ❌ | ✅ | ❌ | ✅ | MCP (L2) | Retained |
| [windsurf](https://gald3r.ai/6/reference/platforms/windsurf/) | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | MCP (L2) | Retained |

## How the six capabilities affect a session

| Capability | What you use it for |
| --- | --- |
| Commands | Start common workflows through the editor’s own command interface. |
| Rules | Load standing project instructions when a session begins. |
| Agents | Delegate a specialist role using native agent definitions installed for the editor. |
| Skills | Discover reusable workflows and apply them when a task calls for them. |
| Hooks | Connect editor lifecycle events to project actions. Partial coverage can mean scripts ship without a matching native event registration. |
| MCP | Call board tools through the Model Context Protocol. The engine tier shows how the profile reaches Gald3r. |

*Legacy Version 5-only profiles were removed from the V6 matrix.* For exact installation details and current limits, open any platform name in the table. [Browse setup guides and compare capabilities](https://gald3r.ai/platforms)
