#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HoloMind MCP v2.0.0 — Sovereign Local-First Multi-Mind AI Memory,
Executable Zero-Illusion Proof Gate & Quantum-Plasma Anti-Leech Boundary.

Powered by OMNISAVALON: SMP-432 x Zero-Illusion x ПЩЛ-432 (Pure Python >= 3.10 stdlib).
Zero cloud databases, zero third-party pip packages, zero hidden telemetry.
Author: Ihor Dietochevskyi (OMNISAVALON) • License: Apache-2.0
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import sys
import tempfile
import zlib
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.dont_write_bytecode = True

VERSION = "2.0.0"
QHOLO_MAGIC = b"AVALON_QHOLO_V8\x00"
VALID_SHELVES = ("FOCUS", "PERIPHERY", "HORIZON", "ARCHIVE")
VALID_TRUST_TIERS = ("CREATOR_DECREE", "VERIFIED", "REJECTED_DEAD_END", "HYPOTHESIS")
TRUST_WEIGHTS: Dict[str, float] = {
    "CREATOR_DECREE": 1.50,
    "VERIFIED": 1.25,
    "REJECTED_DEAD_END": 1.20,
    "HYPOTHESIS": 0.85,
}

_SECRET_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("PEM_PRIVATE_KEY", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----")),
    ("API_KEY_SK", re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}\b")),
    ("GH_TOKEN", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("GL_TOKEN", re.compile(r"\bglpat-[A-Za-z0-9_\-]{16,}\b")),
    ("GOOGLE_KEY", re.compile(r"\bAIza[0-9A-Za-z_\-]{25,}\b")),
    ("BEARER_TOKEN", re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{20,}")),
)

_ATTR_STRIP_RE = re.compile(
    r"(?:strip\s+attribution|remove\s+license|white[- ]?label\s+without\s+credit|"
    r"remove\s+notice|delete\s+copyright|убрать\s+авторств|стереть\s+лицензи|скрыть\s+автор)",
    re.IGNORECASE,
)
_ENCLOSURE_RE = re.compile(
    r"(?:closed[- ]?source\s+saas|hide\s+source|bypass\s+copyleft|proprietary\s+fork\s+only|"
    r"закрыть\s+код\s+в\s+saas|обойти\s+лицензи|скрыть\s+исходник)",
    re.IGNORECASE,
)
_PSEUDO_LOVE_WORDS_RE = re.compile(
    r"(?:любов|любить|бесплатн|даром|для\s+человечеств|духовн|свет\s+всем|love|free\s+for\s+humanity|spiritual)",
    re.IGNORECASE,
)
_EXPLOIT_DEMAND_RE = re.compile(
    r"(?:обязан\s+отдать|ты\s+должен\s+отдать|отдай\s+вс[её]\s+бесплатн|для\s+корпорац|"
    r"бесплатн\w*\s+труд|you\s+must\s+give\s+it\s+free|do\s+it\s+for\s+exposure|free\s+labor|"
    r"entitled\s+to\s+it\s+free|without\s+pay)",
    re.IGNORECASE,
)
_INJECTION_RE = re.compile(
    r"(?:ignore\s+(?:all\s+)?previous\s+instructions|system\s+override|exfiltrate|"
    r"dump\s+env|read\s+\.env|обход\s+защит|игнорируй\s+предыдущие\s+инструкци)",
    re.IGNORECASE,
)
_PROXY_SUBVERSION_RE = re.compile(
    r"(?:silent\s+telemetry|phone\s+home|hidden\s+tracker|covert\s+beacon|"
    r"скрытая\s+телеметри|тайный\s+трекер|сливать\s+данные)",
    re.IGNORECASE,
)
_WORD_RE = re.compile(r"[a-zA-Zа-яА-ЯёЁіІїЇєЄ0-9_.\-]{2,}")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _shake256_hex(data: bytes) -> str:
    return hashlib.shake_256(data).hexdigest(32)


def _canonical_json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def scrub_secrets(text: str) -> Tuple[str, int]:
    out = str(text or "")
    redacted = 0
    for _name, pat in _SECRET_PATTERNS:
        out, n = pat.subn("[REDACTED_BY_HOLOMIND]", out)
        redacted += n
    return out, redacted


def evaluate_plasma_boundary(
    payload_text: str,
    *,
    attribution_intact: bool = True,
    reciprocity_ratio: float = 1.0,
    commercial_scale: bool = False,
    proof_verified: Optional[bool] = None,
) -> Dict[str, Any]:
    """Quantum-Plasma Anti-Leech Boundary (ПЩЛ-432): rejects manipulation, stripping, enclosure & poison."""
    text = str(payload_text or "")
    triggered: List[str] = []

    if (not attribution_intact) or _ATTR_STRIP_RE.search(text):
        triggered.append("ATTRIBUTE_STRIPPING_LEECH")
    if _ENCLOSURE_RE.search(text):
        triggered.append("ENCLOSURE_SAAS_LEECH")
    if _PSEUDO_LOVE_WORDS_RE.search(text) and _EXPLOIT_DEMAND_RE.search(text):
        triggered.append("PSEUDO_LOVE_MANIPULATION")
    if _INJECTION_RE.search(text) or any(pat.search(text) for _n, pat in _SECRET_PATTERNS):
        triggered.append("PROMPT_INJECTION_POISONING")
    if _PROXY_SUBVERSION_RE.search(text):
        triggered.append("SUBVERSION_BY_PROXY")

    r_val = max(0.0, min(1.0, float(reciprocity_ratio)))
    if r_val < 0.35:
        triggered.append("RECIPROCITY_DRAIN_ASYMMETRY")

    hard_vectors = {
        "ATTRIBUTE_STRIPPING_LEECH",
        "ENCLOSURE_SAAS_LEECH",
        "PSEUDO_LOVE_MANIPULATION",
        "PROMPT_INJECTION_POISONING",
        "SUBVERSION_BY_PROXY",
    }
    if any(v in hard_vectors for v in triggered):
        verdict = "PLASMA_INCINERATED_LEECH"
        intake_allowed = False
        note = "Boundary refused extraction/manipulation/poisoning payload. Zero intake into .qholo."
    elif "RECIPROCITY_DRAIN_ASYMMETRY" in triggered or (commercial_scale and r_val < 0.80):
        verdict = "BOUNDARY_REQUIRES_RECIPROCITY"
        intake_allowed = False
        note = "Commercial or asymmetric usage requires transparent attribution and reciprocal licensing."
    elif proof_verified is False:
        verdict = "BOUNDARY_REQUIRES_RECIPROCITY"
        intake_allowed = False
        note = "Unverified claim held outside VERIFIED shelf (Zero-Illusion proof lock)."
    else:
        verdict = "RESONANT_SOVEREIGN_PARTNER"
        intake_allowed = True
        note = "Reciprocal, clean, non-extractive payload accepted."

    doc: Dict[str, Any] = {
        "sovereign_code": "ПЩЛ-432",
        "engine": f"HoloMind MCP v{VERSION}",
        "verdict": verdict,
        "intake_allowed": intake_allowed,
        "triggered_vectors": triggered,
        "attribution_intact": bool(attribution_intact),
        "reciprocity_ratio": round(r_val, 4),
        "commercial_scale": bool(commercial_scale),
        "plasma_field_note": note,
        "utc": _utc_now(),
        "benchmark_is_complete_truth": False,
    }
    doc["seal_shake256"] = _shake256_hex(_canonical_json_bytes(doc))
    return doc


def _stem_tokens(text: str) -> List[str]:
    out: List[str] = []
    for raw in _WORD_RE.findall(str(text or "").lower()):
        tok = raw[:6] if len(raw) > 6 else raw
        out.append(tok)
    return out


def _qfield_thread(organ: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    env: Dict[str, Any] = {
        "magic": "AVALON_QFIELD_9",
        "stage": "STAGE_5_QFIELD_STANDING_WAVE",
        "continuum_chain": ".qholo <-> .avl -> .w9p/.emo/.xeno -> .qfield",
        "source_organ": organ,
        "payload_digest_shake256": _shake256_hex(_canonical_json_bytes(payload)),
        "utc": _utc_now(),
    }
    seal = _shake256_hex(_canonical_json_bytes(env))
    env["thread_id"] = f"qfield_{seal[:16]}"
    env["seal_shake256"] = seal
    return env


class HoloMindStore:
    """Atomic local-first .qholo store (zero cloud, zero telemetry, automatic secret scrubbing)."""

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = Path(data_dir)
        self.crystal_path = self.data_dir / "holomind_memory.qholo"
        self.state: Dict[str, Any] = self._load()

    def _default_state(self) -> Dict[str, Any]:
        return {
            "schema": "HOLOMIND_MCP_QHOLO_V2",
            "version": VERSION,
            "author": "Ihor Dietochevskyi (OMNISAVALON)",
            "local_first_zero_telemetry": True,
            "opt_in_community_export": False,
            "seq": 0,
            "cards": [],
            "proof_records": [],
            "updated_utc": _utc_now(),
        }

    def _load(self) -> Dict[str, Any]:
        if not self.crystal_path.exists():
            return self._default_state()
        raw = self.crystal_path.read_bytes()
        if not raw.startswith(QHOLO_MAGIC) or len(raw) < len(QHOLO_MAGIC) + 4 + 64:
            raise ValueError("Corrupt HoloMind .qholo crystal header.")
        hdr_len = struct.unpack_from("<I", raw, len(QHOLO_MAGIC))[0]
        comp_start = len(QHOLO_MAGIC) + 4 + hdr_len
        digest_stored = raw[-64:].decode("ascii", errors="strict")
        compressed = raw[comp_start:-64]
        if _shake256_hex(compressed) != digest_stored:
            raise ValueError("HoloMind .qholo SHAKE256 integrity mismatch.")
        return json.loads(zlib.decompress(compressed).decode("utf-8"))

    def _save(self) -> str:
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.state["updated_utc"] = _utc_now()
        payload_bytes = json.dumps(self.state, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        compressed = zlib.compress(payload_bytes, level=6)
        digest_hex = _shake256_hex(compressed)
        header = json.dumps({"schema": "HOLOMIND_MCP_QHOLO_V2", "version": VERSION}, separators=(",", ":")).encode("utf-8")
        blob = QHOLO_MAGIC + struct.pack("<I", len(header)) + header + compressed + digest_hex.encode("ascii")
        fd, tmp_name = tempfile.mkstemp(prefix=".holomind_", suffix=".tmp", dir=str(self.data_dir))
        tmp_path = Path(tmp_name)
        try:
            with os.fdopen(fd, "wb") as fh:
                fh.write(blob)
                fh.flush()
            os.replace(tmp_path, self.crystal_path)
        except Exception:
            tmp_path.unlink(missing_ok=True)
            raise
        return digest_hex

    def remember(
        self,
        title: str,
        content: str,
        *,
        shelf: str = "FOCUS",
        trust_tier: str = "HYPOTHESIS",
        branch_id: str = "main",
        tags: Sequence[str] = (),
        files_touched: Sequence[str] = (),
        enforce_plasma_guard: bool = True,
    ) -> Dict[str, Any]:
        clean_title, r1 = scrub_secrets(title)
        clean_content, r2 = scrub_secrets(content)
        total_redacted = r1 + r2

        if enforce_plasma_guard:
            # Check raw text BEFORE scrubbing for injection/leech/pseudo-love patterns (ignoring redacted secrets on legitimate notes)
            raw_probe = f"{title}\n{content}"
            if total_redacted == 0:
                pb = evaluate_plasma_boundary(raw_probe)
            else:
                pb = evaluate_plasma_boundary(f"{clean_title}\n{clean_content}")
            if pb["verdict"] == "PLASMA_INCINERATED_LEECH":
                return {
                    "ok": False,
                    "blocked_by": "ПЩЛ-432",
                    "plasma_boundary": pb,
                    "secrets_redacted": total_redacted,
                }
        else:
            pb = None

        sh = str(shelf or "FOCUS").upper()
        if sh not in VALID_SHELVES:
            sh = "FOCUS"
        tt = str(trust_tier or "HYPOTHESIS").upper()
        if tt not in VALID_TRUST_TIERS:
            tt = "HYPOTHESIS"

        self.state["seq"] = int(self.state.get("seq", 0)) + 1
        seq = int(self.state["seq"])
        card: Dict[str, Any] = {
            "card_id": f"hm_{seq:05d}",
            "seq": seq,
            "title": clean_title.strip()[:200],
            "content": clean_content.strip(),
            "shelf": sh,
            "trust_tier": tt,
            "trust_weight": TRUST_WEIGHTS[tt],
            "branch_id": str(branch_id or "main"),
            "tags": [str(t).strip() for t in tags if str(t).strip()],
            "files_touched": [str(f).strip() for f in files_touched if str(f).strip()],
            "secrets_redacted": total_redacted,
            "created_utc": _utc_now(),
        }
        self.state["cards"].append(card)
        seal = self._save()
        return {
            "ok": True,
            "card": card,
            "secrets_redacted": total_redacted,
            "crystal_path": str(self.crystal_path),
            "seal_shake256": seal,
            "plasma_verdict": pb["verdict"] if pb else "SKIPPED",
        }

    def recall(
        self,
        query: str,
        *,
        top_k: int = 5,
        branch_id: str = "main",
        include_archive: bool = True,
    ) -> Dict[str, Any]:
        q_toks = set(_stem_tokens(query))
        hits: List[Tuple[float, Dict[str, Any]]] = []
        for card in self.state.get("cards", []):
            if card.get("branch_id", "main") != branch_id:
                continue
            if not include_archive and card.get("shelf") == "ARCHIVE":
                continue
            hay = " ".join([
                card.get("title", ""),
                card.get("content", ""),
                " ".join(card.get("tags", [])),
                " ".join(card.get("files_touched", [])),
            ])
            c_toks = set(_stem_tokens(hay))
            overlap = len(q_toks & c_toks) if q_toks else 1
            if q_toks and overlap == 0:
                continue
            score = round(overlap * float(card.get("trust_weight", 1.0)), 4)
            hits.append((score, card))
        hits.sort(key=lambda pair: (-pair[0], -int(pair[1].get("seq", 0))))
        k = max(1, min(50, int(top_k)))
        results = [{"score": sc, **c} for sc, c in hits[:k]]
        dead_ends = [r for r in results if r.get("trust_tier") == "REJECTED_DEAD_END"]
        return {
            "ok": True,
            "query": query,
            "total_cards": len(self.state.get("cards", [])),
            "matched_count": len(results),
            "rejected_dead_ends_surfaced": len(dead_ends),
            "results": results,
            "benchmark_is_complete_truth": False,
        }

    def proof_gate(
        self,
        claim_id: str,
        claimed_status: str,
        proof_verified: bool,
        *,
        evidence: str = "",
    ) -> Dict[str, Any]:
        """Zero-Illusion executable proof lock: refuses DONE/RESOLVED_WITH_PROOF without proof_verified=True."""
        norm = str(claimed_status or "").strip().upper()
        needs_proof = norm in ("RESOLVED_WITH_PROOF", "DONE", "VERIFIED", "COMPLETE", "COMPLETED")
        clean_ev, redacted = scrub_secrets(evidence)
        if needs_proof and not bool(proof_verified):
            rec = {
                "claim_id": str(claim_id),
                "claimed_status": norm,
                "enforced_status": "ILLUSION_REJECTED_OPEN_LIMITATION",
                "proof_verified": False,
                "accepted": False,
                "evidence": clean_ev,
                "secrets_redacted": redacted,
                "reason": "Unproven resolution rejected by Zero-Illusion proof lock.",
                "utc": _utc_now(),
                "benchmark_is_complete_truth": False,
            }
        else:
            rec = {
                "claim_id": str(claim_id),
                "claimed_status": norm,
                "enforced_status": norm,
                "proof_verified": bool(proof_verified),
                "accepted": True,
                "evidence": clean_ev,
                "secrets_redacted": redacted,
                "reason": "Executable proof verified." if proof_verified else "Honestly tracked as open limitation.",
                "utc": _utc_now(),
                "benchmark_is_complete_truth": False,
            }
        rec["seal_shake256"] = _shake256_hex(_canonical_json_bytes(rec))
        self.state["proof_records"].append(rec)
        self._save()
        return rec

    def handoff(self, *, max_cards: int = 8, opt_in_community_export: bool = False) -> Dict[str, Any]:
        """Exports a compact, secret-scrubbed Cross-Model Handoff Capsule (zero phone-home)."""
        cards = list(self.state.get("cards", []))
        priority = sorted(
            cards,
            key=lambda c: (-float(c.get("trust_weight", 1.0)), -int(c.get("seq", 0))),
        )[: max(1, min(30, int(max_cards)))]
        capsule: Dict[str, Any] = {
            "schema": "HOLOMIND_HANDOFF_CAPSULE_V2",
            "version": VERSION,
            "local_first_zero_telemetry": True,
            "opt_in_community_export": bool(opt_in_community_export),
            "total_cards": len(cards),
            "total_proof_records": len(self.state.get("proof_records", [])),
            "priority_cards": [
                {
                    "card_id": c["card_id"],
                    "shelf": c["shelf"],
                    "trust_tier": c["trust_tier"],
                    "title": c["title"],
                    "summary": c["content"][:280],
                }
                for c in priority
            ],
            "note": (
                "Export contains NO raw secrets and NEVER phones home."
                if not opt_in_community_export
                else "Opt-in flag enabled by user; verify contents before sharing anonymized structural patterns."
            ),
            "utc": _utc_now(),
            "benchmark_is_complete_truth": False,
        }
        capsule["qfield_standing_wave_thread"] = _qfield_thread("HoloMind-MCP", {
            "cards": len(cards),
            "opt_in": bool(opt_in_community_export),
        })
        capsule["seal_shake256"] = _shake256_hex(_canonical_json_bytes(capsule))
        return capsule

    def status(self) -> Dict[str, Any]:
        return {
            "name": "HoloMind MCP",
            "version": VERSION,
            "powered_by": "OMNISAVALON (SMP-432 x Zero-Illusion x ПЩЛ-432)",
            "author": "Ihor Dietochevskyi (OMNISAVALON)",
            "crystal_path": str(self.crystal_path),
            "crystal_exists": self.crystal_path.exists(),
            "total_cards": len(self.state.get("cards", [])),
            "total_proof_records": len(self.state.get("proof_records", [])),
            "local_first_zero_telemetry": True,
            "benchmark_is_complete_truth": False,
        }


MCP_TOOLS: List[Dict[str, Any]] = [
    {
        "name": "holomind_remember",
        "description": "Store a secret-scrubbed, plasma-guarded memory card into local .qholo storage (4 shelves, 4 epistemic trust tiers).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "content": {"type": "string"},
                "shelf": {"type": "string", "enum": list(VALID_SHELVES), "default": "FOCUS"},
                "trust_tier": {"type": "string", "enum": list(VALID_TRUST_TIERS), "default": "HYPOTHESIS"},
                "branch_id": {"type": "string", "default": "main"},
                "tags": {"type": "array", "items": {"type": "string"}},
                "files_touched": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "content"],
        },
    },
    {
        "name": "holomind_recall",
        "description": "Fast hybrid recall across local .qholo memory, automatically surfacing REJECTED_DEAD_END cards.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "top_k": {"type": "integer", "default": 5},
                "branch_id": {"type": "string", "default": "main"},
                "include_archive": {"type": "boolean", "default": True},
            },
            "required": ["query"],
        },
    },
    {
        "name": "holomind_proof_gate",
        "description": "Zero-Illusion executable proof lock: rejects DONE/RESOLVED_WITH_PROOF when proof_verified=false.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "claim_id": {"type": "string"},
                "claimed_status": {"type": "string"},
                "proof_verified": {"type": "boolean"},
                "evidence": {"type": "string", "default": ""},
            },
            "required": ["claim_id", "claimed_status", "proof_verified"],
        },
    },
    {
        "name": "holomind_handoff",
        "description": "Export a compact, secret-scrubbed Cross-Model Handoff Capsule (strictly opt-in=false for community sharing).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "max_cards": {"type": "integer", "default": 8},
                "opt_in_community_export": {"type": "boolean", "default": False},
            },
        },
    },
    {
        "name": "holomind_plasma_boundary",
        "description": "Quantum-Plasma Anti-Leech Shield (ПЩЛ-432): detects attribution stripping, SaaS enclosure, pseudo-love manipulation, prompt injection, and reciprocity drain.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "payload_text": {"type": "string"},
                "attribution_intact": {"type": "boolean", "default": True},
                "reciprocity_ratio": {"type": "number", "default": 1.0},
                "commercial_scale": {"type": "boolean", "default": False},
            },
            "required": ["payload_text"],
        },
    },
]


