import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
class TenantContextContractTest(unittest.TestCase):
    def test_architecture_requires_org_workspace_cell_scope(self):
        text = (ROOT / "docs/architecture/multiTenancy.md").read_text()
        for field in ("organizationId", "workspaceId", "cellId"):
            with self.subTest(field=field):
                self.assertIn(field, text)

if __name__ == "__main__":
    unittest.main()
