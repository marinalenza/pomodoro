from config import (
    WORK_MIN,
    SHORT_BREAK_MIN,
    LONG_BREAK_MIN,
    POMODORO_CYCLES
)


class Timer:

    def __init__(self):
        self.reps = 0

    def next_session(self):
        """Determine the next Pomodoro session."""

        self.reps += 1

        if self.reps % (POMODORO_CYCLES * 2) == 0:
            return "Long Break", LONG_BREAK_MIN * 60

        elif self.reps % 2 == 0:
            return "Short Break", SHORT_BREAK_MIN * 60

        else:
            return "Work", WORK_MIN * 60

    def completed_work_sessions(self):
        """Return the number of completed work sessions."""
        return self.reps // 2

    def reset(self):
        self.reps = 0