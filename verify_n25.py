"""Check fixed Python programs without calling a model or loading API keys."""
import argparse
from pathlib import Path

from compact import blocks, checkers, hanoi, recursive, river
from puzzles import blocks as blocks_rules, checkers as checkers_rules, river as river_rules


def check_hanoi(moves, n=25):
    """Stream the trace to avoid building a 33-million-element list."""
    tower = list(range(n, 0, -1))
    pegs = [tower.copy(), [], []]
    count = 0
    for count, (disk, src, dst) in enumerate(moves, 1):
        if src == dst or not (0 <= src < 3 and 0 <= dst < 3):
            raise ValueError(f"Invalid peg at move {count}")
        if not pegs[src] or pegs[src][-1] != disk:
            raise ValueError(f"Wrong disk at move {count}")
        if pegs[dst] and pegs[dst][-1] < disk:
            raise ValueError(f"Illegal placement at move {count}")
        pegs[dst].append(pegs[src].pop())
    if pegs != [[], [], tower] or count != 2**n - 1:
        raise ValueError("Wrong final tower or nonoptimal move count")
    return count


def check_river(trips, capacity):
    """The June grader checks both banks. Also check the passengers in transit."""
    instance = {"n": 25, "k": capacity}
    if not river_rules.grade(instance, "moves = " + repr(trips)):
        return False
    return all(river_rules._safe(set(trip)) for trip in trips)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", action="store_true", help="Measure program text with tiktoken")
    args = parser.parse_args()
    if args.tokens:
        import tiktoken
        encoder = tiktoken.get_encoding("cl100k_base")

    for program in (checkers, blocks, river, hanoi, recursive):
        file = Path(program.__file__)
        moves = program.moves
        if program in (hanoi, recursive):
            count = check_hanoi(moves)
        elif program is river:
            if not check_river(moves, 4) or check_river(moves, 3):
                raise ValueError("Expected these trips to pass at k=4 and fail at k=3")
            count = len(moves)
        else:
            rules = blocks_rules if program is blocks else checkers_rules
            instance, _ = rules.sample(25)
            if not rules.grade(instance, "moves = " + repr(moves)):
                raise ValueError(f"Invalid solution in {file.name}")
            count = len(moves)
        result = f"PASS {file.name}: {count:,} moves"
        if args.tokens:
            source = file.read_text(encoding="utf-8").rstrip("\n")
            result += f", {len(encoder.encode(source))} program tokens"
        print(result, flush=True)


if __name__ == "__main__":
    main()
