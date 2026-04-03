import curses
from curses import window

INPUT_MODE = "input_mode"
UI_MODE = "ui_mode"


def main(stdscr: window):
    curses.curs_set(0)
    stdscr.keypad(True)

    mode = UI_MODE
    items = []
    text = ""

    while True:
        stdscr.clear()
        stdscr.addstr(1, 1, f"Mode: {UI_MODE}")
        stdscr.addstr(2, 1, f"Items: {' '.join(items)}")
        stdscr.addstr(3, 1, f"Input: {text}")
        stdscr.refresh()

        key = stdscr.get_wch()

        if key





        stdscr.clear()
        stdscr.addstr(1, 2, "Items: " + ", ".join(items))
        stdscr.addstr(3, 2, text)
        stdscr.refresh()

        key = stdscr.get_wch()
        # stdscr.addstr(10, 2, str(key == "\n"))
        # stdscr.refresh()
        # time.sleep(2)

        if key in (curses.KEY_BACKSPACE, "\b", "\x7f", "\x08"):
            text = text[:-1]
        elif key in (curses.KEY_ENTER, "\n"):
            text = text.strip()
            if text:
                items.append(text)
            text = ""
        elif isinstance(key, str) and key.isprintable():
            text += key


if __name__ == "__main__":
    curses.wrapper(main)