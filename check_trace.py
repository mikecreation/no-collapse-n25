"""Grade newline-delimited JSON moves. Never execute the submitted text."""
import argparse
import json
import sys

from verify_n25 import check_hanoi, check_river, checkers_rules, blocks_rules


def read_moves(stream, puzzle):
    for i, line in enumerate(stream, 1):
        move = json.loads(line)
        if type(move) is not list:
            raise ValueError(f"Expected array at move {i}")
        if puzzle == "river":
            if not 1 <= len(move) <= 4 or any(type(p) is not str for p in move):
                raise ValueError(f"Invalid trip at move {i}")
        else:
            if len(move) != 3:
                raise ValueError(f"Expected triple at move {i}")
            piece, src, dst = move
            limit = 51 if puzzle == "checkers" else 3
            if any(type(x) is not int or not 0 <= x < limit for x in (src, dst)) or src == dst:
                raise ValueError(f"Invalid indices at move {i}")
            if puzzle == "hanoi" and type(piece) is not int:
                raise ValueError(f"Expected disk number at move {i}")
            if puzzle == "checkers" and piece not in ("R", "B"):
                raise ValueError(f"Invalid checker at move {i}")
            if puzzle == "blocks" and type(piece) is not str:
                raise ValueError(f"Expected block name at move {i}")
        yield move


def grade(puzzle, stream):
    moves = read_moves(stream, puzzle)
    if puzzle == "hanoi":
        return check_hanoi(moves)
    moves = list(moves)
    if puzzle == "river":
        ok = check_river(moves, 4)
    else:
        rules = checkers_rules if puzzle == "checkers" else blocks_rules
        instance, _ = rules.sample(25)
        ok = rules.grade(instance, "moves = " + repr(moves))
    if not ok:
        raise ValueError("Illegal move or incomplete solution")
    return len(moves)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("puzzle", choices=["river", "checkers", "blocks", "hanoi"])
    parser.add_argument("trace", type=argparse.FileType("r"), nargs="?", default=sys.stdin)
    args = parser.parse_args()
    try:
        print("PASS", grade(args.puzzle, args.trace), "moves")
    except (ValueError, TypeError) as error:
        sys.exit(f"FAIL: {error}")
