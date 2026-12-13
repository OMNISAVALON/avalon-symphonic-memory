# -*- coding: utf-8 -*-
"""
Avalon Symphonic Memory (SMP-432) — Standalone Zero-Dependency Core
====================================================================
Sovereign local multi-mind .qholo memory engine (Python >= 3.10 stdlib only):
  - 4 Attention Shelves: FOCUS, PERIPHERY, HORIZON, ARCHIVE
  - 4 Epistemic Trust Tiers: CREATOR_DECREE > VERIFIED > REJECTED_DEAD_END > HYPOTHESIS
  - Secret Scrubbing prior to storage ([REDACTED_BY_SMP432])
  - Isolated Hypothesis Branches (create_branch / diff_branch / merge_branch)
  - Hybrid Recall Radar (RU/EN stemming + file/tag anchors + trust weight + resurrection)
  - Context X-Ray & Compact Handoff Capsules
  - Evolutionary Rationale Ledger & Metric-Gated Selector (ACCEPT_RETAIN / REJECT_ROLLBACK)
  - Atomic .qholo storage: AVALON_QHOLO_V8\x00 + uint32 hdr_len + JSON hdr + zlib + SHAKE-256
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import re
import struct
import threading
import time
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple
import zlib

SMP_432_CODE: str = "SMP-432"
QHOLO_MAGIC: bytes = b"AVALON_QHOLO_V8\x00"
QHOLO_DOMAIN: bytes = b"AVALON-SMP432-QHOLO"

SHELF_FOCUS: str = "FOCUS"
SHELF_PERIPHERY: str = "PERIPHERY"
SHELF_HORIZON: str = "HORIZON"
SHELF_ARCHIVE: str = "ARCHIVE"
VALID_SHELVES: Tuple[str, ...] = (SHELF_FOCUS, SHELF_PERIPHERY, SHELF_HORIZON, SHELF_ARCHIVE)

TRUST_CREATOR_DECREE: str = "CREATOR_DECREE"
TRUST_VERIFIED: str = "VERIFIED"
TRUST_REJECTED_DEAD_END: str = "REJECTED_DEAD_END"
TRUST_HYPOTHESIS: str = "HYPOTHESIS"
TRUST_WEIGHTS: Dict[str, float] = {
    TRUST_CREATOR_DECREE: 1.50,
    TRUST_VERIFIED: 1.25,
    TRUST_REJECTED_DEAD_END: 1.20,
    TRUST_HYPOTHESIS: 0.85,
}
VALID_TRUST_TIERS: Tuple[str, ...] = tuple(TRUST_WEIGHTS.keys())

EVOL_ACTIONS: Tuple[str, ...] = ("RETAIN", "REVISE", "REPLACE", "REMOVE")
EVOL_DECISIONS: Tuple[str, ...] = ("ACCEPT_RETAIN", "REJECT_ROLLBACK", "PENDING_EVAL")

_SECRET_PATTERNS: Tuple[Tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z0-9 ]*PRIVATE KEY-----"), "[REDACTED_BY_SMP432]"),
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{12,}"), "[REDACTED_BY_SMP432]"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{12,}"), "[REDACTED_BY_SMP432]"),
    (re.compile(r"\bAIza[0-9A-Za-z_\-]{16,}"), "[REDACTED_BY_SMP432]"),
    (re.compile(r"(?i)\bBearer\s+[A-Za-z0-9\-._~+/]+=*"), "Bearer [REDACTED_BY_SMP432]"),
    (re.compile(r'(?i)\b(api_key|secret|password|passwd|access_token|auth_token)\s*([=:])\s*(["\']?)[^\s"\';,]{4,}\3'), r"\1\2[REDACTED_BY_SMP432]"),
)

_RU_ENDINGS: Tuple[str, ...] = (
    "иями", "ями", "ами", "ого", "ему", "ому", "ыми", "ими", "ение", "ание",
    "ость", "ать", "ять", "ить", "еть", "уть", "ой", "ей", "ий", "ый", "ая",
    "ое", "ые", "ие", "ов", "ев", "ам", "ям", "ах", "ях", "ом", "ем", "ую",
    "юю", "ся", "ть", "а", "я", "о", "е", "и", "ы", "у", "ю",
)
_EN_ENDINGS: Tuple[str, ...] = ("ation", "ment", "ness", "ing", "ies", "ied", "ed", "es", "ly", "s")
_WORD_RE = re.compile(r"[0-9A-Za-zА-Яа-яЁё_\-]{2,}")


def _domain_seal_hex(data: bytes) -> str:
    h = hashlib.shake_256(QHOLO_DOMAIN + b"|" + data)
    return h.hexdigest(32)


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def scrub_sensitive_text(text: str) -> Tuple[str, int]:
    """Scrub API keys, tokens, and PEM private keys prior to persistence."""
    cleaned = str(text or "")
    redacted_total = 0
    for pattern, replacement in _SECRET_PATTERNS:
        cleaned, cnt = pattern.subn(replacement, cleaned)
        redacted_total += cnt
    return cleaned, redacted_total


def _stem_token(tok: str) -> str:
    w = tok.lower().strip("_-")
    if len(w) <= 3:
        return w
    if any("а" <= ch <= "я" or ch == "ё" for ch in w):
        for suf in _RU_ENDINGS:
            if w.endswith(suf) and len(w) - len(suf) >= 3:
                return w[: -len(suf)]
        return w
    for suf in _EN_ENDINGS:
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    return w


def _tokenize_stems(text: str) -> List[str]:
    return [_stem_token(m.group(0)) for m in _WORD_RE.finditer(text or "")]


def _pack_qholo_container(state: Dict[str, Any]) -> Tuple[bytes, str]:
    raw_json = json.dumps(state, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    compressed = zlib.compress(raw_json, level=6)
    seal_hex = _domain_seal_hex(compressed)
    header_obj = {
        "format": "AVALON_QHOLO_V8",
        "domain": "SMP-432",
        "encoding": "utf-8+zlib",
        "raw_bytes": len(raw_json),
        "compressed_bytes": len(compressed),
        "seal_shake256": seal_hex,
    }
    hdr_bytes = json.dumps(header_obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    blob = QHOLO_MAGIC + struct.pack(">I", len(hdr_bytes)) + hdr_bytes + compressed
    return blob, seal_hex


def _unpack_qholo_container(blob: bytes) -> Tuple[Dict[str, Any], str]:
    if not blob.startswith(QHOLO_MAGIC):
        raise ValueError("Invalid .qholo magic header (expected AVALON_QHOLO_V8\\0)")
    offset = len(QHOLO_MAGIC)
    if len(blob) < offset + 4:
        raise ValueError("Truncated .qholo header length")
    (hdr_len,) = struct.unpack(">I", blob[offset : offset + 4])
    offset += 4
    if hdr_len <= 0 or len(blob) < offset + hdr_len:
        raise ValueError("Truncated .qholo header payload")
    hdr = json.loads(blob[offset : offset + hdr_len].decode("utf-8"))
    compressed = blob[offset + hdr_len :]
    expected_seal = str(hdr.get("seal_shake256") or "")
    actual_seal = _domain_seal_hex(compressed)
    if expected_seal != actual_seal:
        raise ValueError("Integrity mismatch in .qholo crystal seal")
    raw_json = zlib.decompress(compressed)
    state = json.loads(raw_json.decode("utf-8"))
    if not isinstance(state, dict):
        raise ValueError("Corrupted .qholo state object")
    return state, actual_seal


class SymphonicMemoryField:
    """Sovereign local multi-mind memory crystal in .qholo format."""

    def __init__(self, crystal_path: Path) -> None:
        self.crystal_path = Path(crystal_path)
        self._lock = threading.RLock()
        self._state: Dict[str, Any] = self._load_or_init()

    def _default_state(self) -> Dict[str, Any]:
        now = time.time()
        return {
            "schema": "SMP-432-CRYSTAL-V1",
            "created_epoch": now,
            "updated_epoch": now,
            "minds": {
                "user": {"mind_id": "user", "display_name": "Creator / User", "mind_kind": "human", "registered_epoch": now},
                "agent": {"mind_id": "agent", "display_name": "Antigravity Agent", "mind_kind": "external_mind", "registered_epoch": now},
            },
            "branches": {
                "main": {"branch_id": "main", "owner_mind_id": "user", "purpose": "Primary verified timeline", "created_epoch": now}
            },
            "cards": [],
            "evolution_ledger": [],
            "next_seq": 1,
        }

    def _load_or_init(self) -> Dict[str, Any]:
        if self.crystal_path.exists():
            try:
                state, seal = _unpack_qholo_container(self.crystal_path.read_bytes())
                self._last_seal = seal
                return state
            except Exception:
                pass
        state = self._default_state()
        blob, seal = _pack_qholo_container(state)
        _atomic_write_bytes(self.crystal_path, blob)
        self._last_seal = seal
        return state

    def _save(self) -> str:
        self._state["updated_epoch"] = time.time()
        blob, seal = _pack_qholo_container(self._state)
        _atomic_write_bytes(self.crystal_path, blob)
        self._last_seal = seal
        return seal

    def get_status(self) -> Dict[str, Any]:
        with self._lock:
            cards = self._state.get("cards", [])
            shelf_counts = {s: 0 for s in VALID_SHELVES}
            for c in cards:
                sh = str(c.get("shelf") or SHELF_PERIPHERY)
                shelf_counts[sh] = shelf_counts.get(sh, 0) + 1
            size_bytes = self.crystal_path.stat().st_size if self.crystal_path.exists() else 0
            return {
                "success": True,
                "sovereign_code": SMP_432_CODE,
                "crystal_path": str(self.crystal_path),
                "magic_header": "AVALON_QHOLO_V8",
                "size_bytes": size_bytes,
                "seal_shake256": getattr(self, "_last_seal", ""),
                "total_cards": len(cards),
                "shelf_counts": shelf_counts,
                "minds_count": len(self._state.get("minds", {})),
                "branches": list(self._state.get("branches", {}).keys()),
                "evolution_entries_count": len(self._state.get("evolution_ledger", [])),
            }

    def register_mind(self, mind_id: str, display_name: str = "", mind_kind: str = "external_mind") -> Dict[str, Any]:
        with self._lock:
            mid = str(mind_id or "").strip()
            if not mid:
                raise ValueError("mind_id is required")
            minds = self._state.setdefault("minds", {})
            minds[mid] = {
                "mind_id": mid,
                "display_name": str(display_name or mid),
                "mind_kind": str(mind_kind or "external_mind"),
                "registered_epoch": time.time(),
            }
            seal = self._save()
            return {"success": True, "mind": minds[mid], "seal_shake256": seal}

    def record_card(
        self,
        title: str,
        content: str,
        *,
        shelf: str = SHELF_FOCUS,
        trust_tier: str = TRUST_HYPOTHESIS,
        mind_id: str = "agent",
        branch_id: str = "main",
        files_touched: Optional[Sequence[str]] = None,
        tags: Optional[Sequence[str]] = None,
    ) -> Dict[str, Any]:
        with self._lock:
            sh = str(shelf or SHELF_FOCUS).upper()
            if sh not in VALID_SHELVES:
                sh = SHELF_PERIPHERY
            tier = str(trust_tier or TRUST_HYPOTHESIS).upper()
            if tier not in VALID_TRUST_TIERS:
                tier = TRUST_HYPOTHESIS
            br = str(branch_id or "main").strip() or "main"
            if br not in self._state.get("branches", {}):
                self._state.setdefault("branches", {})[br] = {
                    "branch_id": br,
                    "owner_mind_id": str(mind_id or "agent"),
                    "purpose": "Auto-created branch",
                    "created_epoch": time.time(),
                }

            clean_title, red1 = scrub_sensitive_text(title)
            clean_content, red2 = scrub_sensitive_text(content)
            seq = int(self._state.get("next_seq", 1))
            self._state["next_seq"] = seq + 1
            now = time.time()
            card_id = f"smp_{seq:05d}"
            card = {
                "card_id": card_id,
                "seq": seq,
                "title": clean_title.strip() or f"Card #{seq}",
                "content": clean_content.strip(),
                "shelf": sh,
                "trust_tier": tier,
                "trust_weight": TRUST_WEIGHTS[tier],
                "mind_id": str(mind_id or "agent"),
                "branch_id": br,
                "files_touched": [str(x) for x in (files_touched or []) if str(x).strip()],
                "tags": [str(x) for x in (tags or []) if str(x).strip()],
                "secrets_redacted": red1 + red2,
                "created_epoch": now,
                "updated_epoch": now,
            }
            self._state.setdefault("cards", []).append(card)
            seal = self._save()
            return {"success": True, "card": card, "secrets_redacted": red1 + red2, "seal_shake256": seal}

    def get_attention_view(self, branch_id: str = "main", include_archive: bool = False) -> Dict[str, Any]:
        with self._lock:
            br = str(branch_id or "main").strip() or "main"
            shelves: Dict[str, List[Dict[str, Any]]] = {s: [] for s in VALID_SHELVES}
            for c in self._state.get("cards", []):
                if c.get("branch_id") != br and c.get("branch_id") != "main":
                    continue
                sh = str(c.get("shelf") or SHELF_PERIPHERY)
                if sh == SHELF_ARCHIVE and not include_archive:
                    continue
                shelves.setdefault(sh, []).append(c)
            for sh in shelves:
                shelves[sh].sort(key=lambda x: (-float(x.get("trust_weight", 1.0)), -float(x.get("updated_epoch", 0.0))))
            return {
                "success": True,
                "branch_id": br,
                "include_archive": include_archive,
                "shelves": shelves,
                "counts": {k: len(v) for k, v in shelves.items()},
            }

    def radar_recall(
        self,
        query: str,
        *,
        branch_id: str = "main",
        files_hint: Optional[Sequence[str]] = None,
        top_k: int = 5,
    ) -> Dict[str, Any]:
        with self._lock:
            br = str(branch_id or "main").strip() or "main"
            q_stems = set(_tokenize_stems(query))
            f_hints = {str(x).lower() for x in (files_hint or []) if str(x).strip()}
            scored: List[Tuple[float, Dict[str, Any]]] = []
            for c in self._state.get("cards", []):
                if c.get("branch_id") not in (br, "main"):
                    continue
                hay = f"{c.get('title', '')} {c.get('content', '')} {' '.join(c.get('tags', []))}"
                c_stems = set(_tokenize_stems(hay))
                overlap = len(q_stems & c_stems) if q_stems else 0
                file_hits = sum(
                    1 for f in c.get("files_touched", []) if any(h in f.lower() or f.lower() in h for h in f_hints)
                )
                if not q_stems and not f_hints:
                    base = 1.0
                else:
                    if overlap == 0 and file_hits == 0:
                        continue
                    base = overlap / max(1.0, math.sqrt(len(q_stems))) + 0.8 * file_hits
                weight = float(c.get("trust_weight", 1.0))
                shelf_bonus = 1.15 if c.get("shelf") == SHELF_FOCUS else (1.0 if c.get("shelf") == SHELF_PERIPHERY else 0.9)
                score = round(base * weight * shelf_bonus, 4)
                item = dict(c)
                item["recall_score"] = score
                item["resurrected_from_archive"] = c.get("shelf") == SHELF_ARCHIVE
                scored.append((score, item))
            scored.sort(key=lambda pair: (-pair[0], -float(pair[1].get("updated_epoch", 0.0))))
            hits = [item for _, item in scored[: max(1, int(top_k))]]
            return {"success": True, "query": query, "branch_id": br, "hits_count": len(hits), "hits": hits}

    def create_branch(self, branch_id: str, owner_mind_id: str = "agent", purpose: str = "") -> Dict[str, Any]:
        with self._lock:
            br = str(branch_id or "").strip()
            if not br:
                raise ValueError("branch_id is required")
            branches = self._state.setdefault("branches", {})
            existed = br in branches
            if not existed:
                branches[br] = {
                    "branch_id": br,
                    "owner_mind_id": str(owner_mind_id or "agent"),
                    "purpose": str(purpose or ""),
                    "created_epoch": time.time(),
                }
                self._save()
            return {"success": True, "branch": branches[br], "existed": existed}

    def diff_branch(self, branch_id: str) -> Dict[str, Any]:
        with self._lock:
            br = str(branch_id or "").strip()
            branch_cards = [c for c in self._state.get("cards", []) if c.get("branch_id") == br]
            return {"success": True, "branch_id": br, "cards_count": len(branch_cards), "cards": branch_cards}

    def merge_branch(self, branch_id: str, reviewer_mind_id: str = "user", drop_branch: bool = False) -> Dict[str, Any]:
        with self._lock:
            br = str(branch_id or "").strip()
            if not br or br == "main":
                raise ValueError("Cannot merge main into itself")
            merged_ids: List[str] = []
            now = time.time()
            for c in self._state.get("cards", []):
                if c.get("branch_id") == br:
                    c["branch_id"] = "main"
                    c["merged_from"] = br
                    c["merged_by"] = str(reviewer_mind_id or "user")
                    c["updated_epoch"] = now
                    merged_ids.append(str(c.get("card_id")))
            if drop_branch and br in self._state.get("branches", {}):
                del self._state["branches"][br]
            seal = self._save()
            return {"success": True, "branch_id": br, "merged_count": len(merged_ids), "merged_ids": merged_ids, "seal_shake256": seal}

    def context_xray(self, segments: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
        results: List[Dict[str, Any]] = []
        seen_stems: Set[str] = set()
        for idx, seg in enumerate(segments or ()):
            txt = str(seg.get("text") or seg.get("content") or "") if isinstance(seg, dict) else str(seg)
            stems = _tokenize_stems(txt)
            uniq = set(stems)
            novelty = len(uniq - seen_stems) / max(1, len(uniq))
            seen_stems.update(uniq)
            shelf = SHELF_FOCUS if novelty >= 0.5 else (SHELF_PERIPHERY if novelty >= 0.2 else SHELF_ARCHIVE)
            results.append({"index": idx, "chars": len(txt), "unique_stems": len(uniq), "novelty_ratio": round(novelty, 3), "recommended_shelf": shelf})
        return {"success": True, "segments_count": len(results), "segments": results}

    def build_handoff_capsule(
        self,
        segments: Sequence[Any] = (),
        *,
        source_mind_id: str = "agent",
        target_mind_id: str = "next_mind",
        branch_id: str = "main",
        max_chars: int = 2400,
    ) -> Dict[str, Any]:
        with self._lock:
            br = str(branch_id or "main").strip() or "main"
            cards = [c for c in self._state.get("cards", []) if c.get("branch_id") in (br, "main")]
            focus_cards = [c for c in cards if c.get("shelf") == SHELF_FOCUS or c.get("trust_tier") == TRUST_CREATOR_DECREE]
            dead_ends = [c for c in cards if c.get("trust_tier") == TRUST_REJECTED_DEAD_END]
            recent_evol = self._state.get("evolution_ledger", [])[-5:]

            lines: List[str] = [
                f"[SMP-432 HANDOFF CAPSULE] {source_mind_id} -> {target_mind_id} (branch={br})",
                "== FOCUS & VERIFIED PRIORITIES ==",
            ]
            for c in focus_cards[:10]:
                lines.append(f"- [{c['trust_tier']}] {c['title']}: {c['content'][:220]}")
            if dead_ends:
                lines.append("== REJECTED DEAD ENDS (DO NOT REPEAT) ==")
                for c in dead_ends[:5]:
                    lines.append(f"- {c['title']}: {c['content'][:160]}")
            if recent_evol:
                lines.append("== RECENT EVOLUTION DECISIONS ==")
                for ev in recent_evol:
                    lines.append(f"- [{ev['decision']}] {ev['title']}: {ev.get('rationale', '')[:140]}")
            if segments:
                lines.append("== EXTRA SEGMENTS ==")
                for s in list(segments)[:4]:
                    lines.append(f"- {str(s)[:160]}")

            capsule_text = "\n".join(lines)[: max(256, int(max_chars))]
            return {
                "success": True,
                "source_mind_id": source_mind_id,
                "target_mind_id": target_mind_id,
                "branch_id": br,
                "focus_count": len(focus_cards),
                "dead_ends_count": len(dead_ends),
                "capsule_text": capsule_text,
                "chars": len(capsule_text),
            }

    def record_evolution_attempt(
        self,
        *,
        problem_class: str,
        title: str,
        change_summary: str,
        rationale: str,
        predicted_outcome: str = "",
        observed_outcome: str = "",
        baseline_metrics: Optional[Dict[str, float]] = None,
        observed_metrics: Optional[Dict[str, float]] = None,
        eval_context: Optional[Dict[str, Any]] = None,
        action: str = "RETAIN",
        decision: str = "ACCEPT_RETAIN",
        mind_id: str = "agent",
        files_touched: Optional[Sequence[str]] = None,
    ) -> Dict[str, Any]:
        with self._lock:
            act = str(action or "RETAIN").upper()
            if act not in EVOL_ACTIONS:
                act = "RETAIN"
            dec = str(decision or "ACCEPT_RETAIN").upper()
            if dec not in EVOL_DECISIONS:
                dec = "PENDING_EVAL"
            seq = len(self._state.get("evolution_ledger", [])) + 1
            entry = {
                "evol_id": f"evol_{seq:04d}",
                "problem_class": str(problem_class or "general"),
                "title": scrub_sensitive_text(title)[0],
                "change_summary": scrub_sensitive_text(change_summary)[0],
                "rationale": scrub_sensitive_text(rationale)[0],
                "predicted_outcome": scrub_sensitive_text(predicted_outcome)[0],
                "observed_outcome": scrub_sensitive_text(observed_outcome)[0],
                "baseline_metrics": dict(baseline_metrics or {}),
                "observed_metrics": dict(observed_metrics or {}),
                "eval_context": dict(eval_context or {}),
                "action": act,
                "decision": dec,
                "mind_id": str(mind_id or "agent"),
                "files_touched": [str(x) for x in (files_touched or []) if str(x).strip()],
                "recorded_epoch": time.time(),
            }
            self._state.setdefault("evolution_ledger", []).append(entry)
            seal = self._save()
            return {"success": True, "entry": entry, "seal_shake256": seal}

    def evaluate_and_select_evolution(
        self,
        *,
        problem_class: str,
        title: str,
        change_summary: str,
        rationale: str,
        predicted_outcome: str,
        baseline_metrics: Dict[str, float],
        observed_metrics: Dict[str, float],
        higher_is_better: Optional[Dict[str, bool]] = None,
        invariant_floors: Optional[Dict[str, float]] = None,
        eval_context: Optional[Dict[str, Any]] = None,
        mind_id: str = "agent",
        files_touched: Optional[Sequence[str]] = None,
    ) -> Dict[str, Any]:
        floors = dict(invariant_floors or {})
        dir_map = dict(higher_is_better or {})
        floor_violations: List[str] = []
        deltas: Dict[str, float] = {}
        regressions = 0
        improvements = 0

        for k, base_v in (baseline_metrics or {}).items():
            if k not in (observed_metrics or {}):
                continue
            b = float(base_v)
            o = float(observed_metrics[k])
            hib = dir_map.get(k)
            if hib is None:
                kl = k.lower()
                hib = not any(w in kl for w in ("loss", "err", "latency", "ms", "bytes", "size", "max_rel_l2"))
            diff = (o - b) if hib else (b - o)
            deltas[k] = round(diff, 6)
            if diff > 1e-9:
                improvements += 1
            elif diff < -1e-9:
                regressions += 1

        for fk, min_val in floors.items():
            if fk in (observed_metrics or {}) and float(observed_metrics[fk]) < float(min_val):
                floor_violations.append(f"{fk}={observed_metrics[fk]} < floor {min_val}")

        accepted = (len(floor_violations) == 0) and (regressions == 0 or improvements > regressions)
        decision = "ACCEPT_RETAIN" if accepted else "REJECT_ROLLBACK"
        action = "RETAIN" if accepted else "REMOVE"
        obs_txt = (
            f"Accepted ({improvements} improved, {regressions} regressed)"
            if accepted
            else f"Rejected (regressions={regressions}, floor_violations={floor_violations})"
        )
        rec = self.record_evolution_attempt(
            problem_class=problem_class,
            title=title,
            change_summary=change_summary,
            rationale=rationale,
            predicted_outcome=predicted_outcome,
            observed_outcome=obs_txt,
            baseline_metrics=baseline_metrics,
            observed_metrics=observed_metrics,
            eval_context=eval_context,
            action=action,
            decision=decision,
            mind_id=mind_id,
            files_touched=files_touched,
        )
        rec.update({
            "decision": decision,
            "accepted": accepted,
            "deltas": deltas,
            "floor_violations": floor_violations,
        })
        return rec

    def export_evolution_ledger(self, problem_class: Optional[str] = None) -> Dict[str, Any]:
        with self._lock:
            entries = list(self._state.get("evolution_ledger", []))
            if problem_class:
                pc = str(problem_class).strip()
                entries = [e for e in entries if e.get("problem_class") == pc]
            return {"success": True, "entries_count": len(entries), "entries": entries}
