from collections import deque
# A normal list would work if we use `append()` and remove from the front with `pop(0)`. 
# Using `deque`'s `popleft()` is efficient: a list has to shift all the remaining items 
# each time you remove its first item.
#
# `append()` adds new states on the right, and `popleft()` takes the oldest state from the left. 
# We explores all one-press results before two-press results, and so on. 
# This matters when enforcing a press limit, because the first time a display is found should 
# be its shortest path.
#

def safe_to_press(new_value):
    safe = len(new_value) <= 4
    # if not safe:
    #    print(new_value, "is too long")
    return safe


def append(display, n, check=False):
    if display == "0":
        new_value = n
    else:
        new_value = display + n
    return new_value if not check or safe_to_press(new_value) else display


def multiply(display, n, check=False):
    new_value = str(int(display) * int(n))
    return new_value if not check or safe_to_press(new_value) else display


def divide(display, n, check=False):
    new_value = str(int(display) // int(n))
    return new_value if not check or safe_to_press(new_value) else display


def replace(display, n, check=False):
    new_value = display.replace(n[0], n[1])
    return new_value if not check or safe_to_press(new_value) else display


def octal(display, check=False):
    new_value = str(oct(int(display))[2:])
    return new_value if not check or safe_to_press(new_value) else display


def backspace(display):
    return display[:-1] if len(display) > 1 else "0"

# Test data
# BUTTONS = "[9] [*9] [/2] [1->9] [oct] [bksp]".replace("[", "").replace("]", "").split()
# Input data
BUTTONS = (
    "[9] [bksp] [oct] [1->9] [4] [/3] [*7] [*9] [0->7]".replace("[", "")
    .replace("]", "")
    .split()
)

CHECK = True            # Part 2
# CHECK = False         # Part 1
MAX_BUTTON_PRESSES = 3  # Part 1

start = "0"
displays = {start}
pending = deque([(start, 0)])

while pending:
    display, presses = pending.popleft()
    if CHECK == False and presses == MAX_BUTTON_PRESSES:
        continue

    for button in BUTTONS:
        if button.isdigit():
            new_display = append(display, button, check=CHECK)
        elif button.startswith("*"):
            new_display = multiply(display, button[1:], check=CHECK)
        elif button.startswith("/"):
            new_display = divide(display, button[1:], check=CHECK)
        elif "->" in button:
            new_display = replace(display, button.split("->"), check=CHECK)
        elif button == "oct":
            new_display = octal(display, check=CHECK)
        elif button == "bksp":
            new_display = backspace(display)

        if new_display not in displays:
            displays.add(new_display)
            pending.append((new_display, presses + 1))

print(sum(map(int, displays)))
