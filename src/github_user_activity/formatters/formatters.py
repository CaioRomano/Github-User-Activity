"""
Formatters for the GitHub events.

Each function handles one event type and prints a readable message
describing it.
"""

from github_user_activity.formatters.registry import register_github_event_formatter


@register_github_event_formatter('CommitCommentEvent')
def commit_comment_event_formatter(**kwargs) -> None:
    """
    Print the message for a comment on a commit.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    commit_comment_event_action = kwargs['payload']['action'].capitalize()

    complete_message_commit_event = f'{commit_comment_event_action} a new comment on a commit in'

    print(f'- {complete_message_commit_event} {repo_name}')


@register_github_event_formatter('CreateEvent')
def create_event_formatter(**kwargs) -> None:
    """
    Print the message for the creation of a branch, tag or repository.

    Args:
        **kwargs: The event data, containing the repository name and the
            type and name of the ref.
    """
    repo_name = kwargs['repo']['name']

    if kwargs['payload']['ref_type'] == 'branch':
        ref_created = kwargs['payload']['full_ref'].removeprefix('refs/heads/')
        message_ref_created = f'branch {ref_created}'
    elif kwargs['payload']['ref_type'] == 'repository':
        ref_created = kwargs['payload']['full_ref'].split('/')[-1]
        message_ref_created = f'repository {ref_created}'
    else:
        ref_created = kwargs['payload']['full_ref'].removeprefix('refs/tags/')
        message_ref_created = f'tag {ref_created}'

    complete_message_create_event = f'Created {message_ref_created} in'

    print(f'- {complete_message_create_event} {repo_name}')


@register_github_event_formatter('DeleteEvent')
def delete_event_formatter(**kwargs) -> None:
    """
    Print the message for the deletion of a branch or tag.

    Args:
        **kwargs: The event data, containing the repository name and the
            type and name of the ref.
    """
    repo_name = kwargs['repo']['name']

    if kwargs['payload']['ref_type'] == 'branch':
        ref_deleted = kwargs['payload']['full_ref'].removeprefix('refs/heads/')
        message_ref_deleted = f'branch {ref_deleted}'
    else:
        ref_deleted = kwargs['payload']['full_ref'].removeprefix('refs/tags/')
        message_ref_deleted = f'tag {ref_deleted}'

    complete_message_delete_event = f'Deleted {message_ref_deleted} in'

    print(f'- {complete_message_delete_event} {repo_name}')


@register_github_event_formatter('DiscussionEvent')
def dicussion_event_formatter(**kwargs) -> None:
    """
    Print the message for activity on a discussion.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    dicussion_event_action = kwargs['payload']['action'].capitalize()

    complete_message_discussion_event = f'{dicussion_event_action} a new discussion to'

    print(f'- {complete_message_discussion_event} {repo_name}')


@register_github_event_formatter('ForkEvent')
def fork_event_formatter(**kwargs) -> None:
    """
    Print the message for the fork of a repository.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    fork_event_action = kwargs['payload']['action'].capitalize()

    complete_message_fork_event = f'{fork_event_action}'

    print(f'- {complete_message_fork_event} {repo_name}')


@register_github_event_formatter('IssueCommentEvent')
def issue_comment_event_formatter(**kwargs) -> None:
    """
    Print the message for a comment on an issue.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    issue_comment_event_action = kwargs['payload']['action'].capitalize()

    complete_message_issue_comment_event = f'{issue_comment_event_action} a new commentary issue in'

    print(f'- {complete_message_issue_comment_event} {repo_name}')


@register_github_event_formatter('IssuesEvent')
def issue_event_formatter(**kwargs) -> None:
    """
    Print the message for activity on an issue.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    issue_event_action = kwargs['payload']['action']

    complete_message_issue_event = f'{issue_event_action.capitalize()} an issue in'

    if issue_event_action in ('assigned', 'unassigned'):
        complete_message_issue_event = f'{issue_event_action.capitalize()} a member on an issue in'

    elif issue_event_action in ('labeled', 'unlabeled'):
        complete_message_issue_event = f'{issue_event_action.capitalize()} an issue in'

    elif issue_event_action == 'opened':
        complete_message_issue_event = f'{issue_event_action.capitalize()} a new issue to'

    print(f'- {complete_message_issue_event} {repo_name}')


@register_github_event_formatter('MemberEvent')
def member_event_formatter(**kwargs) -> None:
    """
    Print the message for activity on the members of a repository.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    member_event_action = kwargs['payload']['action'].capitalize()

    complete_message_member_event = f'{member_event_action} a new member to'

    print(f'- {complete_message_member_event} {repo_name}')


