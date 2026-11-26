import os
import unittest
from urllib.request import urlopen

class ServiceHealthIntegrationTest(unittest.TestCase):
    def test_liveness(self):
        base = os.environ.get("CRM_SERVICE_URL", "http://localhost:8080")
        with urlopen(f"{base}/health/live", timeout=3) as response:
            self.assertEqual(response.status, 200)

if __name__ == "__main__":
    unittest.main()
