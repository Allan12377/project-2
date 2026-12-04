import unittest
from app import app

class AppTests(unittest.TestCase):
    def test_home_page(self):
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"DevOps project", response.data)

if __name__ == "__main__":
    unittest.main()
