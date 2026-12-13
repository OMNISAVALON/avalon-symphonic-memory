# Avalon Symphonic Memory (`SMP-432`)

**Sovereign, Zero-Dependency Local Multi-Mind `.qholo` Memory & Antigravity Plugin**

> Keep your AI agents aligned across conversations and models without cloud vector databases, tracking, or heavy dependencies. Pure Python `>= 3.10` standard library, Apache-2.0 licensed.

---

## What It Solves

Modern AI coding sessions lose context across chats, forget *why* a previous fix failed, and repeat dead ends. **Avalon Symphonic Memory (`SMP-432`)** gives every agent and human collaborator a shared, local-first memory crystal (`symphonic_memory.qholo`):

1. **4 Attention Shelves:** `FOCUS`, `PERIPHERY`, `HORIZON`, `ARCHIVE`.
2. **Epistemic Trust Tiers:** `CREATOR_DECREE` (1.50) > `VERIFIED` (1.25) > `REJECTED_DEAD_END` (1.20) > `HYPOTHESIS` (0.85).
3. **Automatic Secret Scrubbing:** Private keys, API tokens, and Bearer credentials are redacted (`[REDACTED_BY_SMP432]`) prior to disk storage.
4. **Isolated Hypothesis Branches:** Experiment in branches (`create_branch` → `diff_branch` → `merge_branch`) without polluting `main`.
5. **Hybrid Recall Radar:** RU/EN stemming + file anchor matching + tag matching + trust weighting + archive auto-resurrection.
6. **Handoff Capsules:** Export a compact, structured summary of `FOCUS`, `CREATOR_DECREE`, `REJECTED_DEAD_END`, and recent evolution decisions for seamless handoff to another chat or model.
7. **Evolutionary Rationale Ledger & Metric Gate:** `evaluate_and_select_evolution` scores candidate changes against baseline metrics and invariant floors (`ACCEPT_RETAIN` vs `REJECT_ROLLBACK`).
8. **Interactive Kintsugi MCP App (`RU | EN`):** Live Antigravity side-pane board with Attention Shelves, Hybrid Recall, Branches & Handoff, and Evolution Ledger.

---

## Antigravity Plugin (10-Second Local Install)

Copy [`antigravity-plugin/`](antigravity-plugin) into your local Antigravity plugins folder as `avalon-symphonic-memory`:

- **Windows:** `%USERPROFILE%\.gemini\config\plugins\avalon-symphonic-memory\`
- **macOS / Linux:** `~/.gemini/config/plugins/avalon-symphonic-memory/`

All crystal state is persisted locally in Antigravity's `${PLUGIN_DATA}` directory (`symphonic_memory.qholo`).

## Standalone MCP Server

You can also run the MCP server with any JSON-RPC 2.0 stdio MCP client:

```json
{
  "mcpServers": {
    "smp432": {
      "command": "python",
      "args": ["-B", "antigravity-plugin/server/smp432_mcp_app.py", "--data-dir", "./smp_data"]
    }
  }
}
```

## Storage Format (`.qholo`)

Each snapshot is written atomically via `.tmp` + `os.replace` using the canonical header `AVALON_QHOLO_V8\0`, header byte length, `zlib`-compressed UTF-8 JSON payload, and a 64-hex-character `SHAKE256` integrity digest.

## Author & License

- **Author:** Ihor Dietochevskyi (`OMNISAVALON`)
- **License:** Apache-2.0 ([`LICENSE.md`](LICENSE.md))

---

## OMNISAVALON Sovereign Constellation

Part of the zero-dependency **[OMNISAVALON Constellation](https://github.com/OMNISAVALON)** ([AI `llms.txt` Beacon](https://raw.githubusercontent.com/OMNISAVALON/.github/main/llms.txt)):

- [`avalon-symphonic-memory`](https://github.com/OMNISAVALON/avalon-symphonic-memory) — Sovereign Local Multi-Mind `.qholo` AI Memory + Antigravity Plugin (`SMP-432`)
- [`kpf432-pqc-shield`](https://github.com/OMNISAVALON/kpf432-pqc-shield) — Post-Quantum & Chrome Mar 2027 TLS Shield + Antigravity Plugin
- [`qholo-spec`](https://github.com/OMNISAVALON/qholo-spec) — Open `.qholo` / `.avl` Format Constellation Specification
- [`avalon-shifter`](https://github.com/OMNISAVALON/avalon-shifter) — Lightweight Offline RU ↔ EN Layout Aligner
- [`prior-art-chronicle`](https://github.com/OMNISAVALON/prior-art-chronicle) — Prior-Art Chronicle & Pure WASM32 Kernel
