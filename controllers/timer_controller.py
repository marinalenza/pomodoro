from config import (
    WORK_COLOR,
    SHORT_BREAK_COLOR,
    LONG_BREAK_COLOR,
    TITLE_COLOR
)

from models.timer import Timer


class TimerController:

    def __init__(self, root, view):

        self.root = root
        self.view = view

        self.timer = Timer()
        self.after_id = None

        # Session colors
        self.colors = {
            "Work": WORK_COLOR,
            "Short Break": SHORT_BREAK_COLOR,
            "Long Break": LONG_BREAK_COLOR
        }

        # Connect view callbacks
        self.view.set_callbacks(
            self.start,
            self.reset
        )

    def start(self):
        """Start the Pomodoro sequence."""

        self.view.set_start_enabled(False)

        self.start_next_session()

    def start_next_session(self):
        """Select and start the next session."""

        name, duration = self.timer.next_session()

        self.view.set_session(
            name,
            self.colors[name]
        )

        self.countdown(duration)

    def countdown(self, remaining_seconds):
        """Update the countdown every second."""

        minutes, seconds = divmod(
            remaining_seconds, 60
        )

        self.view.set_timer(
            minutes,
            seconds
        )

        if remaining_seconds > 0:

            self.after_id = self.root.after(
                1000,
                self.countdown,
                remaining_seconds - 1
            )

        else:

            # Update completed work sessions
            self.view.set_check_marks(
                self.timer.completed_work_sessions()
            )

            # Automatically start the next session
            self.start_next_session()

    def reset(self):
        """Cancel the timer and reset application state."""

        if self.after_id is not None:

            self.root.after_cancel(self.after_id)
            self.after_id = None

        self.timer.reset()

        self.view.set_timer(0, 0)

        self.view.set_session(
            "Timer",
            TITLE_COLOR
        )

        self.view.set_check_marks(0)

        self.view.set_start_enabled(True)