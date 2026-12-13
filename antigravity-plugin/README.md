# Avalon Symphonic Memory (`SMP-432`) — Antigravity Plugin

**Sovereign, local-first multi-mind `.qholo` memory & evolutionary rationale ledger for AI agents.**

100% Python standard library (`>= 3.10`), zero external packages, zero cloud vector databases, Apache-2.0 licensed.

## Quick Install (10 Seconds)

Copy this directory (`antigravity-plugin`) into your Antigravity plugins folder as `avalon-symphonic-memory`:

- **Windows:** `%USERPROFILE%\.gemini\config\plugins\avalon-symphonic-memory\`
- **macOS / Linux:** `~/.gemini/config/plugins/avalon-symphonic-memory/`

### Установка за 10 секунд (RU)

Скопируйте папку `antigravity-plugin` в каталог плагинов Antigravity под именем `avalon-symphonic-memory`:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\avalon-symphonic-memory\`
- **macOS / Linux:** `~/.gemini/config/plugins/avalon-symphonic-memory/`

Плагин автоматически подхватит 2 MCP-инструмента (`smp432_memory_board` и `smp432_memory`), навык `avalon-symphonic-memory` и живую Кинцуги-доску памяти в боковой панели.

## Features

- **4 Attention Shelves:** `FOCUS`, `PERIPHERY`, `HORIZON`, `ARCHIVE` (auto-resurrected on relevant recall).
- **4 Epistemic Trust Tiers:** `CREATOR_DECREE` (1.50) > `VERIFIED` (1.25) > `REJECTED_DEAD_END` (1.20) > `HYPOTHESIS` (0.85).
- **Automatic Secret Scrubbing:** Redacts PEM keys, API keys, and Bearer tokens before writing to `.qholo`.
- **Isolated Hypothesis Branches:** `create_branch` → `diff_branch` → `merge_branch`.
- **Handoff Capsules:** Transfer essential verified context & rejected dead-ends cleanly between chats and models.
- **Evolutionary Rationale Ledger:** Metric-gated selection (`ACCEPT_RETAIN` / `REJECT_ROLLBACK`) so agents remember *why* past attempts worked or failed.
- **Canonical `.qholo` Binary Crystal:** Magic header `AVALON_QHOLO_V8\0`, `zlib` compression, SHAKE-256 integrity seal, atomic writes.
