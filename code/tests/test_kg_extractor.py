"""Personalized starter unit tests for Hitendra Kumar Dewangan (Track A1: Knowledge Graph Extraction Lead)."""

from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from kg_extractor import run_track_step  # noqa: E402


def test_kg_extractor_verifies_ast_safe_baseline() -> None:
    out = run_track_step({"phase": "I"})
    assert out["cohort"] == "CP00019"
    assert out["roll_no"] == "23035010313"
    assert out["ast_ok"] is True
    assert out["security_ok"] is True
    assert out["violations"] == []
    assert out["custom_payload_keys"] == ["phase"]
