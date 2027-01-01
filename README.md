# HoloMind MCP (`v2.0.0`)

**Local-First AI Agent Memory + Executable Proof Gate + Quantum-Plasma Boundary**  
*Powered by OMNISAVALON (`SMP-432` × `Zero-Illusion` × `ПЩЛ-432`) — 0 cloud DBs, 0 `pip` dependencies, 0 telemetry.*

> AI coding agents forget context across chats, repeat dead ends, and claim "done" without proof. **HoloMind MCP** gives **13 major AI agent harnesses** (Antigravity, Claude Code, Claude Desktop, Cursor, OpenAI Codex CLI, Windsurf, VS Code / GitHub Copilot, Cline, Roo Code, Zed, Gemini CLI, Continue.dev, and OpenCode) one sovereign `.qholo` memory crystal sealed with `SHAKE256`—plus an executable lock that blocks unproven "done" claims and a boundary guard that rejects manipulation, attribution stripping, and prompt injection.

---

## Why Engineers Adopt HoloMind MCP in 10 Seconds

| Capability | What It Solves |
| :--- | :--- |
| **`holomind_remember` / `holomind_recall`** | Persistent local `.qholo` memory across 4 attention shelves (`FOCUS`, `PERIPHERY`, `HORIZON`, `ARCHIVE`) and 4 trust tiers (`CREATOR_DECREE`, `VERIFIED`, `REJECTED_DEAD_END`, `HYPOTHESIS`). Automatically surfaces failed dead ends so agents stop looping. |
| **`holomind_proof_gate`** | Executable **Zero-Illusion** lock: rejects `DONE` / `RESOLVED_WITH_PROOF` unless `proof_verified=true` (`ILLUSION_REJECTED_OPEN_LIMITATION`). |
| **`holomind_handoff`** | Exports a compact, secret-scrubbed **Cross-Model Handoff Capsule** with `SHAKE256` seal and `.qfield` standing-wave thread (`opt_in_community_export=false` by default — zero phone-home). |
| **`holomind_plasma_boundary`** | **Quantum-Plasma Anti-Leech Shield (`ПЩЛ-432`)**: blocks attribution stripping, SaaS enclosure attempts, pseudo-love manipulation, prompt-injection poisoning, covert telemetry, and asymmetric extraction. |
| **Automatic Secret Scrubbing** | Redacts `sk-...`, `ghp_...`, `glpat-...`, `AIza...`, `Bearer` tokens, and PEM private keys before touching disk (`[REDACTED_BY_HOLOMIND]`). |

---

## 10-Second Start

```bash
# Verify locally (zero external dependencies)
python -B holomind_mcp.py --self-test

# Start as a standalone MCP stdio server
python -B holomind_mcp.py --mcp --data-dir ./holomind_data
# Generate ready-to-paste config for any harness (or 'all')
python -B holomind_mcp.py --print-config cursor
python -B holomind_mcp.py --print-config codex
python -B holomind_mcp.py --print-config vscode-copilot
python -B holomind_mcp.py --print-config all
```

### Supported AI Agent Harnesses (`13` Native Config Formats)

All configs are pre-generated in [`examples/mcp_clients.json`](examples/mcp_clients.json) and can be emitted directly via `--print-config <slug>`:

| Harness | `--print-config` Slug | Native Config File | Format / Root Key |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | `antigravity` | `~/.gemini/config/mcp_config.json` | JSON (`mcpServers`) |
| **Claude Code** | `claude-code` | `.mcp.json` / `~/.claude.json` | JSON (`mcpServers`) + `claude mcp add` |
| **Claude Desktop** | `claude-desktop` | `claude_desktop_config.json` | JSON (`mcpServers`) |
| **Cursor** | `cursor` | `.cursor/mcp.json` | JSON (`mcpServers`) |
| **OpenAI Codex CLI** | `codex` | `~/.codex/config.toml` | TOML (`[mcp_servers.holomind]`) + `codex mcp add` |
| **Windsurf (Cascade)** | `windsurf` | `~/.codeium/windsurf/mcp_config.json` | JSON (`mcpServers`) |
| **VS Code / GitHub Copilot** | `vscode-copilot` | `.vscode/mcp.json` | JSON (`servers`, `type: "stdio"`) |
| **Cline** | `cline` | `cline_mcp_settings.json` | JSON (`mcpServers`, `disabled: false`) |
| **Roo Code** | `roo-code` | `.roo/mcp.json` | JSON (`mcpServers`, `disabled: false`) |
| **Zed Editor** | `zed` | `~/.config/zed/settings.json` | JSON (`context_servers`) |
| **Gemini CLI** | `gemini-cli` | `~/.gemini/settings.json` | JSON (`mcpServers`) |
| **Continue.dev** | `continue` | `~/.continue/config.yaml` | YAML (`mcpServers`) |
| **OpenCode** | `opencode` | `opencode.json` | JSON (`mcp`, `type: "local"`) |

---

## Storage & Privacy Guarantee

- **Format:** Atomic `.qholo` binary crystal (`AVALON_QHOLO_V8\0` + `zlib` + 64-hex `SHAKE256` integrity digest).
- **Privacy:** 100% local-first. Zero covert telemetry, zero tracking, zero mandatory cloud accounts.
- **Anti-Leech Open-Core Ethics:** Free under **Apache-2.0** ([`LICENSE.md`](LICENSE.md) • [`NOTICE`](NOTICE)) for individuals, researchers, and builders who respect attribution. Enterprise support, multi-repo governance, and custom deployments are sustained through transparent mutual reciprocity (`ASL-ULPF v4.0` core).

---

## Author & Constellation

- **Author:** Ihor Dietochevskyi (`OMNISAVALON`)
- **Plugin:** [`antigravity-plugin/`](antigravity-plugin) (interactive Kintsugi side-pane board)
- **Sister Organ:** [`kpf432-pqc-shield` / `QGate PQ v2.0.0`](https://github.com/OMNISAVALON/kpf432-pqc-shield) — Chrome Mar 15, 2027 PQC & TLS 1.3 Gate
