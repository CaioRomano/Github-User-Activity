from urllib.error import HTTPError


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


def create_github_api_error(err: HTTPError, username: str) -> GitHubAPIError:
    if err.code == 404:
        return UserNotFoundError(f'username {username} not found - error code: {err.status}')

    headers = err.headers or {}
    is_rate_limited = headers.get('x-ratelimit-remaining') == '0'

    if err.status == 408:
        return RequestTimedOutError(f'Request timed out - error code: {err.status}')

    if err.status in (403, 429) and is_rate_limited:
        return RateLimitExceededError(f'API rate limit exceeded. Try again later - error code: {err.status}')

    if err.status >= 500:
        return ServerError(f'Server error - error code: {err.status}')

    return GitHubAPIError(f'GitHub API error - error code: {err.status}')
