import logging
from unittest.mock import MagicMock

import pytest

from app.events.student_event_publisher import StudentEventPublisher
from app.events.student_events import StudentCreatedEvent
from app.observer.student_event_observer import StudentEventObserver


@pytest.fixture
def publisher():
    return StudentEventPublisher()


@pytest.fixture
def observer():
    return MagicMock(spec=StudentEventObserver)


@pytest.fixture
def event():
    return StudentCreatedEvent("Rahul")


def test_subscribe(publisher, observer, event):
    publisher.subscribe(observer)

    publisher.publish(event)

    observer.update.assert_called_once_with(event)


def test_duplicate_subscription(publisher, observer, event):
    publisher.subscribe(observer)
    publisher.subscribe(observer)

    publisher.publish(event)

    observer.update.assert_called_once_with(event)


def test_unsubscribe(publisher, observer, event):
    publisher.subscribe(observer)
    publisher.unsubscribe(observer)

    publisher.publish(event)

    observer.update.assert_not_called()


def test_publish(publisher, event):
    observer1 = MagicMock(spec=StudentEventObserver)
    observer2 = MagicMock(spec=StudentEventObserver)

    publisher.subscribe(observer1)
    publisher.subscribe(observer2)

    publisher.publish(event)

    observer1.update.assert_called_once_with(event)
    observer2.update.assert_called_once_with(event)


def test_publish_without_observers(publisher, event):
    assert publisher.publish(event) is None


def test_observer_failure(publisher, event, caplog):
    observer1 = MagicMock(spec=StudentEventObserver)
    observer2 = MagicMock(spec=StudentEventObserver)

    observer1.update.side_effect = RuntimeError("Observer failed")

    publisher.subscribe(observer1)
    publisher.subscribe(observer2)

    with caplog.at_level(logging.ERROR):
        publisher.publish(event)

    observer1.update.assert_called_once_with(event)
    observer2.update.assert_called_once_with(event)

    assert type(observer1).__name__ in caplog.text
    assert "RuntimeError" in caplog.text
