import tkinter as tk

from views.main_window import MainWindow
from controllers.timer_controller import TimerController


def main():

    root = tk.Tk()

    # Create view
    view = MainWindow(root)

    # Create controller
    controller = TimerController(root, view)

    # Start application
    root.mainloop()


if __name__ == "__main__":
    main()