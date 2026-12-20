"""
Command-line argument parsing for GitHub User Activity.

Builds the argument parser, validates the GitHub username and converts
the parsed arguments into a dictionary.
"""

import argparse
from argparse import ArgumentParser
from github_user_activity.constants import GITHUB_USERNAME_REGEX


def validate_github_username(github_username: str) -> str:
    """
    Validate a GitHub username received from the command line.

    A valid username has 1 to 39 characters, contains only letters,
    numbers and hyphens, does not start or end with a hyphen and has no
    consecutive hyphens. Intended to be used as the ``type`` of an
    ``argparse`` argument.

    Args:
        github_username: The username to validate.

    Returns:
        The username, unchanged, if it is valid.

    Raises:
        argparse.ArgumentTypeError: If the username is not a string
        or does not follow the GitHub username rules.
    """
    username = github_username
    username_github_regex_validator = GITHUB_USERNAME_REGEX

    if not isinstance(username, str):
        raise argparse.ArgumentTypeError(f'Invalid github username: {username}')

    if not bool(username_github_regex_validator.match(username)):
        raise argparse.ArgumentTypeError(f'Invalid github username: {username}')

    return username


def create_parser() -> ArgumentParser:
    """
    Create and configure the command-line argument parser.

    Defines the ``github-activity`` prefix and the GitHub username whose
    recent activity will be fetched.

    Returns:
        The configured argument parser.
    """
    parser = ArgumentParser(prog='Github User Activity', description='Show the recent activity of a GitHub user')

    parser.add_argument('github-activity', default='github-activity', choices=['github-activity'], help='type "github-activity" to start script')
    parser.add_argument('github-username', type=validate_github_username, help='GitHub username whose recent activity will be shown')

    return parser


def parse_cli_args(parser: ArgumentParser) -> dict:
    """
    Parse the command-line arguments into a dictionary.

    Removes the 'github-activity' entry, which is only needed to start the
    script and carries no information about the request.

    Args:
        parser: The parser used to read the command-line arguments.

    Returns:
        The parsed arguments, containing the GitHub username under
            the 'github-username' key.
    """
    args = parser.parse_args().__dict__

    args.pop('github-activity')

    return args
