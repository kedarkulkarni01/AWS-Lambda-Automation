import json
import unittest

from src.handler import lambda_handler

class HandlerTests(unittest.TestCase):
    def test_default_name(self):
        response = lambda_handler({}, None)
        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(json.loads(response["body"])["message"], "Hello, world!")

    def test_custom_name(self):
        response = lambda_handler({"name": "Kedar"}, None)
        self.assertEqual(json.loads(response["body"])["message"], "Hello, Kedar!")

if __name__ == "__main__":
    unittest.main()