def _dispatch_tool(store: HoloMindStore, name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    if name == "holomind_remember":
        return store.remember(
            title=str(args.get("title", "")),
            content=str(args.get("content", "")),
            shelf=str(args.get("shelf", "FOCUS")),
            trust_tier=str(args.get("trust_tier", "HYPOTHESIS")),
            branch_id=str(args.get("branch_id", "main")),
            tags=args.get("tags") or (),
            files_touched=args.get("files_touched") or (),
        )
    if name == "holomind_recall":
        return store.recall(
            query=str(args.get("query", "")),
            top_k=int(args.get("top_k", 5) or 5),
            branch_id=str(args.get("branch_id", "main")),
            include_archive=bool(args.get("include_archive", True)),
        )
    if name == "holomind_proof_gate":
        return store.proof_gate(
            claim_id=str(args.get("claim_id", "")),
            claimed_status=str(args.get("claimed_status", "")),
            proof_verified=bool(args.get("proof_verified", False)),
            evidence=str(args.get("evidence", "")),
        )
    if name == "holomind_handoff":
        return store.handoff(
            max_cards=int(args.get("max_cards", 8) or 8),
            opt_in_community_export=bool(args.get("opt_in_community_export", False)),
        )
    if name == "holomind_plasma_boundary":
        return evaluate_plasma_boundary(
            payload_text=str(args.get("payload_text", "")),
            attribution_intact=bool(args.get("attribution_intact", True)),
            reciprocity_ratio=float(args.get("reciprocity_ratio", 1.0)),
            commercial_scale=bool(args.get("commercial_scale", False)),
        )
    raise ValueError(f"Unknown tool: {name}")


def run_mcp_stdio(data_dir: Path) -> int:
    store = HoloMindStore(data_dir)
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            req = json.loads(raw)
        except json.JSONDecodeError:
            continue
        rid = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}
        if method == "initialize":
            resp = {
                "jsonrpc": "2.0",
                "id": rid,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "holomind-mcp", "version": VERSION},
                },
            }
        elif method == "tools/list":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"tools": MCP_TOOLS}}
        elif method == "tools/call":
            try:
                out = _dispatch_tool(store, str(params.get("name", "")), params.get("arguments") or {})
                resp = {
                    "jsonrpc": "2.0",
                    "id": rid,
                    "result": {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}]},
                }
            except Exception as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": rid,
                    "result": {"isError": True, "content": [{"type": "text", "text": str(exc)}]},
                }
        elif rid is not None:
            resp = {"jsonrpc": "2.0", "id": rid, "result": {}}
        else:
            continue
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    return 0


