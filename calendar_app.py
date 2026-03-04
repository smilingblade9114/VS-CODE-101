import calendar
from datetime import datetime


def show_month(year: int, month: int) -> None:
    """Prints the calendar for the given year and month."""
    print(calendar.month(year, month))


def interactive_calendar():
    """Runs a simple terminal-based interactive calendar navigator."""
    today = datetime.today()
    year = today.year
    month = today.month

    while True:
        # clear screen
        print("\033c", end="")  # works on most terminals
        print("Interactive Calendar")
        print("--------------------")
        show_month(year, month)
        print("n - next month, p - previous month, q - quit")
        choice = input("Choose an option: ").strip().lower()
        if choice == "q":
            break
        elif choice == "n":
            if month == 12:
                month = 1
                year += 1
            else:
                month += 1
        elif choice == "p":
            if month == 1:
                month = 12
                year -= 1
            else:
                month -= 1
        else:
            print("Unknown command. Use n, p or q.")
            input("Press Enter to continue...")


if __name__ == "__main__":
    interactive_calendar()
