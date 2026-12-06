#!/usr/bin/env python3
"""Go to adventofcode.com and get puzzle data.

Acquired data is saved in puzzles/{year}/{date}/file folder structure.

Usage example:
python3 download_puzzle.py 2020 1
"""

import argparse
from datetime import datetime
import os
import requests
import shutil


USER_AGENT = "github.com/nedmv/aoc by nedmvl@rambler.ru"
FOLDER = "scripts/"
TOKEN_PATH = FOLDER + ".aoc_token"
TEMPLATE_PATH = FOLDER + "template.py"
ANSWERS_TEMPLATE_PATH = FOLDER + "answers.yaml"


def request_puzzle_data(year: int, day: int):
    """Go to adventofcode.com and get puzzle data.

    Args:
        year (int): Puzzle year
        day (int): Puzzle day
    """
    get_puzzle_input(year, day)

def fd(day: int):
    """Convert day to string with leading zero if needed

    Args:
        day (int): Puzzle day
    """
    return str(day).zfill(2)


def init_puzzle_source(year, day):
    """Init puzzle cpp file with template.

    Args:
        year: Puzzle year
        day: Puzzle day
    """
    path = os.path.join("puzzles", f"{year}", f"{day}", f"{day}.py")
    if os.path.exists(path):
        print(f"{path} is already initialized!")
    else:
        shutil.copy(TEMPLATE_PATH, path)
        print(f"Successfully initialized {path}")

def init_puzzle_answers(year, day):
    """Init puzzle cpp file with template.

    Args:
        year: Puzzle year
        day: Puzzle day
    """
    path = os.path.join("puzzles", f"{year}", f"{day}", f"answers.yaml")
    if os.path.exists(path):
        print(f"{path} is already initialized!")
    else:
        shutil.copy(ANSWERS_TEMPLATE_PATH, path)
        print(f"Successfully initialized {path}")


def init_puzzle_dir(year: int, day: int):
    """Create puzzle dir if it not exists.
    Puzzle dir is located at ./puzzles/{year}/{day}.

    Args:
        year (int): Puzzle year
        day (int): Puzzle day
    """
    day = fd(day)
    year = str(year)
    try:
        os.mkdir(os.path.join("puzzles", f"{year}"))
    except FileExistsError:
        print(f"Year {year} is already initialized.")
    try:
        os.mkdir(os.path.join("puzzles", f"{year}", f"{day}"))
    except FileExistsError:
        print(f"Day {day} of year {year} is already initialized.")
    init_puzzle_source(year, day)
    init_puzzle_answers(year, day)


def init_test_input(year: int, day: int, name: str = "test"):
    """Create puzzle test input if it not exists.
    Input is located at ./puzzles/{year}/{day}/{name}.

    Args:
        year (int): Puzzle year
        day (int): Puzzle day
    """
    day = fd(day)
    year = str(year)
    path = os.path.join("puzzles", f"{year}", f"{day}", f"{name}")
    if os.path.exists(path):
        print(f"{path} is already initialized!")
    else:
        with open(path, "w") as f:
            f.write("\n")
        print(f"Successfully initialized {path}")


def get_puzzle_input(year: int, day: int):
    """Download input of the puzzle and store it in ./puzzles/{year}/{day}/input.

    To get access function uses adventofcode.com session cookie.
    It must be the only content of file located at TOKEN_PATH.

    Args:
        year (int): Puzzle year
        day (int): Puzzle day
    """
    path = os.path.join("puzzles", f"{year}", f"{fd(day)}", "input")
    if os.path.isfile(path):
        print(f"Puzzle input is already downloaded.")
    else:
        with open(TOKEN_PATH, "r") as f:
            token = f.read()
        cookies = dict(session=token)

        headers = {"user-agent": USER_AGENT}
        url = f"https://adventofcode.com/{year}/day/{day}/input"
        r = requests.get(url, headers=headers, cookies=cookies)
        if r.status_code == 200:
            with open(path, "w") as f:
                f.write(r.text)
                print(f"Puzzle input is available at {path}")
        else:
            print(
                f"Puzzle input request failed with code {r.status_code} (reason = {r.reason})."
            )


def puzzle_date_is_valid(year: int, day: int) -> bool:
    """Check if puzzle with given date should be available by now.

    Args:
        year (int): Puzzle year
        day (int): Puzzle day
    """
    date = datetime.utcnow()
    try:
        assert 2015 <= year and year <= (
            date.year if date.month == 12 else date.year - 1
        )
        assert 1 <= day
        if year == date.year:
            assert day <= date.day
            # if day == date.day:
                # assert 5 <= date.hour  # puzzle unlocks in 05:00UTC
        else:
            assert day <= 25
    except AssertionError:
        print(f"Error: invalid puzzle date {day}/12/{year}")
        return False
    return True


def main():
    """Check args and call logic."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-d",
        "--dry",
        default=False,
        action='store_true',
        help="init puzzle dir, but don't load data",
    )
    parser.add_argument(
        "year",
        nargs="+",
        metavar="YEAR",
        type=int,
        help="valid adventofcode.com year (since 2015)",
    )
    parser.add_argument(
        "day",
        nargs="+",
        metavar="DAY",
        type=int,
        help="valid adventofcode.com day (1-25)",
    )
    args = parser.parse_args()
    dry = args.dry
    year = args.year[0]
    day = args.day[0]

    if puzzle_date_is_valid(year, day):
        init_puzzle_dir(year, day)
        init_test_input(year, day, "test")
        init_test_input(year, day, "test2")
        if not dry:
            request_puzzle_data(year, day)


if __name__ == "__main__":
    main()
