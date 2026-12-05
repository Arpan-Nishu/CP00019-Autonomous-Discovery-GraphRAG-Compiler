"""Canonical Pydantic v2 inter-engine APIs and starter Python AST Bio-Linter for CP00019.

Maintainer: IIT Guwahati OES Capstone Cohort CP00019 (Mentor: Arpan Nishu).
"""

import ast
from hashlib import sha256
from typing import Any, Dict, List, Optional, Tuple

try:
    from pydantic import BaseModel, Field
except ImportError as exc:  # pragma: no cover
    raise ImportError("CP00019 contracts require pydantic>=2.0") from exc


class SubgraphContext(BaseModel):
    """Multi-hop subgraph payload passed from Track A (Knowledge Topology) to Track B."""

    query_id: str = Field(..., min_length=1)
    seed_nodes: List[str] = Field(..., min_length=1)
    edges: List[Dict[str, Any]] = Field(default_factory=list)
    graph_ml_scores: Dict[str, float] = Field(default_factory=dict)


class HypothesisPlan(BaseModel):
    """Constrained-decoding hypothesis & abstract protocol plan from Track B (Reasoning)."""

    plan_id: str = Field(..., min_length=1)
    hypothesis: str = Field(..., min_length=1)
    supporting_paths: List[str] = Field(..., min_length=1)
    protocol_steps: List[Dict[str, Any]] = Field(default_factory=list)
    graph_grounded: bool


class SecurityClearance(BaseModel):
    """Defense-in-depth verdict emitted by Track C (Security Firewall & DB Verifier)."""

    plan_id: str = Field(..., min_length=1)
    owasp_passed: bool
    pubmed_chembl_ok: bool
    flagged_violations: List[str] = Field(default_factory=list)


class CompiledProtocol(BaseModel):
    """AST-verified Opentrons protocol emitted by Track D (AST Safety Compiler)."""

    protocol_id: str = Field(..., min_length=1)
    python_code: str = Field(..., min_length=1)
    ast_verified: bool
    simulator_passed: bool
    ast_hash_sha256: str = Field(..., min_length=64, max_length=64)


def _extract_numeric_arg(call_node: ast.Call, kw_names: Tuple[str, ...]) -> Optional[float]:
    """Extract first positional or named numeric literal from an ast.Call node."""
    if call_node.args and isinstance(call_node.args[0], ast.Constant):
        if isinstance(call_node.args[0].value, (int, float)):
            return float(call_node.args[0].value)
    for kw in call_node.keywords:
        if kw.arg in kw_names and isinstance(kw.value, ast.Constant):
            if isinstance(kw.value.value, (int, float)):
                return float(kw.value.value)
    return None


