import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


class HolaMundoTest(unittest.TestCase):
    def test_inicio_responde_hola_mundo(self):
        with app.test_client() as client:
            response = client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "Hola mundo")


if __name__ == "__main__":
    unittest.main()