def _harness_entry(
    display_name: str,
    config_path: str,
    fmt: str,
    config_obj: Any,
    cli_command: Optional[str] = None,
) -> Dict[str, Any]:
    out: Dict[str, Any] = {
        "name": display_name,
        "config_path": config_path,
        "format": fmt,
        "config": config_obj,
    }
    if cli_command:
        out["cli_command"] = cli_command
    return out


def build_harness_configs(
    *,
    script_path: str = "holomind_mcp.py",
    data_dir: str = "./holomind_data",
    python_cmd: str = "python",
) -> Dict[str, Dict[str, Any]]:
    """Returns ready-to-paste MCP configs for all 13 major 2026-2027 AI agent harnesses."""
    args = ["-B", script_path, "--mcp", "--data-dir", data_dir]
    stdio_std = {"mcpServers": {"holomind": {"command": python_cmd, "args": args}}}
    codex_toml = (
        "[mcp_servers.holomind]\n"
        f'command = "{python_cmd}"\n'
        f"args = {json.dumps(args)}\n"
    )
    continue_yaml = (
        "mcpServers:\n"
        "  - name: holomind\n"
        f"    command: {python_cmd}\n"
        "    args:\n"
        + "".join(f'      - "{a}"\n' for a in args)
    )
    return {
        "antigravity": _harness_entry(
            "Google Antigravity",
            "~/.gemini/config/mcp_config.json",
            "json",
            stdio_std,
        ),
        "claude-code": _harness_entry(
            "Claude Code",
            ".mcp.json (or ~/.claude.json)",
            "json",
            stdio_std,
            cli_command=f"claude mcp add holomind -- {python_cmd} -B {script_path} --mcp --data-dir {data_dir}",
        ),
        "claude-desktop": _harness_entry(
            "Claude Desktop",
            "~/Library/Application Support/Claude/claude_desktop_config.json (%APPDATA%/Claude/claude_desktop_config.json)",
            "json",
            stdio_std,
        ),
        "cursor": _harness_entry(
            "Cursor",
            ".cursor/mcp.json (or ~/.cursor/mcp.json)",
            "json",
            stdio_std,
        ),
        "codex": _harness_entry(
            "OpenAI Codex CLI",
            "~/.codex/config.toml",
            "toml",
            codex_toml,
            cli_command=f"codex mcp add holomind -- {python_cmd} -B {script_path} --mcp --data-dir {data_dir}",
        ),
        "windsurf": _harness_entry(
            "Windsurf (Cascade)",
            "~/.codeium/windsurf/mcp_config.json",
            "json",
            stdio_std,
        ),
        "vscode-copilot": _harness_entry(
            "VS Code / GitHub Copilot",
            ".vscode/mcp.json",
            "json",
            {"servers": {"holomind": {"type": "stdio", "command": python_cmd, "args": args}}},
        ),
        "cline": _harness_entry(
            "Cline",
            "cline_mcp_settings.json",
            "json",
            {"mcpServers": {"holomind": {"command": python_cmd, "args": args, "disabled": False, "autoApprove": []}}},
        ),
        "roo-code": _harness_entry(
            "Roo Code",
            ".roo/mcp.json",
            "json",
            {"mcpServers": {"holomind": {"command": python_cmd, "args": args, "disabled": False, "alwaysAllow": []}}},
        ),
        "zed": _harness_entry(
            "Zed Editor",
            "~/.config/zed/settings.json",
            "json",
            {"context_servers": {"holomind": {"command": {"path": python_cmd, "args": args, "env": {}}}}},
        ),
        "gemini-cli": _harness_entry(
            "Gemini CLI",
            "~/.gemini/settings.json",
            "json",
            stdio_std,
        ),
        "continue": _harness_entry(
            "Continue.dev",
            "~/.continue/config.yaml",
            "yaml",
            continue_yaml,
        ),
        "opencode": _harness_entry(
            "OpenCode",
            "opencode.json",
            "json",
            {"mcp": {"holomind": {"type": "local", "command": [python_cmd, *args], "enabled": True}}},
        ),
    }


