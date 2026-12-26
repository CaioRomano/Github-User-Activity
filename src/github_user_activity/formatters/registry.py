from typing import Callable


# Maps each GitHub event name to its handler function.
events_formatter: dict[str, Callable] = {}


def register_github_event_formatter(key: str) -> Callable[[Callable], Callable]:
    """
    Create a decorator that registers a function as a GitHub event handler.

    Args:
        key: The name of the GitHub event the function handles.

    Returns:
        A decorator that registers the function under the given name.
    """
    def decorator(func: Callable) -> Callable:
        """
        Register the function and return it unchanged.

        Args:
            func: The handler function to register.

        Returns:
            The same function, unchanged.
        """
        events_formatter[key] = func
        return func

    return decorator


def dispatch_formatter(github_event_type: str, **kwargs: dict) -> None:
    """
    Run the handler registered for the given GitHub event.

    Args:
        github_event_type: The name of the GitHub event to format.
        **kwargs: The event data, passed on to the handler.

    Raises:
        KeyError: If no handler is registered for the GitHub event.
    """
    formatter = events_formatter.get(github_event_type)

    if formatter is None:
        raise KeyError(f"Event type '{github_event_type}' is not registered.")

    formatter(**kwargs)
