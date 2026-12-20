from github_user_activity.cli.cli import create_parser, parse_cli_args
from github_user_activity.api.client import Client
from github_user_activity.api.exceptions import GitHubAPIError


def main() -> None:
    parser = create_parser()
    args = parse_cli_args(parser)
    try:
        client = Client()
        username = args['github-username']
        client.set_username(username=username)
        recent_user_activity = client.fetch_user_activity()
    except GitHubAPIError as err:
        print(err)




if __name__ == '__main__':
    main()
