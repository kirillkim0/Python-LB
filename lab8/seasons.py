from datetime import date
import sys
import inflect


p = inflect.engine()


def main():
    birth_str = input("Date of Birth: ").strip()
    try:
        birth_date = parse_date(birth_str)
    except ValueError:
        sys.exit("Invalid date")

    minutes = calculate_minutes(birth_date, date.today())
    words = convert_to_words(minutes)
    print(f"{words} minutes")


def parse_date(date_str):
    try:
        return date.fromisoformat(date_str)
    except ValueError:
        raise ValueError("Invalid date format")


def calculate_minutes(birth_date, today):
    if birth_date > today:
        raise ValueError("Birth date cannot be in the future")
    diff = today - birth_date
    return round(diff.days * 24 * 60)


def convert_to_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return words.capitalize()


if __name__ == "__main__":
    main()
