import unittest
from unittest.mock import patch, MagicMock
from github_user_activity.formatters.registry import (events_formatter, register_github_event_formatter,
                                                      dispatch_formatter)


class TestRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.event_type_for_tests = 'TestEvent'
        self.formatter_for_tests = MagicMock()

        patcher = patch.dict(events_formatter, clear=True)
        patcher.start()

        self.addCleanup(patcher.stop)

    def tearDown(self) -> None:
        del self.event_type_for_tests
        del self.formatter_for_tests

    def test_register_github_event_formatter(self) -> None:
        self.assertNotIn(self.event_type_for_tests, events_formatter)

        register_github_event_formatter(self.event_type_for_tests)(self.formatter_for_tests)

        self.assertIs(events_formatter[self.event_type_for_tests], self.formatter_for_tests)

    def test_register_github_event_formatter_returns_same_function(self) -> None:
        registered_formatter = register_github_event_formatter(self.event_type_for_tests)(self.formatter_for_tests)

        self.assertIs(registered_formatter, self.formatter_for_tests)
        self.formatter_for_tests.assert_not_called()

    def test_dispatch_formatter(self) -> None:
        other_formatter = MagicMock()
        event = {'repo': {'name': 'CaioRomano/Github-User-Activity'}, 'payload': {'action': 'created'}}

        register_github_event_formatter(self.event_type_for_tests)(self.formatter_for_tests)
        register_github_event_formatter('OtherEvent')(other_formatter)

        dispatch_formatter(self.event_type_for_tests, **event)

        self.formatter_for_tests.assert_called_once_with(**event)
        other_formatter.assert_not_called()

    def test_dispatch_formatter_not_registered_raises_key_error(self) -> None:
        msg_err = f"Event type '{self.event_type_for_tests}' is not registered."

        with self.assertRaises(KeyError) as err:
            dispatch_formatter(self.event_type_for_tests)

        self.assertIn(msg_err, err.exception.args)
