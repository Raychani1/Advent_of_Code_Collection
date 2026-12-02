
from collections import Counter
from typing import List

from aocd.models import Puzzle
from termcolor import colored


class AOC2026D02:

    def __init__(self) -> None:
        """Initializes the AOC2026D02 Class."""
        self.year: int = 2026
        self.day: int = 2
        self.__puzzle: Puzzle = Puzzle(year=self.year, day=self.day)
        self.__data: List[int] = self.__process_puzzle_input()

    def __process_puzzle_input(self) -> List[str]:
        """Processes Puzzle Input.

        Returns:
            List[str]: Processed Puzzle Input.
        """
        return list(self.__puzzle.input_data)
    
    @staticmethod
    def __calculate_distance(waypoints: List[str]) -> int:
        """Calculates the robot distance based on `waypoints` program.

        Args:
            waypoints (List[str]): Robot program used for calculation.

        Returns:
            int: Calculated robot distance.
        """
        positions = {
            'r': 1,
            'o': 2,
            'y': 3,
            'g': 4,
            'b': 5,
            'v': 6,
        }

        distance = 0
        current_position = 1

        for waypoint in waypoints:
            waypoint_pos = positions[waypoint]

            if current_position < waypoint_pos:
                distance += (waypoint_pos - current_position)
                current_position = waypoint_pos
            elif current_position == waypoint_pos:
                distance += 6
            else:
                distance += (6 + waypoint_pos - current_position)
                current_position = waypoint_pos

        return distance

    def solve_puzzle_1(self) -> int:
        """Solves the first part of the Puzzle.

        Returns:
            int: Calculated distance for the original program.
        """
        return self.__calculate_distance(waypoints=self.__data)

    def solve_puzzle_2(self) -> int:
        """Solves the second part of the Puzzle.

        Returns:
            int: Calculated distance for the rearranged program.
        """
        counter = Counter(self.__data)

        rearranged_program = []

        for waypoint in ['r', 'v', 'b', 'g', 'y', 'o']:
            rearranged_program.extend([waypoint] * counter[waypoint])

        return self.__calculate_distance(waypoints=rearranged_program)

    def solve_and_display_puzzles(self) -> None:
        """Solves both Puzzles and Display the Solution."""
        print(
            colored('Distance for the original program:', 'green'),
            self.solve_puzzle_1(),
        )

        print(
            colored('Distance for the rearranged program:', 'green'),
            self.solve_puzzle_2(),
        )
