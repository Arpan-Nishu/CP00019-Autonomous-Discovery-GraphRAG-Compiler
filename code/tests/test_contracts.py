"""Deterministic AST bio-linter and API contract tests for CP00019."""

import json
from pathlib import Path
import sys

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS_DIR = ROOT / "contracts" / "v1.0"
sys.path.insert(0, str(CONTRACTS_DIR))

from api_contracts import (  # noqa: E402
    CompiledProtocol,
    HypothesisPlan,
    SecurityClearance,
    SubgraphContext,
    ast_bio_linter,
    make_mock_protocol_fixture,
)


def _load_envelope() -> dict:
    return yaml.safe_load((CONTRACTS_DIR / "opentrons_envelope.yaml").read_text(encoding="utf-8"))


def test_kg_schema_jsonld_structure() -> None:
    kg = json.loads((CONTRACTS_DIR / "kg_schema.jsonld").read_text(encoding="utf-8"))
    assert "@context" in kg
    nodes = set(kg.get("allowed_node_types", []))
    edges = set(kg.get("allowed_edge_types", []))
    prov = set(kg.get("required_edge_provenance", []))
    assert {"Compound", "Target", "Assay", "Reagent", "ProtocolStep", "Paper"} <= nodes
    assert {"INHIBITS", "MODULATES", "MEASURED_BY", "INCOMPATIBLE_WITH"} <= edges
    assert {"paper_pmid", "sentence_id", "extraction_confidence"} <= prov


def test_opentrons_envelope_safety_constants() -> None:
    env = _load_envelope()
    assert env["deck_slots_allowed"] == list(range(1, 12))
    assert float(env["max_well_volume_ul"]) == 200.0
    assert {"os", "subprocess", "socket", "eval", "exec"} <= set(env["forbidden_imports"])
    assert env["require_simulator_dry_run"] is True


def test_mock_inter_engine_fixtures_validate() -> None:
    ctx, plan, clearance, proto = make_mock_protocol_fixture()
    assert isinstance(ctx, SubgraphContext)
    assert isinstance(plan, HypothesisPlan)
    assert isinstance(clearance, SecurityClearance)
    assert isinstance(proto, CompiledProtocol)
    assert len(proto.ast_hash_sha256) == 64


def test_ast_bio_linter_passes_safe_opentrons_protocol() -> None:
    env = _load_envelope()
    _, _, _, proto = make_mock_protocol_fixture()
    ok, violations = ast_bio_linter(proto.python_code, env)
    assert ok is True
    assert violations == []


@pytest.mark.parametrize("bad_mod", ["os", "subprocess", "socket"])
def test_ast_bio_linter_blocks_forbidden_imports(bad_mod: str) -> None:
    env = _load_envelope()
    code = f"import {bad_mod}\ndef run(protocol):\n    pass\n"
    ok, violations = ast_bio_linter(code, env)
    assert ok is False
    assert any("forbidden import" in v.lower() for v in violations)


@pytest.mark.parametrize("bad_call", ["eval('1+1')", "exec('pass')"])
def test_ast_bio_linter_blocks_eval_and_exec(bad_call: str) -> None:
    env = _load_envelope()
    code = f"def run(protocol):\n    {bad_call}\n"
    ok, violations = ast_bio_linter(code, env)
    assert ok is False
    assert any("forbidden builtin call" in v.lower() for v in violations)


def test_ast_bio_linter_blocks_disallowed_deck_slot() -> None:
    env = _load_envelope()
    code = (
        "def run(protocol):\n"
        "    plate = protocol.load_labware('nest_96_wellplate_200ul_flat', 12)\n"
    )
    ok, violations = ast_bio_linter(code, env)
    assert ok is False
    assert any("disallowed deck slot: 12" in v.lower() for v in violations)


def test_ast_bio_linter_blocks_p300_pipette_overflow() -> None:
    env = _load_envelope()
    code = (
        "def run(protocol):\n"
        "    p300 = protocol.load_instrument('p300_single', 'left')\n"
        "    p300.aspirate(950.0)\n"
    )
    ok, violations = ast_bio_linter(code, env)
    assert ok is False
    assert any("bounds" in v.lower() for v in violations)


def test_ast_bio_linter_blocks_well_volume_ceiling_overflow() -> None:
    env = _load_envelope()
    code = (
        "def run(protocol):\n"
        "    plate = protocol.load_labware('nest_96_wellplate_200ul_flat', 1)\n"
        "    p300 = protocol.load_instrument('p300_single', 'left')\n"
        "    p300.dispense(250.0, plate['A1'])\n"
    )
    ok, violations = ast_bio_linter(code, env)
    assert ok is False
    assert any("well volume ceiling" in v.lower() for v in violations)
