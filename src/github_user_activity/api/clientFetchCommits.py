from github_user_activity.constants import LINK_GITHUB_API_COMMIT
from github_user_activity.api.exceptions import (create_github_api_error, GitHubConnectionError,
                                                 UsernameNotProvided)
from github_user_activity.api.clientBase import ClientBase
import json
import urllib.error
import urllib.request


class ClientFetchCommits(ClientBase):
    """
    Client for comparing the commits of a push to a repository using the GitHub API.
    """
    _API_GITHUB: str = LINK_GITHUB_API_COMMIT

    def __init__(self):
        """
        Initialize the client.
        """
        self._username: str | None = None
        self._sha_push: str | None = None
        self._repo_name: str | None = None

    def set_username(self, username: str) -> None:
        """
        Set the GitHub username to query.

        Args:
            username: GitHub username.
        """
        self._username = username

    def set_compare_commits(self, sha_before_push: str, sha_head_push: str) -> None:
        """
        Set the range of commits to compare.

        Args:
            sha_before_push: SHA of the last commit before the push.
            sha_head_push: SHA of the most recent commit after the push.
        """
        self._sha_push = f'/{sha_before_push}...{sha_head_push}'

    def set_repo_name(self, repo_name: str) -> None:
        """
        Set the repository to query.

        Args:
            repo_name: Repository name, without its owner.
        """
        self._repo_name = f'/{repo_name}'

    def _create_api_link(self) -> str:
        """
        Build the API URL for the comparison between two commits.

        The repository name and the commits to compare must be set beforehand.

        Raises:
            UsernameNotProvided: If no username was set.
        """
        if self._username is None:
            raise UsernameNotProvided('GitHub username not provided')

        endpoint = '/compare'
        api_link = self._API_GITHUB + self._username + self._repo_name + endpoint + self._sha_push

        return api_link


    def fetch_response(self) -> dict:
        """
        Fetch the comparison between the commits before and after a push.

        Returns:
            The comparison data, including the total number of commits.

        Raises:
            UsernameNotProvided: If no username was set.
            UserNotFoundError: If the user, repository or commits don't exist (404).
            RateLimitExceededError: If the API rate limit was exceeded (403/429).
            ServerError: If GitHub returns a server error (5xx).
            RequestTimedOutError: If the request times out.
            GitHubConnectionError: If the GitHub API can't be reached.
            GitHubAPIError: For any other HTTP error.
        """
        try:
            api_link = self._create_api_link()
            with urllib.request.urlopen(url=api_link, timeout=self._REQUEST_TIMEOUT) as response:
                body = response.read()
                response = json.loads(body)
        except urllib.error.HTTPError as err:
            raise create_github_api_error(err=err, username=self._username) from err
        except urllib.error.URLError as err:
            raise GitHubConnectionError('Could not connect to the GitHub API') from err
        except TimeoutError as err:
            raise create_github_api_error(err=err, username=self._username) from err
        else:
            return response


# if __name__ == '__main__':
#     c = ClientFetchCommits()
#     c.set_username('CaioRomano')
#     c.set_repo_name('Github-User-Activity')
#     c.set_compare_commits(
#         sha_before_push='a97e92d3efc510bffda0e6e83b9ddac5b0e73453',
#         sha_head_push='241b183c706208b64d0bf4011a2643c0d8a18323'
#     )
#     print(c.fetch_response())
