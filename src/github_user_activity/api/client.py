import json
from github_user_activity.constants import LINK_GITHUB_API, REQUEST_TIMEOUT
import urllib.request
import urllib.error
from github_user_activity.api.exceptions import create_github_api_error, GitHubAPIError, GitHubConnectionError


class Client:
    _API_GITHUB: str = LINK_GITHUB_API
    _REQUEST_TIMEOUT: int = REQUEST_TIMEOUT
    def __init__(self) -> None:
        self._username = ''
        self._endpoint = '/events'

    def set_username(self, username: str) -> None:
        self._username = username

    def fetch_user_activity(self) -> list[dict]:
        try:
            with urllib.request.urlopen(url=self._API_GITHUB + self._username + self._endpoint, timeout=self._REQUEST_TIMEOUT) as response:
                body = response.read()
                response = json.loads(body)
        except urllib.error.HTTPError as err:
            raise create_github_api_error(err=err, username=self._username) from err
        except (urllib.error.URLError, TimeoutError) as err:
            raise GitHubConnectionError('Could not connect to the GitHub API') from err
        else:
            return response


if __name__ == '__main__':
    client = Client()
    client.set_username('CaioRomano')
    response = client.fetch_user_activity()
    response = json.dumps(response, indent=4, ensure_ascii=False)
    print(response)
#     error 404 - Not found (recuperado quando usei este username: "CaaioRomano". Mostra que este erro é ativado quando não existe eventos associados a este usuário
