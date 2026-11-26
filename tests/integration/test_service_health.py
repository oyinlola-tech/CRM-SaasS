import os
import unittest
from http.client import HTTPConnection, HTTPSConnection
from urllib.parse import urlsplit


class ServiceHealthIntegrationTest(unittest.TestCase):
    def test_liveness(self):
        base = os.environ.get("CRM_SERVICE_URL", "http://localhost:8080")
        parsed = urlsplit(base)
        if parsed.scheme not in {"http", "https"} or parsed.hostname is None:
            raise ValueError("CRM_SERVICE_URL must be an HTTP(S) URL")

        connection_type = HTTPSConnection if parsed.scheme == "https" else HTTPConnection
        connection = connection_type(parsed.netloc, timeout=3)
        path = f"{parsed.path.rstrip('/')}/health/live"
        connection.request("GET", path)
        response = connection.getresponse()
        self.assertEqual(response.status, 200)
        connection.close()


if __name__ == "__main__":
    unittest.main()
