from abc import ABC, abstractmethod
from typing import Any

from github_user_activity.constants import REQUEST_TIMEOUT


class ClientBase(ABC):
    _REQUEST_TIMEOUT: int = REQUEST_TIMEOUT

    @property
    @abstractmethod
    def _API_GITHUB(self) -> str:
        pass

    @abstractmethod
    def set_username(self, username: str) -> None:
        pass

    @abstractmethod
    def _create_api_link(self) -> str:
        pass

    @abstractmethod
    def fetch_response(self) -> Any:
        pass