@register_github_event_formatter('PublicEvent')
def public_event_formatter(**kwargs) -> None:
    """
    Print the message for a repository that has become public.

    Args:
        **kwargs: The event data, containing the repository name.
    """
    repo_name = kwargs['repo']['name']

    complete_message_public_event = f'The {repo_name} has become public'

    print(f'- {complete_message_public_event}')


@register_github_event_formatter('PullRequestEvent')
def pull_request_event_formatter(**kwargs) -> None:
    """
    Print the message for activity on a pull request.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    pull_request_event_action = kwargs['payload']['action']

    complete_message_pull_request_event = f'{pull_request_event_action.capitalize()} a pull request in'

    if pull_request_event_action in ('assigned', 'unassigned'):
        complete_message_pull_request_event = f'{pull_request_event_action.capitalize()} a member on a pull request in'

    elif pull_request_event_action in ('labeled', 'unlabeled'):
        complete_message_pull_request_event = f'{pull_request_event_action.capitalize()} a pull request in'

    elif pull_request_event_action == 'opened':
        complete_message_pull_request_event = f'{pull_request_event_action.capitalize()} a new pull request to'

    print(f'- {complete_message_pull_request_event} {repo_name}')


@register_github_event_formatter('PullRequestReviewEvent')
def pull_request_review_event_formatter(**kwargs) -> None:
    """
    Print the message for activity on a pull request review.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    pull_request_review_event_action = kwargs['payload']['action']

    complete_message_pull_request_review_event = f'{pull_request_review_event_action.capitalize()} a pull request review in'

    if pull_request_review_event_action == 'created':
        complete_message_pull_request_review_event =f'{pull_request_review_event_action.capitalize()} a new pull request review to'

    print(f'- {complete_message_pull_request_review_event} {repo_name}')


@register_github_event_formatter('PullRequestReviewCommentEvent')
def pull_request_review_comment_event_formatter(**kwargs) -> None:
    """
    Print the message for a comment on a pull request review.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    pull_request_review_comment_event_action = kwargs['payload']['action'].capitalize()

    complete_message_pull_request_review_comment_event = f'{pull_request_review_comment_event_action} a pull request review in'

    print(f'- {complete_message_pull_request_review_comment_event} {repo_name}')


@register_github_event_formatter('PushEvent')
def push_event_formatter(**kwargs) -> None:
    """
    Print the message for the commits pushed to a repository.

    Args:
        **kwargs: The event data, containing the repository name and the
            total number of commits.
    """
    repo_name = kwargs['repo']['name']
    total_commits = kwargs['total_commits']

    commit_word = 'commit' if total_commits == 1 else 'commits'

    complete_message_push_event = f'Pushed {total_commits} {commit_word} to'

    print(f'- {complete_message_push_event} {repo_name}')


@register_github_event_formatter('ReleaseEvent')
def release_event_formatter(**kwargs) -> None:
    """
    Print the message for activity on a release.

    Args:
        **kwargs: The event data, containing the repository name and the
            action performed.
    """
    repo_name = kwargs['repo']['name']
    release_event_action = kwargs['payload']['action'].capitalize()

    complete_message_release_event = f'{release_event_action} a release to'

    print(f'- {complete_message_release_event} {repo_name}')


@register_github_event_formatter('WatchEvent')
def watch_event_formatter(**kwargs) -> None:
    """
    Print the message for a starred repository.

    Args:
        **kwargs: The event data, containing the repository name.
    """
    repo_name = kwargs['repo']['name']

    complete_message_watch_event = 'Starred'

    print(f'- {complete_message_watch_event} {repo_name}')
