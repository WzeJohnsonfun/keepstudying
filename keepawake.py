import ctypes
import time

user32 = ctypes.windll.user32


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]


def get_cursor_pos():
    p = POINT()
    user32.GetCursorPos(ctypes.byref(p))
    return p.x, p.y


def main():
    print("Anti-sleep started. Move the mouse 2px every 15 seconds.")
    print("Press Ctrl + C to stop.")
    try:
        while True:
            x, y = get_cursor_pos()
            user32.SetCursorPos(x + 2, y)
            time.sleep(0.12)
            user32.SetCursorPos(x, y)
            time.sleep(15)
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
