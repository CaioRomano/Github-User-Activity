from github_user_activity.cli.cli import create_parser, parse_cli_args


def main() -> None:
    parser = create_parser()
    args = parser.parse_args()


if __name__ == '__main__':
    main()
