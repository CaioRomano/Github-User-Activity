import json
from github_user_activity.constants import LINK_GITHUB_API, REQUEST_TIMEOUT
import urllib.request
import urllib.error
from github_user_activity.api.exceptions import create_github_api_error, GitHubConnectionError, UsernameNotProvided


class Client:
    """
    Client for fetching a GitHub user's recent public events from the GitHub API.
    """
    _API_GITHUB: str = LINK_GITHUB_API
    _REQUEST_TIMEOUT: int = REQUEST_TIMEOUT

    def __init__(self) -> None:
        """
        Initialize the client.
        """
        self._username = None
        self._api_link = None
        self._endpoint = '/events'

    def set_username(self, username: str) -> None:
        """
        Set the GitHub username to query.

        Args:
            username: GitHub username.
        """
        self._username = username

    def _create_api_link(self) -> None:
        """
        Build the API URL for the user's events.

        Raises:
            UsernameNotProvided: If no username was set.
        """
        if self._username is None:
            raise UsernameNotProvided('GitHub username not provided')
        self._api_link = self._API_GITHUB + self._username + self._endpoint

    def fetch_user_activity(self) -> list[dict]:
        """
        Fetch the user's recent public events.

        Returns:
            List of events, each one as a dictionary.

        Raises:
            UsernameNotProvided: If no username was set.
            UserNotFoundError: If the user doesn't exist (404).
            RateLimitExceededError: If the API rate limit was exceeded (403/429).
            ServerError: If GitHub returns a server error (5xx).
            RequestTimedOutError: If the request times out.
            GitHubConnectionError: If the GitHub API can't be reached.
            GitHubAPIError: For any other HTTP error.
        """
        try:
            self._create_api_link()
            with urllib.request.urlopen(url=self._api_link, timeout=self._REQUEST_TIMEOUT) as response:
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
#     client = Client()
#     # client.set_username('CaioRomano')
#     response = client.fetch_user_activity()
#     response = json.dumps(response, indent=4, ensure_ascii=False)
#     print(response)
