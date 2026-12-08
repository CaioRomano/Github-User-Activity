import unittest
import io
from unittest.mock import patch
from github_user_activity.cli.cli import create_parser, parse_cli_args


class TestCreateParser(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = create_parser()
        self.username_for_tests = 'username'

    def tearDown(self) -> None:
        del self.parser
        del self.username_for_tests

    def test_valid_github_username(self) -> None:
            valid_usernames = [
                "a",
                "1",
                "Z",
                "a" * 39,
                "a-" * 19 + "a",
                "octocat",
                "OctoCat",
                "OCTOCAT",
                "1234567890",
                "user123",
                "123user",
                "user-name",
                "user-name-123",
                "a-b-c-d-e",
                "0-0"
            ]

            for username in valid_usernames:
                with patch('sys.argv', ['prog', 'github-activity', username]):
                    with self.subTest('test-valid-username', username=username):
                        parse_cli_args(self.parser)

    def test_invalid_github_username(self) -> None:
                invalid_usernames = [
                    "",
                    "a" * 40,
                    "a" * 100,
                    "-",
                    "--",
                    "-usuario",
                    "usuario-",
                    "-usuario-",
                    "-123",
                    "123-",
                    "user--name",
                    "user---name",
                    "user-name--123",
                    "user_name",
                    "_username",
                    "username_",
                    "user.name",
                    ".username",
                    "username.",
                    "user@name",
                    "user$name",
                    "user#name",
                    "user!name",
                    "user?name",
                    "user/name",
                    "user\\name",
                    "user+name",
                    "user=name",
                    "user*name",
                    "user&name",
                    "user%name",
                    "user~name",
                    "user(name)",
                    "user[name]",
                    "user{name}",
                    "user'name",
                    'user"name',
                    " ",
                    "   ",
                    "user name",
                    " username",
                    "username ",
                    "user\tname",
                    "user\nname",
                    "username\n",
                    "username\r\n",
                    "username\x00",
                    "joão",
                    "josé",
                    "âncora",
                    "faça",
                    "über",
                    "ñandu",
                    "usuário",
                    "user🚀",
                    "🎉",
                    "пользователь",
                    "ユーザー",
                ]

                with patch('sys.stderr', new_callable=io.StringIO):
                    for username in invalid_usernames:
                        with self.subTest('test-invalid-username', username=username):
                            with patch('sys.argv', ['prog', 'github-activity', username]):
                                with self.assertRaises(SystemExit) as ctx:
                                    parse_cli_args(self.parser)

                self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_type_github_activity_raises_system_error(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'gitub-activity', self.username_for_tests]):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_github_username_argument_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'github-activity']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_all_argument_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_only_github_activity_name_argument_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', self.username_for_tests]):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)


class TestParseCLIArgs(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = create_parser()
        self.username_for_tests = 'username'

    def tearDown(self) -> None:
        del self.parser
        del self.username_for_tests

    def _check_args_from_parser(self, args) -> None:
        self.assertIsInstance(args, dict)
        self.assertNotIn('github-activity', args.keys())
        self.assertIsInstance(args['github-username'], str)

    def test_parse_args(self):
        with patch('sys.argv', ['prog', 'github-activity', self.username_for_tests]):
            args = parse_cli_args(self.parser)
            self._check_args_from_parser(args=args)

        self.assertEqual(args['github-username'], self.username_for_tests)
        self.assertEqual(args, {'github-username': self.username_for_tests})
        self.assertEqual(len(args), 1)
