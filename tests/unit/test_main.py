import unittest
import io
from unittest.mock import patch, call
from github_user_activity.main import main
from github_user_activity.api.exceptions import UserNotFoundError, RateLimitExceededError


class TestMain(unittest.TestCase):
    def setUp(self) -> None:
        self.username_for_tests = 'CaioRomano'
        self.repo_name_for_tests = 'Github-User-Activity'
        self.full_repo_name_for_tests = f'{self.username_for_tests}/{self.repo_name_for_tests}'
        self.sha_before_push = 'a97e92d3efc510bffda0e6e83b9ddac5b0e73453'
        self.sha_head_push = '241b183c706208b64d0bf4011a2643c0d8a18323'

        argv_patcher = patch('sys.argv', ['prog', 'github-activity', self.username_for_tests])
        stdout_patcher = patch('sys.stdout', new_callable=io.StringIO)
        recent_events_patcher = patch('github_user_activity.main.ClientFetchRecentEvents')
        commits_patcher = patch('github_user_activity.main.ClientFetchCommits')

        argv_patcher.start()
        self.addCleanup(argv_patcher.stop)

        self.mock_stdout = stdout_patcher.start()
        self.addCleanup(stdout_patcher.stop)

        self.mock_client_recent_events = recent_events_patcher.start().return_value
        self.addCleanup(recent_events_patcher.stop)

        self.mock_client_commits = commits_patcher.start().return_value
        self.addCleanup(commits_patcher.stop)

    def tearDown(self) -> None:
        del self.username_for_tests
        del self.repo_name_for_tests
        del self.full_repo_name_for_tests
        del self.sha_before_push
        del self.sha_head_push
        del self.mock_stdout
        del self.mock_client_recent_events
        del self.mock_client_commits

    def _create_fake_event(self, event_type: str, payload: dict, repo_name: str | None = None) -> dict:
        return {'type': event_type, 'repo': {'name': repo_name or self.full_repo_name_for_tests}, 'payload': payload}

    def _create_fake_push_event(self, repo_name: str | None = None) -> dict:
        payload = {'before': self.sha_before_push, 'head': self.sha_head_push}

        return self._create_fake_event('PushEvent', payload, repo_name)

    def test_username_is_sent_to_clients(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = []

        main()

        self.assertEqual(self.mock_client_recent_events.set_username.call_args, call(username=self.username_for_tests))
        self.assertEqual(self.mock_client_commits.set_username.call_args, call(self.username_for_tests))

    def test_user_without_recent_events(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = []

        main()

        self.assertEqual(self.mock_stdout.getvalue(), 'Output:\n')

    def test_events_are_printed_in_order(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = [
            self._create_fake_event('WatchEvent', {'action': 'started'}),
            self._create_fake_event('ForkEvent', {'action': 'forked'})
        ]

        main()

        expected_output = (f'Output:\n- Starred {self.full_repo_name_for_tests}\n'
                           f'- Forked {self.full_repo_name_for_tests}\n')

        self.assertEqual(self.mock_stdout.getvalue(), expected_output)
        self.mock_client_commits.fetch_response.assert_not_called()

    def test_push_event_fetches_total_commits(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = [self._create_fake_push_event()]
        self.mock_client_commits.fetch_response.return_value = {'total_commits': 3}

        main()

        self.mock_client_commits.set_repo_name.assert_called_once_with(self.repo_name_for_tests)
        self.mock_client_commits.set_compare_commits.assert_called_once_with(
            sha_before_push=self.sha_before_push,
            sha_head_push=self.sha_head_push
        )
        self.assertEqual(self.mock_stdout.getvalue(), f'Output:\n- Pushed 3 commits to {self.full_repo_name_for_tests}\n')

    def test_push_event_with_username_in_different_case_is_printed(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = [self._create_fake_push_event()]
        self.mock_client_commits.fetch_response.return_value = {'total_commits': 3}

        with patch('sys.argv', ['prog', 'github-activity', self.username_for_tests.lower()]):
            main()

        self.assertEqual(self.mock_stdout.getvalue(), f'Output:\n- Pushed 3 commits to {self.full_repo_name_for_tests}\n')

    def test_push_event_to_repository_of_another_owner_is_ignored(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = [
            self._create_fake_push_event('python/cpython'),
            self._create_fake_push_event('octocat/Hello-World'),
            self._create_fake_push_event(f'{self.username_for_tests}-org/{self.repo_name_for_tests}')
        ]
        self.mock_client_commits.fetch_response.side_effect = UserNotFoundError('username not found')

        main()

        self.assertEqual(self.mock_stdout.getvalue(), 'Output:\n')
        self.mock_client_commits.fetch_response.assert_not_called()

    def test_events_after_ignored_push_event_are_printed(self) -> None:
        self.mock_client_recent_events.fetch_response.return_value = [
            self._create_fake_push_event('python/cpython'),
            self._create_fake_event('WatchEvent', {'action': 'started'}, 'python/cpython'),
            self._create_fake_push_event()
        ]
        self.mock_client_commits.fetch_response.return_value = {'total_commits': 3}

        main()

        expected_output = ('Output:\n- Starred python/cpython\n'
                           f'- Pushed 3 commits to {self.full_repo_name_for_tests}\n')

        self.assertEqual(self.mock_stdout.getvalue(), expected_output)
        self.mock_client_commits.fetch_response.assert_called_once_with()

    def test_error_fetching_recent_events_is_printed(self) -> None:
        msg_err = f'username {self.username_for_tests} not found - error code: 404'
        self.mock_client_recent_events.fetch_response.side_effect = UserNotFoundError(msg_err)

        main()

        self.assertEqual(self.mock_stdout.getvalue(), f'{msg_err}\n')

    def test_error_fetching_commits_is_printed(self) -> None:
        msg_err = 'API rate limit exceeded. Try again later - error code: 403'
        self.mock_client_recent_events.fetch_response.return_value = [self._create_fake_push_event()]
        self.mock_client_commits.fetch_response.side_effect = RateLimitExceededError(msg_err)

        main()

        self.assertIn(msg_err, self.mock_stdout.getvalue())

    def test_missing_github_username_argument_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'github-activity']):
                with self.assertRaises(SystemExit) as ctx:
                    main()

        self.assertEqual(ctx.exception.code, 2)
        self.mock_client_recent_events.fetch_response.assert_not_called()
