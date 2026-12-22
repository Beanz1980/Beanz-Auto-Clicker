import argparse
import sys
import time
import threading

from pynput.mouse import Button, Controller
from pynput.keyboard import Key, Listener

BUTTONS = {"left": Button.left, "right": Button.right, "middle": Button.middle}
DEFAULT_DELAY = 0.1
DEFAULT_BUTTON = "left"

class AutoClicker(threading.Thread):
    def __init__(self, delay, button):
        super().__init__(daemon=True)
        self.delay = delay
        self.button = button
        self.mouse = Controller()
        self.running = False
        self.program_running = True

    def toggle(self):
        self.running = not self.running
        print("Clicking..." if self.running else "Paused...")

    def exit(self):
        self.running = False
        self.program_running = False

    def run(self):
        while self.program_running:
            while self.running:
                self.mouse.click(self.button)
                time.sleep(self.delay)
            time.sleep(0.01)

def ask(prompt, default, cast=str, valid=None):
    """Prompt until the input is valid. Enter alone returns the default."""
    while True:
        raw = input(f"{prompt} [{default}]: ").strip()
        if not raw:
            return default
        try:
            value = cast(raw)
        except ValueError:
            print(f"Couldn't read '{raw}', try again.")
            continue
        if valid and not valid(value):
            print("That value isn't allowed, try again.")
            continue
        return value
    
def get_settings():
    """Use command-line flags if given, otherwise prompt interactively."""
    if len(sys.argv) > 1:
        p=argparse.ArgumentParser(description="Simple Auto Clicker")
        p.add_argument("--delay", type=float, default=DEFAULT_DELAY,
                        help="seconds between clicks")
        p.add_argument("--button", choices=BUTTONS, default=DEFAULT_BUTTON)
        args = p.parse_args()
        if args.delay <= 0:
            p.error("--delay must be greater than 0")
        return args.delay, args.button

    delay = ask("Delay in seconds", DEFAULT_DELAY, float, lambda d: d > 0)
    button = ask("Button (left/right/middle)", DEFAULT_BUTTON, str,
             lambda b: b in BUTTONS)
    return delay, button

def main():
    delay, button = get_settings()

    clicker = AutoClicker(delay, BUTTONS[button])
    clicker.start()

    print(f"\nAuto clicker ready ({button} button, {delay}s delay)")
    print("F6 to start/stop clicker")
    print("Esc to exit")

    def on_press(key):
        if key == Key.f6:
            clicker.toggle()
        elif key == Key.esc:
            clicker.exit()
            return False

    with Listener(on_press=on_press) as listener:
        listener.join()

if __name__ == "__main__":
    main()