from urllib.error import HTTPError


class UsernameNotProvided(Exception):
    """Raised when a username is not provided"""
    pass


class GitHubAPIError(Exception):
    """Raised when a GitHub API error is encountered"""
    pass


class UserNotFoundError(GitHubAPIError):
    """Raised when a user is not found in the GitHub API"""


class RequestTimedOutError(GitHubAPIError):
    """Raised when a request timed out"""


class RateLimitExceededError(GitHubAPIError):
    """Raised when a rate limit is exceeded"""


class ServerError(GitHubAPIError):
    """Raised when a server error is encountered"""


class GitHubConnectionError(GitHubAPIError):
    """Raised when a connection error is encountered"""


def create_github_api_error(err: HTTPError | TimeoutError, username: str) -> GitHubAPIError:
    """
    Convert a request error into the matching GitHub API exception.

    Args:
        err: The HTTP or timeout error from the request.
        username: GitHub username used in the request.

    Returns:
        RequestTimedOutError: If the request timed out.
        UserNotFoundError: If the user doesn't exist (404).
        RateLimitExceededError: If the API rate limit was exceeded (403/429).
        ServerError: If GitHub returned a server error (5xx).
        GitHubAPIError: For any other HTTP error.
    """
    if type(err) == TimeoutError:
        err_code = 408
        return RequestTimedOutError(f'Request timed out - error code: {err_code}')

    if err.code == 404:
        return UserNotFoundError(f'username {username} not found - error code: {err.code}')

    headers = err.headers or {}
    is_rate_limited = headers.get('x-ratelimit-remaining') == '0'

    if err.code in (403, 429) and is_rate_limited:
        return RateLimitExceededError(f'API rate limit exceeded. Try again later - error code: {err.code}')

    if err.code >= 500:
        return ServerError(f'Server error - error code: {err.code}')

    return GitHubAPIError(f'GitHub API error - error code: {err.code}')
