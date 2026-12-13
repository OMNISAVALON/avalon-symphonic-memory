---
name: avalon-symphonic-memory
description: >-
  Sovereign local multi-mind .qholo memory for AI agents: 4 attention shelves
  (FOCUS, PERIPHERY, HORIZON, ARCHIVE), trust tiers, hypothesis branches,
  hybrid recall, secret scrubbing, context handoff capsules, and an
  evolutionary rationale ledger. Zero cloud databases.
---

# Avalon Symphonic Memory (SMP-432)

All memory stays **100% local** in an atomic, zlib-compressed, SHAKE-256 sealed `.qholo` binary crystal (`AVALON_QHOLO_V8\0`), stored under `${PLUGIN_DATA}/symphonic_memory.qholo`. Zero external dependencies, zero cloud calls.

## Interactive Kintsugi Memory Board (`aux_pane` / `global`)

Call `smp432_memory_board({})` whenever the user wants to visually browse attention shelves, add cards, run hybrid recall, manage branches/handoff capsules, or inspect the evolutionary rationale ledger.

## Symphonic Memory Operations (`smp432_memory`)

1. `action="status"` — returns crystal path, card counts per shelf, branches, registered minds, evolution entries, and integrity seal.
2. `action="register_mind"` — register an agent or human contributor (`mind_id`, `display_name`, `mind_kind`).
3. `action="record"` — store a card with automatic secret scrubbing (`title`, `content`, `shelf`, `trust_tier`, `branch_id`, `files_touched`, `tags`).
4. `action="view"` — list cards grouped by `FOCUS`, `PERIPHERY`, `HORIZON` (and optional `ARCHIVE`).
5. `action="recall"` — hybrid search with RU/EN stemming, file anchors, trust weights, and automatic resurrection flags from `ARCHIVE`.
6. `action="create_branch"` / `"diff_branch"` / `"merge_branch"` — isolate experimental hypotheses before merging into `main`.
7. `action="xray"` — measure segment information density and duplication before storing.
8. `action="handoff"` — generate a compact, structured Handoff Capsule for continuing cleanly in a new conversation or model.
9. `action="record_evolution"` / `"select_evolution"` / `"evolution_ledger"` — record engineering attempts and enforce metric-gated selection (`ACCEPT_RETAIN` vs `REJECT_ROLLBACK`).