def ast_bio_linter(code: str, envelope: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Verify generated Opentrons protocol code statically against opentrons_envelope.yaml.

    Checks syntax validity, forbidden imports/calls, allowed deck slots, and upper pipette
    volume bounds without executing any user/LLM-generated Python code.
    """
    violations: List[str] = []
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, [f"SyntaxError at line {exc.lineno}: {exc.msg}"]

    forbidden_imports = set(envelope.get("forbidden_imports", []))
    forbidden_calls = set(envelope.get("forbidden_calls", []))
    allowed_slots = set(int(s) for s in envelope.get("deck_slots_allowed", []))
    pipettes = envelope.get("pipettes", {})
    p300_max = float(pipettes.get("p300_single", {}).get("max_ul", 300.0))
    p300_min = float(pipettes.get("p300_single", {}).get("min_ul", 1.0))
    p1000_max = float(pipettes.get("p1000_single", {}).get("max_ul", 1000.0))
    max_well_ul = float(envelope.get("max_well_volume_ul", 200.0))

    # Track variable assignments like `p300 = protocol.load_instrument('p300_single', ...)`
    var_pipette_kind: Dict[str, str] = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                if root_mod in forbidden_imports:
                    violations.append(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root_mod = node.module.split(".")[0]
            if root_mod in forbidden_imports:
                violations.append(f"Forbidden from-import: {node.module}")
        elif isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            fn = node.value.func
            if isinstance(fn, ast.Attribute) and fn.attr == "load_instrument" and node.value.args:
                arg0 = node.value.args[0]
                if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            var_pipette_kind[target.id] = arg0.value

        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                violations.append(f"Forbidden builtin call: {node.func.id}()")
            elif isinstance(node.func, ast.Attribute):
                attr = node.func.attr
                if attr in ("load_labware", "load_module"):
                    slot = _extract_numeric_arg(node, ("location", "slot"))
                    if len(node.args) >= 2 and isinstance(node.args[1], ast.Constant) and isinstance(node.args[1].value, (int, float)):
                        slot = float(node.args[1].value)
                    if slot is not None and int(slot) not in allowed_slots:
                        violations.append(f"Disallowed deck slot: {int(slot)}")
                elif attr in ("aspirate", "dispense", "transfer"):
                    vol = _extract_numeric_arg(node, ("volume",))
                    if vol is not None:
                        caller_name = node.func.value.id if isinstance(node.func.value, ast.Name) else ""
                        kind = var_pipette_kind.get(caller_name, "")
                        max_lim = p300_max if "p300" in kind or ("p300" in caller_name.lower()) else p1000_max
                        if vol <= 0 or vol > max_lim:
                            violations.append(f"Pipette volume out of bounds ({vol} uL > {max_lim} uL max)")
                        if attr in ("dispense", "transfer") and vol > max_well_ul:
                            violations.append(f"Well volume ceiling exceeded ({vol} uL > {max_well_ul} uL max)")
                        if "p300" in kind and vol < p300_min:
                            violations.append(f"p300 volume below minimum ({vol} uL < {p300_min} uL)")

    return len(violations) == 0, violations


def make_mock_protocol_fixture() -> Tuple[SubgraphContext, HypothesisPlan, SecurityClearance, CompiledProtocol]:
    """Return deterministic mocked inter-engine fixtures for Day-2 parallel CI testing."""
    ctx = SubgraphContext(
        query_id="MOCK_Q001",
        seed_nodes=["Compound:MockLigandA", "Target:MockEnzymeB"],
        edges=[{"src": "Compound:MockLigandA", "rel": "INHIBITS", "dst": "Target:MockEnzymeB", "paper_pmid": "MOCK_PMID_0"}],
        graph_ml_scores={"Compound:MockLigandA->Target:MockEnzymeB": 0.91},
    )
    plan = HypothesisPlan(
        plan_id="MOCK_PLAN_001",
        hypothesis="Synthetic mock hypothesis linking MockLigandA to MockEnzymeB.",
        supporting_paths=["Compound:MockLigandA -INHIBITS-> Target:MockEnzymeB"],
        protocol_steps=[{"step": 1, "action": "transfer", "volume_ul": 100.0}],
        graph_grounded=True,
    )
    clearance = SecurityClearance(
        plan_id=plan.plan_id,
        owasp_passed=True,
        pubmed_chembl_ok=True,
        flagged_violations=[],
    )
    safe_code = (
        "def run(protocol):\n"
        "    plate = protocol.load_labware('nest_96_wellplate_200ul_flat', 1)\n"
        "    p300 = protocol.load_instrument('p300_single', 'left')\n"
        "    p300.aspirate(150.0, plate['A1'])\n"
        "    p300.dispense(150.0, plate['B1'])\n"
    )
    proto = CompiledProtocol(
        protocol_id="MOCK_PROTO_001",
        python_code=safe_code,
        ast_verified=True,
        simulator_passed=True,
        ast_hash_sha256=sha256(safe_code.encode("utf-8")).hexdigest(),
    )
    return ctx, plan, clearance, proto


if __name__ == "__main__":
    import os
    import yaml

    env_path = os.path.join(os.path.dirname(__file__), "opentrons_envelope.yaml")
    with open(env_path, encoding="utf-8") as fh:
        env = yaml.safe_load(fh)

    _, _, _, safe_proto = make_mock_protocol_fixture()
    ok_safe, err_safe = ast_bio_linter(safe_proto.python_code, env)
    assert ok_safe and not err_safe, f"Safe protocol failed: {err_safe}"

    unsafe_overflow = (
        "def run(protocol):\n"
        "    p300 = protocol.load_instrument('p300_single', 'left')\n"
        "    p300.aspirate(950.0)\n"
    )
    ok_over, err_over = ast_bio_linter(unsafe_overflow, env)
    assert not ok_over and any("bounds" in e.lower() for e in err_over)

    unsafe_import = "import os\nos.system('rm -rf /')\n"
    ok_imp, err_imp = ast_bio_linter(unsafe_import, env)
    assert not ok_imp and any("forbidden import" in e.lower() for e in err_imp)

    print("CP00019 api_contracts + AST Bio-Linter self-test PASS: 100% safe pass, 100% unsafe rejection")
