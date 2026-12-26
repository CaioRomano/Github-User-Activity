from abc import ABC, abstractmethod
from typing import Any

from github_user_activity.constants import REQUEST_TIMEOUT


class ClientBase(ABC):
    """
    Base class for the clients that fetch data from the GitHub API.
    """
    _REQUEST_TIMEOUT: int = REQUEST_TIMEOUT

    @property
    @abstractmethod
    def _API_GITHUB(self) -> str:
        """
        Base URL of the GitHub API endpoint used by the client.
        """
        pass

    @abstractmethod
    def set_username(self, username: str) -> None:
        """
        Set the GitHub username to query.

        Args:
            username: GitHub username.
        """
        pass

    @abstractmethod
    def _create_api_link(self) -> str:
        """
        Build the API URL for the request.

        Returns:
            The complete API URL.
        """
        pass

    @abstractmethod
    def fetch_response(self) -> Any:
        """
        Fetch the data from the GitHub API.

        Returns:
            The parsed JSON response.
        """
        pass
