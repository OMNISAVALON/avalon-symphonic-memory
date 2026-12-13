# -*- coding: utf-8 -*-
"""
Avalon Symphonic Memory (SMP-432) — Antigravity MCP App Server
==============================================================
Stdlib-only JSON-RPC 2.0 server with:
  - Resource ui://avalon-symphonic-memory/board.html (text/html;profile=mcp-app)
  - 2 clean MCP tools (visibility = ["model", "app"]):
      1. smp432_memory_board (aux_pane + global entrypoints, hideFloatingComposer=True)
      2. smp432_memory (full operational API for shelves, recall, branches, handoff, evolution)
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional

_SERVER_DIR = Path(__file__).resolve().parent
if str(_SERVER_DIR) not in sys.path:
    sys.path.insert(0, str(_SERVER_DIR))

from symphonic_memory_core import SymphonicMemoryField  # noqa: E402

BOARD_UI_URI = "ui://avalon-symphonic-memory/board.html"
VERSION = "1.0.0"

_MEMORY_INSTANCE: Optional[SymphonicMemoryField] = None


def _get_memory(data_dir: Optional[Path] = None) -> SymphonicMemoryField:
    global _MEMORY_INSTANCE
    if _MEMORY_INSTANCE is None:
        base = data_dir or (Path.home() / ".avalon_symphonic_memory")
        _MEMORY_INSTANCE = SymphonicMemoryField(Path(base) / "symphonic_memory.qholo")
    return _MEMORY_INSTANCE


TOOLS_SCHEMA: List[Dict[str, Any]] = [
    {
        "name": "smp432_memory_board",
        "title": "Avalon Symphonic Memory",
        "description": (
            "Open the interactive Kintsugi board for Avalon Symphonic Memory (SMP-432 .qholo) "
            "in the Antigravity side pane: browse 4 attention shelves, record cards with secret scrubbing, "
            "run hybrid recall, manage hypothesis branches & handoff capsules, and inspect the evolution ledger. "
            "All arguments are optional."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "branch_id": {
                    "type": "string",
                    "default": "main",
                    "description": "Optional branch to display initially.",
                },
                "include_archive": {
                    "type": "boolean",
                    "default": False,
                    "description": "Whether to include archived cards in the initial view.",
                },
            },
        },
        "_meta": {
            "ui": {
                "resourceUri": BOARD_UI_URI,
                "visibility": ["model", "app"],
            },
            "com.google.antigravity/ui": {
                "entrypoints": [
                    {
                        "type": "aux_pane",
                        "title": "Avalon Symphonic Memory",
                        "hideFloatingComposer": True,
                    },
                    {
                        "type": "global",
                        "title": "Avalon Symphonic Memory",
                    },
                ]
            },
        },
    },
    {
        "name": "smp432_memory",
        "title": "Symphonic Memory Operations",
        "description": (
            "Operate sovereign local multi-mind .qholo memory (SMP-432): "
            "status, register_mind, record, view, recall, create_branch, diff_branch, merge_branch, "
            "xray, handoff, record_evolution, select_evolution, evolution_ledger."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": [
                        "status",
                        "register_mind",
                        "record",
                        "view",
                        "recall",
                        "create_branch",
                        "diff_branch",
                        "merge_branch",
                        "xray",
                        "handoff",
                        "record_evolution",
                        "select_evolution",
                        "evolution_ledger",
                    ],
                    "default": "status",
                },
                "mind_id": {"type": "string", "default": "agent"},
                "display_name": {"type": "string"},
                "mind_kind": {"type": "string", "default": "external_mind"},
                "branch_id": {"type": "string", "default": "main"},
                "title": {"type": "string"},
                "content": {"type": "string"},
                "shelf": {"type": "string", "enum": ["FOCUS", "PERIPHERY", "HORIZON", "ARCHIVE"], "default": "FOCUS"},
                "trust_tier": {
                    "type": "string",
                    "enum": ["CREATOR_DECREE", "VERIFIED", "REJECTED_DEAD_END", "HYPOTHESIS"],
                    "default": "HYPOTHESIS",
                },
                "files_touched": {"type": "array", "items": {"type": "string"}},
                "tags": {"type": "array", "items": {"type": "string"}},
                "query": {"type": "string"},
                "top_k": {"type": "integer", "default": 5},
                "include_archive": {"type": "boolean", "default": False},
                "segments": {"type": "array", "items": {}},
                "source_mind_id": {"type": "string", "default": "agent"},
                "target_mind_id": {"type": "string", "default": "next_mind"},
                "max_chars": {"type": "integer", "default": 2400},
                "reviewer_mind_id": {"type": "string", "default": "user"},
                "drop_branch": {"type": "boolean", "default": False},
                "problem_class": {"type": "string"},
                "change_summary": {"type": "string"},
                "rationale": {"type": "string"},
                "predicted_outcome": {"type": "string"},
                "observed_outcome": {"type": "string"},
                "baseline_metrics": {"type": "object"},
                "observed_metrics": {"type": "object"},
                "higher_is_better": {"type": "object"},
                "invariant_floors": {"type": "object"},
                "eval_context": {"type": "object"},
                "evol_action": {"type": "string", "enum": ["RETAIN", "REVISE", "REPLACE", "REMOVE"], "default": "RETAIN"},
            },
        },
        "_meta": {
            "ui": {
                "visibility": ["model", "app"],
            }
        },
    },
]


def _render_board_mcp_app_html() -> str:
    env_html = os.environ.get("SMP432_APP_HTML", "").strip()
    html_path = Path(env_html) if env_html else (_SERVER_DIR / "memory_board_mcp_app.html")
    raw_html = html_path.read_text(encoding="utf-8")

    sdk_path = _SERVER_DIR / "ext_apps_sdk.js"
    sdk_script_block = ""
    if sdk_path.exists():
        sdk_js = sdk_path.read_text(encoding="utf-8")
        exp_idx = sdk_js.rfind("export{")
        if exp_idx != -1:
            exp_tail = sdk_js[exp_idx:]
            m_app = re.search(r"([A-Za-z0-9_$]+)\s+as\s+App\b", exp_tail)
            m_thm = re.search(r"([A-Za-z0-9_$]+)\s+as\s+applyDocumentTheme\b", exp_tail)
            m_vars = re.search(r"([A-Za-z0-9_$]+)\s+as\s+applyHostStyleVariables\b", exp_tail)
            if m_app:
                body_js = sdk_js[:exp_idx]
                app_v = m_app.group(1)
                thm_v = m_thm.group(1) if m_thm else "null"
                vars_v = m_vars.group(1) if m_vars else "null"
                sdk_script_block = (
                    '<script type="module">\n'
                    + body_js
                    + f"\nwindow.__SMP432_MCP_SDK__ = {{ App: {app_v}, applyDocumentTheme: {thm_v}, applyHostStyleVariables: {vars_v} }};\n"
                    + "</script>"
                )
    return raw_html.replace("<!--__SMP432_MCP_EXT_APPS_SDK_INJECT__-->", sdk_script_block)


def _dispatch_memory_op(mem: SymphonicMemoryField, args: Dict[str, Any]) -> Dict[str, Any]:
    action = str(args.get("action") or "status").strip().lower()
    br = str(args.get("branch_id") or "main").strip() or "main"

    if action == "register_mind":
        return mem.register_mind(
            str(args.get("mind_id") or ""),
            display_name=str(args.get("display_name") or args.get("mind_id") or ""),
            mind_kind=str(args.get("mind_kind") or "external_mind"),
        )
    if action == "record":
        return mem.record_card(
            title=str(args.get("title") or ""),
            content=str(args.get("content") or ""),
            shelf=str(args.get("shelf") or "FOCUS"),
            trust_tier=str(args.get("trust_tier") or "HYPOTHESIS"),
            mind_id=str(args.get("mind_id") or "agent"),
            branch_id=br,
            files_touched=args.get("files_touched"),
            tags=args.get("tags"),
        )
    if action == "view":
        return mem.get_attention_view(branch_id=br, include_archive=bool(args.get("include_archive", False)))
    if action == "recall":
        return mem.radar_recall(
            str(args.get("query") or ""),
            branch_id=br,
            files_hint=args.get("files_touched"),
            top_k=int(args.get("top_k", 5)),
        )
    if action == "create_branch":
        return mem.create_branch(
            br,
            owner_mind_id=str(args.get("mind_id") or "agent"),
            purpose=str(args.get("content") or ""),
        )
    if action == "diff_branch":
        return mem.diff_branch(br)
    if action == "merge_branch":
        return mem.merge_branch(
            br,
            reviewer_mind_id=str(args.get("reviewer_mind_id") or "user"),
            drop_branch=bool(args.get("drop_branch", False)),
        )
    if action == "xray":
        return mem.context_xray(args.get("segments") or ())
    if action == "handoff":
        return mem.build_handoff_capsule(
            args.get("segments") or (),
            source_mind_id=str(args.get("source_mind_id") or "agent"),
            target_mind_id=str(args.get("target_mind_id") or "next_mind"),
            branch_id=br,
            max_chars=int(args.get("max_chars", 2400)),
        )
    if action == "record_evolution":
        return mem.record_evolution_attempt(
            problem_class=str(args.get("problem_class") or "general"),
            title=str(args.get("title") or ""),
            change_summary=str(args.get("change_summary") or ""),
            rationale=str(args.get("rationale") or ""),
            predicted_outcome=str(args.get("predicted_outcome") or ""),
            observed_outcome=str(args.get("observed_outcome") or ""),
            baseline_metrics=args.get("baseline_metrics"),
            observed_metrics=args.get("observed_metrics"),
            eval_context=args.get("eval_context"),
            action=str(args.get("evol_action") or "RETAIN"),
            mind_id=str(args.get("mind_id") or "agent"),
            files_touched=args.get("files_touched"),
        )
    if action == "select_evolution":
        return mem.evaluate_and_select_evolution(
            problem_class=str(args.get("problem_class") or "general"),
            title=str(args.get("title") or ""),
            change_summary=str(args.get("change_summary") or ""),
            rationale=str(args.get("rationale") or ""),
            predicted_outcome=str(args.get("predicted_outcome") or ""),
            baseline_metrics=args.get("baseline_metrics") or {},
            observed_metrics=args.get("observed_metrics") or {},
            higher_is_better=args.get("higher_is_better"),
            invariant_floors=args.get("invariant_floors"),
            eval_context=args.get("eval_context"),
            mind_id=str(args.get("mind_id") or "agent"),
            files_touched=args.get("files_touched"),
        )
    if action == "evolution_ledger":
        return mem.export_evolution_ledger(problem_class=args.get("problem_class"))
    return mem.get_status()


def handle_rpc_message(msg: Dict[str, Any], *, data_dir: Optional[Path] = None) -> Optional[Dict[str, Any]]:
    if not isinstance(msg, dict):
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Request"}}

    method = str(msg.get("method") or "")
    msg_id = msg.get("id")
    is_notif = ("id" not in msg) or (msg_id is None and method.startswith("notifications/"))
    params = msg.get("params") if isinstance(msg.get("params"), dict) else {}

    if method == "initialize":
        req_proto = str(params.get("protocolVersion") or "2024-11-05")
        proto = req_proto if req_proto.startswith("202") else "2024-11-05"
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "protocolVersion": proto,
                "capabilities": {"tools": {}, "resources": {}},
                "serverInfo": {"name": "avalon-symphonic-memory", "version": VERSION},
            },
        }
    if method == "notifications/initialized" or is_notif:
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
    if method == "resources/list":
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "resources": [
                    {
                        "uri": BOARD_UI_URI,
                        "name": "Avalon Symphonic Memory Board",
                        "description": "Kintsugi multi-mind .qholo memory board: attention shelves, recall, branches, handoff capsules, and evolution ledger.",
                        "mimeType": "text/html;profile=mcp-app",
                        "_meta": {"ui": {"prefersBorder": False}},
                    }
                ]
            },
        }
    if method == "resources/read":
        uri = str(params.get("uri") or "")
        if uri == BOARD_UI_URI:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "contents": [
                        {
                            "uri": BOARD_UI_URI,
                            "mimeType": "text/html;profile=mcp-app",
                            "text": _render_board_mcp_app_html(),
                            "_meta": {"ui": {"prefersBorder": False}},
                        }
                    ]
                },
            }
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32602, "message": f"Unknown resource URI: {uri}"}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS_SCHEMA}}
    if method == "tools/call":
        t_name = str(params.get("name") or "")
        t_args = params.get("arguments") if isinstance(params.get("arguments"), dict) else {}
        mem = _get_memory(data_dir)
        try:
            if t_name == "smp432_memory_board":
                br = str(t_args.get("branch_id") or "main").strip() or "main"
                inc_arch = bool(t_args.get("include_archive", False))
                st = mem.get_status()
                vw = mem.get_attention_view(branch_id=br, include_archive=inc_arch)
                lg = mem.export_evolution_ledger()
                sc = {"success": True, "status": st, "view": vw, "evolution_ledger": lg}
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"SMP-432 Symphonic Memory ready ({st['total_cards']} cards in .qholo, branch={br})."}],
                        "structuredContent": sc,
                        "isError": False,
                    },
                }
            if t_name == "smp432_memory":
                out_m = _dispatch_memory_op(mem, t_args)
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out_m, ensure_ascii=False, indent=2)[:4000]}],
                        "structuredContent": out_m,
                        "isError": False,
                    },
                }
            return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32601, "message": f"Unknown tool: {t_name}"}}
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {"content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True},
            }

    return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def _configure_stdio_utf8() -> None:
    os.environ.setdefault("PYTHONUTF8", "1")
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _write_rpc_response(out_buf: Any, resp: Dict[str, Any], framed: bool) -> None:
    body = json.dumps(resp, ensure_ascii=False).encode("utf-8")
    if framed:
        hdr = f"Content-Length: {len(body)}\r\n\r\n".encode("ascii")
        out_buf.write(hdr + body)
    else:
        out_buf.write(body + b"\n")
    out_buf.flush()


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Avalon Symphonic Memory (SMP-432) MCP App Server")
    parser.add_argument("--data-dir", default=str(Path.home() / ".avalon_symphonic_memory"), help="Directory to store symphonic_memory.qholo")
    args = parser.parse_args(argv)
    data_dir = Path(args.data_dir)
    _get_memory(data_dir)

    _configure_stdio_utf8()
    inp = sys.stdin.buffer
    out = sys.stdout.buffer
    max_bytes = 4 * 1024 * 1024
    while True:
        line = inp.readline()
        if not line:
            break
        stripped = line.strip()
        if not stripped:
            continue
        framed = False
        payload_bytes: Optional[bytes] = None
        pre_error: Optional[Dict[str, Any]] = None
        if stripped.lower().startswith(b"content-length:"):
            framed = True
            raw_len = stripped.split(b":", 1)[1].strip()
            while True:
                hdr_line = inp.readline()
                if not hdr_line or hdr_line in (b"\r\n", b"\n"):
                    break
            try:
                length = int(raw_len)
            except ValueError:
                length = -1
            if length <= 0 or length > max_bytes:
                pre_error = {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Content-Length"}}
            else:
                payload_bytes = inp.read(length)
        else:
            payload_bytes = stripped

        if pre_error is not None:
            _write_rpc_response(out, pre_error, framed)
            continue

        try:
            msg = json.loads((payload_bytes or b"").decode("utf-8"))
        except Exception as exc:
            _write_rpc_response(
                out,
                {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}},
                framed,
            )
            continue

        real_stdout = sys.stdout
        sys.stdout = sys.stderr
        try:
            resp = handle_rpc_message(msg, data_dir=data_dir)
        finally:
            sys.stdout = real_stdout

        if resp is not None:
            _write_rpc_response(out, resp, framed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
