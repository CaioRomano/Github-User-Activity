"""
Constants used across GitHub User Activity.
"""

from typing import Final
import re


# Base URL of the GitHub API endpoint for users.
LINK_GITHUB_API_EVENTS: Final = 'https://api.github.com/users/'

# Base URL of the GitHub API endpoint for repositories.
LINK_GITHUB_API_COMMIT: Final = 'https://api.github.com/repos/'

# Maximum time, in seconds, to wait for a response from the GitHub API.
REQUEST_TIMEOUT: Final = 5
# Pattern of a valid GitHub username: 1 to 39 letters, numbers or single
# hyphens, not starting or ending with a hyphen.
GITHUB_USERNAME_REGEX: Final = re.compile(r"^[a-zA-Z0-9](?:[a-zA-Z0-9]|-(?=[a-zA-Z0-9])){0,38}\Z")
