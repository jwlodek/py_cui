"""Use timed redraws and keyboard shortcuts to run a stopwatch."""

from time import monotonic

import py_cui


def main():
    """Start the stopwatch in a paused state."""
    root = py_cui.PyCUI(1, 1)
    root.set_title('Stopwatch')
    root.set_status_bar_text('Space: start/pause | r: reset | q: quit')
    display = root.add_label('', 0, 0)
    elapsed = 0
    started = None

    def toggle():
        """Pause the clock or resume from the accumulated time."""
        nonlocal elapsed, started
        if started is None:
            started = monotonic()
        else:
            elapsed += monotonic() - started
            started = None
        update()

    def reset():
        """Clear the elapsed time and pause the clock."""
        nonlocal elapsed, started
        elapsed = 0
        started = None
        update()

    def update():
        """Refresh the label without counting extra redraws from key presses."""
        seconds = elapsed
        if started is not None:
            seconds += monotonic() - started
        minutes, seconds = divmod(int(seconds), 60)
        state = 'Paused' if started is None else 'Running'
        display.set_title(f'{minutes:02}:{seconds:02}  {state}')

    root.add_key_command(py_cui.keys.KEY_SPACE, toggle)
    root.add_key_command(py_cui.keys.KEY_R_LOWER, reset)
    root.set_refresh_timeout(1)
    root.set_on_draw_update_func(update)
    root.start()


if __name__ == '__main__':
    main()
