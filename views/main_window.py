import tkinter as tk

from pathlib import Path

from config import (
    BACKGROUND_COLOR,
    TITLE_COLOR,
    BUTTON_COLOR
)


class MainWindow:

    def __init__(self, root):

        self.root = root

        root.title("Pomodoro Timer Application")
        root.config(
            padx=100,
            pady=50,
            bg=BACKGROUND_COLOR
        )

        # Title
        self.title_label = tk.Label(
            root,
            text="Timer",
            fg=TITLE_COLOR,
            bg=BACKGROUND_COLOR,
            font=("Arial", 50)
        )

        self.title_label.grid(column=1, row=0)

        # Timer canvas
        self.canvas = tk.Canvas(
            root,
            width=200,
            height=224,
            highlightthickness=0,
            bg=BACKGROUND_COLOR
        )

        # Load image relative to this project
        image_path = (
            Path(__file__).resolve().parents[1]
            / "assets"
            / "tomato.png"
        )

        self.tomato_img = tk.PhotoImage(
            file=str(image_path)
        )

        self.canvas.create_image(
            100, 112,
            image=self.tomato_img
        )

        self.timer_text = self.canvas.create_text(
            100,
            130,
            text="00:00",
            fill="white",
            font=("Arial", 35, "bold")
        )

        self.canvas.grid(column=1, row=1)

        # Start button
        self.start_button = tk.Button(
            root,
            text="Start",
            highlightthickness=0,
            command=None,
            bg=BUTTON_COLOR,
            font=("Arial", 15, "bold")
        )

        self.start_button.grid(column=0, row=2)

        # Reset button
        self.reset_button = tk.Button(
            root,
            text="Reset",
            highlightthickness=0,
            command=None,
            bg=BUTTON_COLOR,
            font=("Arial", 15, "bold")
        )

        self.reset_button.grid(column=2, row=2)

        # Completed sessions
        self.check_marks = tk.Label(
            root,
            text="",
            fg="#00FF00",
            bg=BACKGROUND_COLOR,
            font=("Arial", 25, "bold")
        )

        self.check_marks.grid(column=1, row=3)

    # Connect UI buttons to controller callbacks
    def set_callbacks(self, on_start, on_reset):

        self.start_button.config(command=on_start)
        self.reset_button.config(command=on_reset)

    # Update timer display
    def set_timer(self, minutes, seconds):

        self.canvas.itemconfig(
            self.timer_text,
            text=f"{minutes:02d}:{seconds:02d}"
        )

    # Update session title
    def set_session(self, name, color):

        self.title_label.config(
            text=name,
            fg=color
        )

    # Enable/disable Start button
    def set_start_enabled(self, enabled):

        state = "normal" if enabled else "disabled"

        self.start_button.config(state=state)

    # Update completed session marks
    def set_check_marks(self, count):

        self.check_marks.config(
            text="✓" * count
        )