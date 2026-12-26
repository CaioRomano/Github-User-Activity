"""
Event formatter handling for GitHub recent events.

Exposes ``dispatch_formatter``, which routes a parsed formatter to its handler.
"""

from github_user_activity.formatters import formatters
from github_user_activity.formatters.registry import dispatch_formatter


__all__ = ['dispatch_formatter']
