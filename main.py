import curses
from curses import window


class TuiItem:
    def __init__(self, stdscr: window, line: int, col: int):
        self.scr = stdscr
        self.line = line
        self.col = col
        self.text = ""
        self.label = ""

    def show(self):
        self.scr.addstr(self.line, self.col, self.__str__())
        self.scr.refresh()

    def clear(self):
        self.scr.addstr(self.line, self.col, " " * len(self.__str__()))
        self.scr.refresh()

    def __str__(self):
        return f"{self.label}{self.text}"


class TuiInput(TuiItem):
    def __init__(self, stdscr: window, line: int, col: int):
        super().__init__(stdscr, line, col)
        self.labels = {
            0: "Press Enter to edit > ",
            1: "Press Enter to save > ",
        }
        self.label = self.labels[0]

    def edit(self):
        res = ""
        curses.curs_set(1)
        self.label = self.labels[1]
        while True:
            self.clear()
            self.show()
            self.scr.refresh()

            key = self.scr.get_wch()

            if key in (curses.KEY_BACKSPACE, "\b", "\x7f", "\x08"):
                self.clear()
                self.text = self.text[:-1]
            elif key in (curses.KEY_ENTER, "\n"):
                res = self.text.strip()
                self.clear()
                self.text = ""
                break
            elif isinstance(key, str) and key.isprintable():
                self.text += key

        self.label = self.labels[0]
        curses.curs_set(0)
        return res

class TuiList(TuiItem):
    def __init__(self, stdscr: window, line: int, col: int):
        super().__init__(stdscr, line, col)
        self.scr = stdscr
        self.line = line
        self.col = col
        self.items = []

    def __str__(self):
        self.text = " ".join(self.items)
        return super().__str__()

    def add(self, item: str):
        item = item.strip()
        if item:
            self.items.append(item)


class VertTuiList(TuiList):
    def __init__(self, stdscr: window, line: int, col: int):
        super().__init__(stdscr, line, col)


def main(stdscr: window):
    curses.curs_set(0)
    stdscr.keypad(True)

    t_input = TuiInput(stdscr, 1, 1)
    t_list = TuiList(stdscr, 2, 1)

    while True:
        stdscr.clear()

        t_input.show()
        t_list.show()

        stdscr.refresh()

        key = stdscr.get_wch()

        if key in (curses.KEY_ENTER, "\n"):
            res = t_input.edit()
            t_list.add(res)


if __name__ == "__main__":
    curses.wrapper(main)