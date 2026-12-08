import unittest
from github_user_activity.api.client import Client


class TestClient(unittest.TestCase):
    def setUp(self):
        self.client = Client()

    def tearDown(self):
        del self.client
