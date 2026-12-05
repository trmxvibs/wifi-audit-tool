import sys

def colorful_print(text, color):
    """
    Prints text in a specified color using ANSI escape codes.
    """
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m", # Added yellow
        "cyan": "\033[96m",
        "reset": "\033[0m"
    }
    # Print the colored text, defaulting to 'reset' if color is not found
    print(f"{colors.get(color, colors['reset'])}{text}{colors['reset']}")


def prompt_int(prompt_text, min_val=None, max_val=None):
    """Prompt the user until a valid integer (optionally within [min_val, max_val]) is entered."""
    while True:
        raw = input(prompt_text).strip()
        try:
            val = int(raw)
        except ValueError:
            colorful_print("Please enter a valid number.", "red")
            continue
        if min_val is not None and val < min_val:
            colorful_print(f"Value must be at least {min_val}.", "red")
            continue
        if max_val is not None and val > max_val:
            colorful_print(f"Value must be at most {max_val}.", "red")
            continue
        return val
