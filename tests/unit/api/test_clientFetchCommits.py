import unittest
from unittest.mock import patch, MagicMock
from tests.constants import EXAMPLE_GITHUB_API_COMMIT
from github_user_activity.api.clientFetchCommits import ClientFetchCommits


class TestClientFetchCommits(unittest.TestCase):
    def setUp(self):
        self.client = ClientFetchCommits()

        self.username_for_tests = 'CaioRomano'
        self.api_link_for_tests = EXAMPLE_GITHUB_API_COMMIT
        self.repo_name_for_tests = 'Github-User-Activity'
        self.sha_before_push = 'a97e92d3efc510bffda0e6e83b9ddac5b0e73453'
        self.sha_head_push = '241b183c706208b64d0bf4011a2643c0d8a18323'
        self.sha_push = f'/{self.sha_before_push}...{self.sha_head_push}'

        patcher = patch('github_user_activity.api.clientFetchCommits.urllib.request.urlopen')
        self.mock_urlopen = patcher.start()

        self.addCleanup(patcher.stop)

        self.false_response = MagicMock()
        self.mock_urlopen.return_value.__enter__.return_value = self.false_response

    def tearDown(self):
        del self.client
        del self.api_link_for_tests
        del self.repo_name_for_tests
        del self.sha_before_push
        del self.sha_head_push
        del self.sha_push
        del self.username_for_tests
        del self.false_response
        del self.mock_urlopen
