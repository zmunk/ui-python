from ui import hide_cursor, show_cursor, get_key, Key, clear
from ui.colors import blue, red_bg


def test_input():
    hide_cursor()

    clear()

    while True:
        key = get_key()
        clear()
        match key:
            case Key.RIGHT:
                print("move right")
            case Key.LEFT:
                print("move left")
            case c if isinstance(c, str):
                print("c:", c)
            case Key.EXIT:
                break

    show_cursor()


def test_colors():
    print(red_bg("Error"))
    print(blue("Hello, world"))


if __name__ == "__main__":
    test_colors()
