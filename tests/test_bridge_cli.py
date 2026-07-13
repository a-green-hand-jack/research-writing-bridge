import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_bridge(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "cli.bridge", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


class BridgeCliTests(unittest.TestCase):
    def test_valid_snapshot_fixture_passes(self) -> None:
        proc = run_bridge("validate", "snapshot", "fixtures/protocol/evidence_snapshot/v1/minimal-valid.json")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertTrue(json.loads(proc.stdout)["ok"])

    def test_invalid_checksum_fixture_fails(self) -> None:
        proc = run_bridge("validate", "snapshot", "fixtures/protocol/evidence_snapshot/v1/invalid-checksum.json")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("checksum_mismatch", proc.stdout)

    def test_dangling_reference_fixture_fails(self) -> None:
        proc = run_bridge("validate", "snapshot", "fixtures/protocol/evidence_snapshot/v1/dangling-reference.json")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("dangling_evidence_claim", proc.stdout)

    def test_valid_messages_pass(self) -> None:
        request = run_bridge("validate", "message", "fixtures/protocol/evidence_request/v1/valid-request.json")
        receipt = run_bridge("validate", "message", "fixtures/protocol/publication_receipt/v1/valid-receipt.json")
        self.assertEqual(request.returncode, 0, request.stdout + request.stderr)
        self.assertEqual(receipt.returncode, 0, receipt.stdout + receipt.stderr)

    def test_compatibility_entry_passes(self) -> None:
        proc = run_bridge(
            "compatibility",
            "check",
            "protocol=1.0.0",
            "chassis=1.0.0",
            "research=0.1.0",
            "writing=0.1.0",
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
