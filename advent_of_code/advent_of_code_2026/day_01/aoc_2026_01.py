import math
from collections import Counter
from typing import List

from aocd.models import Puzzle
from termcolor import colored


class AOC2026D01:

    def __init__(self) -> None:
        """Initializes the AOC2026D01 Class."""
        self.year: int = 2026
        self.day: int = 1
        self.__puzzle: Puzzle = Puzzle(year=self.year, day=self.day)
        self.__data: List[int] = self.__process_puzzle_input()
        self.__counter: Counter = Counter(self.__data)

    def __process_puzzle_input(self) -> List[int]:
        """Processes Puzzle Input.

        Returns:
            List[int]: Processed Puzzle Input.
        """
        return list(map(int, self.__puzzle.input_data.split('\n')))

    def solve_puzzle_1(self, most_common: int = 3) -> int:
        """Solves the first part of the Puzzle.

        Args:
            most_common (int): Number of most common IDs used for calculation.

        Returns:
            int: Product of `most_common` IDs.
        """
        return math.prod(
            [
                inventory_id[0] for inventory_id in self.__counter.most_common(most_common)
            ]
        )

    def solve_puzzle_2(self, least_common: int = 3) -> int:
        """Solves the second part of the Puzzle.

        Args:
            least_common (int): Number of least common IDs used for calculation.

        Returns:
            int: Product of `least_common` IDs.
        """
        return math.prod(
            [
                inventory_id[0] for inventory_id in self.__counter.most_common()[-least_common:]
            ]
        )

    def solve_and_display_puzzles(self) -> None:
        """Solves both Puzzles and Display the Solution."""
        print(
            colored('Product of 3 most common IDs:', 'green'),
            self.solve_puzzle_1(),
        )

        print(
            colored('Product of 3 least common IDs:', 'green'),
            self.solve_puzzle_2(),
        )