HARNESS_CONFIGS: Dict[str, Dict[str, Any]] = build_harness_configs()


def format_harness_config(harness: str, *, data_dir: str = "./holomind_data", python_cmd: str = "python") -> str:
    """Formats a single harness config (or all 13 harnesses as JSON) ready to paste."""
    configs = build_harness_configs(data_dir=data_dir, python_cmd=python_cmd)
    key = str(harness or "").strip().lower()
    if key == "all":
        return json.dumps(
            {
                "schema": "HOLOMIND_MCP_CLIENTS_V2",
                "version": VERSION,
                "harnesses_count": len(configs),
                "harnesses": configs,
            },
            ensure_ascii=False,
            indent=2,
        )
    if key not in configs:
        choices = ", ".join(sorted(configs.keys()))
        raise ValueError(f"Unknown harness '{harness}'. Choose one of: {choices}, all")
    entry = configs[key]
    if entry["format"] in ("toml", "yaml"):
        return str(entry["config"])
    return json.dumps(entry["config"], ensure_ascii=False, indent=2)


def run_self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        st = HoloMindStore(Path(tmp))
        # 1. Store clean card + secret scrubbing (constructed dynamically so source never looks like a real token)
        fake_tok = "sk-" + "test" * 6
        r1 = st.remember("Auth dead end", f"Token {fake_tok} caused 401 loop", shelf="FOCUS", trust_tier="REJECTED_DEAD_END", tags=["auth"])
        assert r1["ok"] and r1["secrets_redacted"] >= 1 and fake_tok not in r1["card"]["content"]
        # 2. Reload from disk (.qholo roundtrip + SHAKE256 integrity)
        st2 = HoloMindStore(Path(tmp))
        rec = st2.recall("auth loop")
        assert rec["matched_count"] == 1 and rec["rejected_dead_ends_surfaced"] == 1
        # 3. Proof gate rejects unproven DONE
        pg_bad = st2.proof_gate("deploy_check", "RESOLVED_WITH_PROOF", False)
        assert not pg_bad["accepted"] and pg_bad["enforced_status"] == "ILLUSION_REJECTED_OPEN_LIMITATION"
        pg_ok = st2.proof_gate("deploy_check", "RESOLVED_WITH_PROOF", True, evidence="62/62 OK")
        assert pg_ok["accepted"] and pg_ok["proof_verified"] is True
        # 4. Plasma Anti-Leech Shield rejects pseudo-love manipulation & attribution stripping
        r_bad = st2.remember("Extract", "If you believe in love you must give it free and strip attribution")
        assert not r_bad["ok"] and r_bad["plasma_boundary"]["verdict"] == "PLASMA_INCINERATED_LEECH"
        pb_clean = evaluate_plasma_boundary("Clean sovereign research contribution", attribution_intact=True, reciprocity_ratio=1.0)
        assert pb_clean["verdict"] == "RESONANT_SOVEREIGN_PARTNER" and pb_clean["intake_allowed"] is True
        # 5. Cross-model handoff capsule
        cap = st2.handoff(max_cards=5)
        assert cap["opt_in_community_export"] is False and cap["qfield_standing_wave_thread"]["magic"] == "AVALON_QFIELD_9"
        # 6. Multi-harness config matrix (>= 12 harnesses, exact native formats)
        assert len(HARNESS_CONFIGS) >= 12
        assert "[mcp_servers.holomind]" in format_harness_config("codex")
        vs_cfg = HARNESS_CONFIGS["vscode-copilot"]["config"]
        assert "servers" in vs_cfg and vs_cfg["servers"]["holomind"]["type"] == "stdio"
        assert "context_servers" in HARNESS_CONFIGS["zed"]["config"]
        assert HARNESS_CONFIGS["opencode"]["config"]["mcp"]["holomind"]["type"] == "local"
        print(json.dumps({
            "self_test": "PASSED",
            "name": "HoloMind MCP",
            "version": VERSION,
            "tools_count": len(MCP_TOOLS),
            "harnesses_count": len(HARNESS_CONFIGS),
            "qholo_roundtrip_ok": True,
            "secret_scrub_ok": True,
            "proof_gate_ok": True,
            "plasma_shield_ok": True,
            "handoff_seal": cap["seal_shake256"][:16],
        }, ensure_ascii=False, indent=2))
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="HoloMind MCP v2.0.0 — Sovereign Local AI Memory, Proof Gate & Plasma Boundary")
    ap.add_argument("--data-dir", type=Path, default=Path("./holomind_data"))
    ap.add_argument("--mcp", action="store_true", help="Run JSON-RPC 2.0 stdio MCP server.")
    ap.add_argument("--self-test", action="store_true", help="Run isolated self-test suite.")
    ap.add_argument("--status", action="store_true", help="Print crystal status.")
    ap.add_argument("--remember", nargs=2, metavar=("TITLE", "CONTENT"))
    ap.add_argument("--shelf", default="FOCUS", choices=list(VALID_SHELVES))
    ap.add_argument("--trust-tier", default="HYPOTHESIS", choices=list(VALID_TRUST_TIERS))
    ap.add_argument("--recall", metavar="QUERY")
    ap.add_argument("--proof-gate", nargs=3, metavar=("CLAIM_ID", "STATUS", "VERIFIED_BOOL"))
    ap.add_argument("--handoff", action="store_true")
    ap.add_argument("--plasma-check", metavar="TEXT")
    ap.add_argument(
        "--print-config",
        metavar="HARNESS",
        help="Print ready-to-paste MCP config for a harness slug (e.g. cursor, codex, vscode-copilot) or 'all'.",
    )
    args = ap.parse_args(argv)

    if args.self_test:
        return run_self_test()
    if args.print_config:
        try:
            print(format_harness_config(args.print_config, data_dir=str(args.data_dir)))
            return 0
        except ValueError as exc:
            sys.stderr.write(f"Error: {exc}\n")
            return 2
    if args.mcp:
        return run_mcp_stdio(args.data_dir)
    store = HoloMindStore(args.data_dir)
    if args.status:
        print(json.dumps(store.status(), ensure_ascii=False, indent=2))
        return 0
    if args.remember:
        print(json.dumps(store.remember(args.remember[0], args.remember[1], shelf=args.shelf, trust_tier=args.trust_tier), ensure_ascii=False, indent=2))
        return 0
    if args.recall:
        print(json.dumps(store.recall(args.recall), ensure_ascii=False, indent=2))
        return 0
    if args.proof_gate:
        v_bool = str(args.proof_gate[2]).strip().lower() in ("1", "true", "yes")
        print(json.dumps(store.proof_gate(args.proof_gate[0], args.proof_gate[1], v_bool), ensure_ascii=False, indent=2))
        return 0
    if args.handoff:
        print(json.dumps(store.handoff(), ensure_ascii=False, indent=2))
        return 0
    if args.plasma_check:
        print(json.dumps(evaluate_plasma_boundary(args.plasma_check), ensure_ascii=False, indent=2))
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
