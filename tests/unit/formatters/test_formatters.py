import unittest
import io
from typing import Callable
from unittest.mock import patch
from github_user_activity.formatters import formatters
from github_user_activity.formatters.registry import events_formatter


class TestFormatters(unittest.TestCase):
    def setUp(self) -> None:
        self.repo_name_for_tests = 'CaioRomano/Github-User-Activity'

        patcher = patch('sys.stdout', new_callable=io.StringIO)
        self.mock_stdout = patcher.start()

        self.addCleanup(patcher.stop)

    def tearDown(self) -> None:
        del self.repo_name_for_tests
        del self.mock_stdout

    def _get_formatter_output(self, formatter: Callable, payload: dict | None = None, **kwargs) -> str:
        self.mock_stdout.seek(0)
        self.mock_stdout.truncate(0)

        formatter(repo={'name': self.repo_name_for_tests}, payload=payload or {}, **kwargs)

        return self.mock_stdout.getvalue()

    def test_formatters_are_registered_with_correct_event(self) -> None:
        expected_formatters = {
            'CommitCommentEvent': formatters.commit_comment_event_formatter,
            'CreateEvent': formatters.create_event_formatter,
            'DeleteEvent': formatters.delete_event_formatter,
            'DiscussionEvent': formatters.dicussion_event_formatter,
            'ForkEvent': formatters.fork_event_formatter,
            'IssueCommentEvent': formatters.issue_comment_event_formatter,
            'IssuesEvent': formatters.issue_event_formatter,
            'MemberEvent': formatters.member_event_formatter,
            'PublicEvent': formatters.public_event_formatter,
            'PullRequestEvent': formatters.pull_request_event_formatter,
            'PullRequestReviewEvent': formatters.pull_request_review_event_formatter,
            'PullRequestReviewCommentEvent': formatters.pull_request_review_comment_event_formatter,
            'PushEvent': formatters.push_event_formatter,
            'ReleaseEvent': formatters.release_event_formatter,
            'WatchEvent': formatters.watch_event_formatter
        }

        for event_type, formatter in expected_formatters.items():
            with self.subTest(event_type=event_type):
                self.assertIs(events_formatter.get(event_type), formatter)

    def test_commit_comment_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.commit_comment_event_formatter, {'action': 'created'})

        self.assertEqual(output, f'- Created a new comment on a commit in {self.repo_name_for_tests}\n')

    def test_create_event_formatter_branch(self) -> None:
        payload = {'ref_type': 'branch', 'full_ref': 'refs/heads/main'}
        output = self._get_formatter_output(formatters.create_event_formatter, payload)

        self.assertEqual(output, f'- Created branch main in {self.repo_name_for_tests}\n')

    def test_create_event_formatter_branch_with_slash(self) -> None:
        payload = {'ref_type': 'branch', 'full_ref': 'refs/heads/feat/formatters'}
        output = self._get_formatter_output(formatters.create_event_formatter, payload)

        self.assertEqual(output, f'- Created branch feat/formatters in {self.repo_name_for_tests}\n')

    def test_create_event_formatter_tag(self) -> None:
        payload = {'ref_type': 'tag', 'full_ref': 'refs/tags/v1.0.0'}
        output = self._get_formatter_output(formatters.create_event_formatter, payload)

        self.assertEqual(output, f'- Created tag v1.0.0 in {self.repo_name_for_tests}\n')

    def test_delete_event_formatter_branch(self) -> None:
        payload = {'ref_type': 'branch', 'full_ref': 'refs/heads/main'}
        output = self._get_formatter_output(formatters.delete_event_formatter, payload)

        self.assertEqual(output, f'- Deleted branch main in {self.repo_name_for_tests}\n')

    def test_delete_event_formatter_branch_with_slash(self) -> None:
        payload = {'ref_type': 'branch', 'full_ref': 'refs/heads/feat/formatters'}
        output = self._get_formatter_output(formatters.delete_event_formatter, payload)

        self.assertEqual(output, f'- Deleted branch feat/formatters in {self.repo_name_for_tests}\n')

    def test_delete_event_formatter_tag(self) -> None:
        payload = {'ref_type': 'tag', 'full_ref': 'refs/tags/v1.0.0'}
        output = self._get_formatter_output(formatters.delete_event_formatter, payload)

        self.assertEqual(output, f'- Deleted tag v1.0.0 in {self.repo_name_for_tests}\n')

    def test_discussion_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.dicussion_event_formatter, {'action': 'created'})

        self.assertEqual(output, f'- Created a new discussion to {self.repo_name_for_tests}\n')

    def test_fork_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.fork_event_formatter, {'action': 'forked'})

        self.assertEqual(output, f'- Forked {self.repo_name_for_tests}\n')

    def test_issue_comment_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.issue_comment_event_formatter, {'action': 'created'})

        self.assertEqual(output, f'- Created a new commentary issue in {self.repo_name_for_tests}\n')

    def test_issue_event_formatter(self) -> None:
        for action in ('closed', 'reopened', 'labeled', 'unlabeled'):
            with self.subTest(action=action):
                output = self._get_formatter_output(formatters.issue_event_formatter, {'action': action})

                self.assertEqual(output, f'- {action.capitalize()} an issue in {self.repo_name_for_tests}\n')

    def test_issue_event_formatter_opened(self) -> None:
        output = self._get_formatter_output(formatters.issue_event_formatter, {'action': 'opened'})

        self.assertEqual(output, f'- Opened a new issue to {self.repo_name_for_tests}\n')

    def test_issue_event_formatter_assigned_and_unassigned(self) -> None:
        for action in ('assigned', 'unassigned'):
            with self.subTest(action=action):
                output = self._get_formatter_output(formatters.issue_event_formatter, {'action': action})

                self.assertEqual(output, f'- {action.capitalize()} a member on an issue in {self.repo_name_for_tests}\n')

    def test_member_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.member_event_formatter, {'action': 'added'})

        self.assertEqual(output, f'- Added a new member to {self.repo_name_for_tests}\n')

    def test_public_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.public_event_formatter)

        self.assertEqual(output, f'- The {self.repo_name_for_tests} has become public\n')

    def test_pull_request_event_formatter(self) -> None:
        for action in ('closed', 'merged', 'reopened', 'labeled', 'unlabeled'):
            with self.subTest(action=action):
                output = self._get_formatter_output(formatters.pull_request_event_formatter, {'action': action})

                self.assertEqual(output, f'- {action.capitalize()} a pull request in {self.repo_name_for_tests}\n')

    def test_pull_request_event_formatter_opened(self) -> None:
        output = self._get_formatter_output(formatters.pull_request_event_formatter, {'action': 'opened'})

        self.assertEqual(output, f'- Opened a new pull request to {self.repo_name_for_tests}\n')

    def test_pull_request_event_formatter_assigned_and_unassigned(self) -> None:
        for action in ('assigned', 'unassigned'):
            with self.subTest(action=action):
                output = self._get_formatter_output(formatters.pull_request_event_formatter, {'action': action})

                self.assertEqual(output, f'- {action.capitalize()} a member on a pull request in {self.repo_name_for_tests}\n')

    def test_pull_request_review_event_formatter(self) -> None:
        for action in ('updated', 'dismissed'):
            with self.subTest(action=action):
                output = self._get_formatter_output(formatters.pull_request_review_event_formatter, {'action': action})

                self.assertEqual(output, f'- {action.capitalize()} a pull request review in {self.repo_name_for_tests}\n')

    def test_pull_request_review_event_formatter_created(self) -> None:
        output = self._get_formatter_output(formatters.pull_request_review_event_formatter, {'action': 'created'})

        self.assertEqual(output, f'- Created a new pull request review to {self.repo_name_for_tests}\n')

    def test_pull_request_review_comment_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.pull_request_review_comment_event_formatter, {'action': 'created'})

        self.assertEqual(output, f'- Created a pull request review in {self.repo_name_for_tests}\n')

    def test_push_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.push_event_formatter, total_commits=3)

        self.assertEqual(output, f'- Pushed 3 commits to {self.repo_name_for_tests}\n')

    def test_push_event_formatter_single_commit(self) -> None:
        output = self._get_formatter_output(formatters.push_event_formatter, total_commits=1)

        self.assertEqual(output, f'- Pushed 1 commit to {self.repo_name_for_tests}\n')

    def test_release_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.release_event_formatter, {'action': 'published'})

        self.assertEqual(output, f'- Published a release to {self.repo_name_for_tests}\n')

    def test_watch_event_formatter(self) -> None:
        output = self._get_formatter_output(formatters.watch_event_formatter, {'action': 'started'})

        self.assertEqual(output, f'- Starred {self.repo_name_for_tests}\n')
