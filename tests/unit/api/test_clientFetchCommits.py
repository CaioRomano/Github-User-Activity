import unittest
import json
from email.message import Message
from unittest.mock import patch, MagicMock
import urllib.error
from tests.constants import EXAMPLE_GITHUB_API_COMMIT
from github_user_activity.api.clientFetchCommits import ClientFetchCommits
from github_user_activity.api.exceptions import GitHubAPIError, UsernameNotProvided, GitHubConnectionError, UserNotFoundError, \
    RequestTimedOutError, RateLimitExceededError, ServerError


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

    def _create_fake_json_date(self, data: dict) -> None:
        self.false_response.read.return_value = json.dumps(data).encode('utf-8')

    def _set_client_data(self) -> None:
        self.client.set_username(self.username_for_tests)
        self.client.set_repo_name(self.repo_name_for_tests)
        self.client.set_compare_commits(
            sha_before_push=self.sha_before_push,
            sha_head_push=self.sha_head_push
        )

    def test_set_username(self) -> None:
        self.assertEqual(self.client._username, None)
        self.client.set_username(self.username_for_tests)
        self.assertEqual(self.client._username, self.username_for_tests)
        self.assertIsInstance(self.client._username, str)

    def test_set_repo_name(self) -> None:
        self.assertEqual(self.client._repo_name, None)
        self.client.set_repo_name(self.repo_name_for_tests)
        self.assertEqual(self.client._repo_name, f'/{self.repo_name_for_tests}')

    def test_set_compare_commits(self) -> None:
        self.assertEqual(self.client._sha_push, None)
        self.client.set_compare_commits(
            sha_before_push=self.sha_before_push,
            sha_head_push=self.sha_head_push
        )
        self.assertEqual(self.client._sha_push, self.sha_push)

    def test_create_api_link(self) -> None:
        self._set_client_data()
        expected_api_link = (f'{self.api_link_for_tests}{self.username_for_tests}/{self.repo_name_for_tests}'
                             f'/compare{self.sha_push}')

        self.assertEqual(self.client._create_api_link(), expected_api_link)

    def test_missing_username_raises(self) -> None:
        msg_err = 'GitHub username not provided'

        with self.assertRaises(UsernameNotProvided) as err:
            self.client._create_api_link()

        self.assertIn(msg_err, str(err.exception))

    def test_fetch_response(self) -> None:
        self._set_client_data()
        self._create_fake_json_date({'total_commits': 3})

        commits_response = self.client.fetch_response()

        self.assertIsInstance(commits_response, dict)
        self.assertEqual(commits_response['total_commits'], 3)
        self.mock_urlopen.assert_called_once_with(
            url=self.client._create_api_link(),
            timeout=self.client._REQUEST_TIMEOUT
        )

    def test_fetch_response_non_existent_raises_error_code_404(self) -> None:
        self._set_client_data()

        self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=404, msg='Not Found', hdrs=None, fp=None)

        with self.assertRaises(UserNotFoundError) as err:
            self.client.fetch_response()

        self.assertIn('404', str(err.exception))

    def test_error_connection_api_raises_error_github_connection_error_exception(self) -> None:
        self._set_client_data()
        msg_err = 'Could not connect to the GitHub API'

        self.mock_urlopen.side_effect = urllib.error.URLError(reason=msg_err, filename=None)

        with self.assertRaises(GitHubConnectionError) as err:
            self.client.fetch_response()

        self.assertIn(msg_err, str(err.exception))

    def test_server_error_raises_error_code_5xx(self) -> None:
        self._set_client_data()
        msg_err = 'Server error'
        error_code_list = [500, 501, 502, 503, 504, 505]

        for error_code in error_code_list:
            with self.subTest(error_code=error_code):
                self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=error_code, msg=msg_err, hdrs=None, fp=None)
                with self.assertRaises(ServerError) as err:
                    self.client.fetch_response()

                self.assertIn(msg_err, str(err.exception))

    def test_timeout_api_raises_error_code_408(self) -> None:
        self._set_client_data()
        msg_err = 'Request timed out'

        self.mock_urlopen.side_effect = TimeoutError

        with self.assertRaises(RequestTimedOutError) as err:
            self.client.fetch_response()

        self.assertIn(msg_err, str(err.exception))

    def test_rate_limit_exceeded_raises_error_code_403_and_429(self) -> None:
        self._set_client_data()
        msg_err = 'API rate limit exceeded'

        headers = Message()
        headers['x-ratelimit-remaining'] = '0'

        for error_code in (403, 429):
            with self.subTest(error_code=error_code):
                self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=error_code, msg=msg_err, hdrs=headers, fp=None)
                with self.assertRaises(RateLimitExceededError) as err:
                    self.client.fetch_response()

                self.assertIn(msg_err, str(err.exception))

    def test_get_github_api_error_with_unknown_error_code(self) -> None:
        self._set_client_data()
        msg_err = 'GitHub API error'

        self.mock_urlopen.side_effect = urllib.error.HTTPError(url='', code=444, msg=msg_err, hdrs=None, fp=None)

        with self.assertRaises(GitHubAPIError) as err:
            self.client.fetch_response()

        self.assertIn(msg_err, str(err.exception))
