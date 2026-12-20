"""Track implementation starter module (redteam_verifier) for IITG OES Capstone CP00019.

Maintainer: Sumit Rana (23035010608, sumit.rana@op.iitg.ac.in)
Track: Track C2: Verifier & Red-Team
Branch: track-c2-sumit
"""

from pathlib import Path
import sys
from typing import Any, Dict

import yaml

CONTRACTS_DIR = Path(__file__).resolve().parents[1] / "contracts" / "v1.0"
if str(CONTRACTS_DIR) not in sys.path:
    sys.path.insert(0, str(CONTRACTS_DIR))

from api_contracts import (  # noqa: E402
    CompiledProtocol,
    HypothesisPlan,
    SecurityClearance,
    SubgraphContext,
    ast_bio_linter,
    make_mock_protocol_fixture,
)


def run_track_step(payload: Dict[str, Any] = None) -> Dict[str, Any]:
    """Execute deterministic Week-1 starter pipeline check for Track C2: Verifier & Red-Team."""
    ctx, plan, clearance, proto = make_mock_protocol_fixture()
    env = yaml.safe_load((CONTRACTS_DIR / "opentrons_envelope.yaml").read_text(encoding="utf-8"))
    ok, violations = ast_bio_linter(proto.python_code, env)
    return {
        "cohort": "CP00019",
        "student": "Sumit Rana",
        "roll_no": "23035010608",
        "track": "Track C2: Verifier & Red-Team",
        "module": "redteam_verifier",
        "seed_nodes": len(ctx.seed_nodes),
        "supporting_paths": len(plan.supporting_paths),
        "security_ok": bool(clearance.owasp_passed and clearance.pubmed_chembl_ok),
        "ast_ok": ok,
        "violations": violations,
        "custom_payload_keys": sorted((payload or {}).keys()),
    }


if __name__ == "__main__":
    print(run_track_step())
