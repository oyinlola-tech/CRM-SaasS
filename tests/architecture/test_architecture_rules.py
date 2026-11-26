import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts/validation"))
from checkArchitecture import violations

class ArchitectureRulesTest(unittest.TestCase):
    def test_rejects_competing_modules_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            service = root / "services/coreApi"
            (service / "modules").mkdir(parents=True)
            self.assertTrue(any("competing feature-first" in issue for issue in violations(root)))

if __name__ == "__main__":
    unittest.main()
