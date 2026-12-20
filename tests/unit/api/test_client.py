import unittest
import json
from email.message import Message
from unittest.mock import patch, MagicMock
import urllib.error
from tests.constants import EXAMPLE_LINK_GITHUB_API
from github_user_activity.api.client import Client
from github_user_activity.api.exceptions import GitHubAPIError, UsernameNotProvided, GitHubConnectionError, UserNotFoundError, \
    RequestTimedOutError, RateLimitExceededError, ServerError


class TestClient(unittest.TestCase):
    def setUp(self) -> None:
        self.client = Client()
        self.username_for_tests = 'CaioRomano'
        self.api_link_for_tests = EXAMPLE_LINK_GITHUB_API

        patcher = patch('github_user_activity.api.client.urllib.request.urlopen')

        self.mock_urlopen = patcher.start()

        self.addCleanup(patcher.stop)

        self.false_response = MagicMock()

        self.mock_urlopen.return_value.__enter__.return_value = self.false_response

    def tearDown(self) -> None:
        del self.client
        del self.username_for_tests
        del self.api_link_for_tests
        del self.false_response
        del self.mock_urlopen

    def _create_fake_json_date(self, data: list) -> None:
        self.false_response.read.return_value = json.dumps(data).encode('utf-8')

    def test_set_username(self) -> None:
        self.assertEqual(self.client._username, None)
        self.client.set_username(self.username_for_tests)
        self.assertEqual(self.client._username, self.username_for_tests)
        self.assertIsInstance(self.client._username, str)

    def test_create_api_link(self) -> None:
        self.assertEqual(self.client._api_link, None)
        self.assertEqual(self.client._username, None)

        self.client.set_username(self.username_for_tests)
        self.assertIsInstance(self.client._username, str)

        self.client._create_api_link()

        self.assertIsInstance(self.client._api_link, str)
        self.assertEqual(self.client._api_link, self.api_link_for_tests)

    def test_fetch_user_activity(self) -> None:
        self.client.set_username(self.username_for_tests)

        self._create_fake_json_date([{'type': 'PushEvent'}])

        event_response = self.client.fetch_user_activity()

        self.assertGreaterEqual(len(event_response), 1)
        self.assertEqual(event_response[0]['type'], 'PushEvent')

    def test_fetch_user_activity_non_existent_raises_error_code_404(self) -> None:
        non_existent_github_username = 'Caioomano'
        self.client.set_username(non_existent_github_username)
        msg_err = f'username {non_existent_github_username} not found'

        self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=404, msg=msg_err, hdrs=None, fp=None)

        with self.assertRaises(UserNotFoundError) as err:
            self.client.fetch_user_activity()

        self.assertIn(msg_err, str(err.exception))

    def test_error_connection_api_raises_error_github_connection_error_exception(self) -> None:
        self.client.set_username(self.username_for_tests)
        msg_err = 'Could not connect to the GitHub API'

        self.mock_urlopen.side_effect = urllib.error.URLError(reason=msg_err, filename=None)

        with self.assertRaises(GitHubConnectionError) as err:
            self.client.fetch_user_activity()

        self.assertIn(msg_err, str(err.exception))

    def test_server_error_raises_error_code_5xx(self) -> None:
        self.client.set_username(self.username_for_tests)
        msg_err = 'Server error'
        error_code_list = [500, 501, 502, 503, 504, 505]

        for error_code in error_code_list:
            with self.subTest(error_code=error_code):
                self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=error_code, msg=msg_err, hdrs=None, fp=None)
                with self.assertRaises(ServerError) as err:
                    self.client.fetch_user_activity()

                self.assertIn(msg_err, str(err.exception))

    def test_timeout_api_raises_error_code_408(self) -> None:
        self.client.set_username(self.username_for_tests)
        msg_err = 'Request timed out'

        self.mock_urlopen.side_effect = TimeoutError

        with self.assertRaises(RequestTimedOutError) as err:
            self.client.fetch_user_activity()

        self.assertIn(msg_err, str(err.exception))

    def test_rate_limit_excedeed_raises_error_code_403(self) -> None:
        self.client.set_username(self.username_for_tests)
        msg_err = 'API rate limit exceeded'

        headers = Message()
        headers['x-ratelimit-remaining'] = '0'

        self.mock_urlopen.side_effect = urllib.error.HTTPError(url=self.api_link_for_tests, code=403, msg=msg_err, hdrs=headers, fp=None)

        with self.assertRaises(RateLimitExceededError) as err:
            self.client.fetch_user_activity()

        self.assertIn(msg_err, str(err.exception))

    def test_rate_limit_excedeed_raises_error_code_429(self) -> None:
        self.client.set_username(self.username_for_tests)
        msg_err = 'API rate limit exceeded'

        headers = Message()
        headers['x-ratelimit-remaining'] = '0'

        self.mock_urlopen.side_effect = urllib.error.HTTPError(url=self.api_link_for_tests, code=429, msg=msg_err, hdrs=headers, fp=None)

        with self.assertRaises(RateLimitExceededError) as err:
            self.client.fetch_user_activity()

        self.assertIn(msg_err, str(err.exception))

    def test_get_github_api_error_with_unknown_error_code(self) -> None:
        self.client.set_username(self.username_for_tests)
        msg_err = 'GitHub API error'

        self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=444, msg=msg_err, hdrs=None, fp=None)

        with self.assertRaises(GitHubAPIError) as err:
            self.client.fetch_user_activity()

        self.assertIn(msg_err, str(err.exception))

    def test_missing_username_raises(self):
        msg_err = 'GitHub username not provided'

        with self.assertRaises(UsernameNotProvided) as err:
            self.client._create_api_link()

        self.assertIn(msg_err, str(err.exception))
