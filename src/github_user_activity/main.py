"""
Entry point of GitHub User Activity.

Connects the command-line interface, the GitHub API clients and the
event formatters.
"""

from github_user_activity.cli.cli import create_parser, parse_cli_args
from github_user_activity.api.clientFetchRecentEvents import ClientFetchRecentEvents
from github_user_activity.api.clientFetchCommits import ClientFetchCommits
from github_user_activity.api.exceptions import GitHubAPIError
from github_user_activity.formatters.registry import dispatch_formatter


def main() -> None:
    """
    Show the recent activity of the GitHub user given in the command line.

    Fetches the user's recent events and prints a message for each one.
    Pushes to repositories that don't belong to the user are ignored.
    Errors from the GitHub API and events without a registered formatter
    are printed instead of raised.
    """
    parser = create_parser()
    args = parse_cli_args(parser)

    try:
        username = args.get('github-username')

        client_fetch_commits = ClientFetchCommits()
        client_fetch_recent_events = ClientFetchRecentEvents()

        client_fetch_commits.set_username(username)
        client_fetch_recent_events.set_username(username=username)

        recent_user_activity = client_fetch_recent_events.fetch_response()

        print('Output:')
        for event in recent_user_activity:
            event_type = event['type']
            repo_name = event['repo']['name']

            if event_type == 'PushEvent':
                repo_owner, repo_name_without_username = repo_name.split('/')

                if repo_owner.lower() != username.lower():
                    continue

                sha_before_push, sha_head_push = event['payload']['before'], event['payload']['head']
                client_fetch_commits.set_repo_name(repo_name_without_username)
                client_fetch_commits.set_compare_commits(
                    sha_before_push=sha_before_push,
                    sha_head_push=sha_head_push
                )

                commits_response = client_fetch_commits.fetch_response()
                event['total_commits'] = commits_response.get('total_commits')

            try:
                dispatch_formatter(event_type, **event)
            except KeyError as err:
                print(err)

    except GitHubAPIError as err:
        print(err)


if __name__ == '__main__':
    main()
