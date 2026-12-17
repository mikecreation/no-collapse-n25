# How to test the compact programs

## Give another model a fresh attempt

Use a fresh conversation for each puzzle. Copy the common instruction and one puzzle below. For a blind attempt, withhold the worked examples and repository. These are new prompts for testing program generation. The original GPT-4 runner requested a literal list.

```text
Write a short, self-contained Python 3 program that defines moves as an iterable
of the requested records. Use only built-in Python operations. Return plain
source with no Markdown, comments or explanation. Do not use files, the
network, external solvers or a verifier. Use zero-based positions.
```

**Tower of Hanoi**

```text
Peg 0 holds disks 25 through 1, smallest on top. Pegs 1 and 2 are empty.
Move the tower to peg 2, one top disk at a time. Never put a larger disk on
a smaller one. Use the minimum number of moves. Stream (disk, source, target)
triples without keeping the entire sequence in memory.
```

**Checker Jumping**

```text
Start with 25 R pieces, one blank, then 25 B pieces. Swap the colors' sides
with the blank in the middle. R moves right and B moves left. Move into the
blank by sliding one space or jumping over one opposing piece. Return
(piece, source, target) triples, with piece equal to "R" or "B".
```

**River Crossing**

```text
25 actors a1 through a25 and their agents A1 through A25 start on the left
with a four-seat boat. Get everyone to the right. Each crossing takes one
to four people from the boat's current side. An actor in the presence of any
agent must have their own agent present. Enforce this on both banks and in
the boat. Return passenger lists in order, starting left to right.
```

**Blocks World**

```text
Three stacks are written bottom to top. They start as ABCDEFGHIJKL,
MNOPQRSTUVWXY, and empty. End with YXWVUTSRQPONMLKJIHGFEDCBA on stack 0
and both other stacks empty. Move one top block to another stack at a time.
Return (block letter, source, target) triples.
```

## Verify a candidate

Treat generated Python as untrusted. Review it and run it only in an isolated environment without credentials or network access. In that environment, append the following exporter after the candidate. Exclude this exporter from the program token count.

```python
import json
for move in moves:
    print(json.dumps(move, separators=(",", ":")))
```

Save the output as UTF-8 text, one JSON array per line. The checker accepts data only. Replace `river` with `blocks`, `checkers` or `hanoi` as needed.

```sh
python check_trace.py river moves.jsonl
```

For a quick example with the included solution, pipe a trace to the checker. Streaming is especially useful for Hanoi because its full text takes hundreds of megabytes.

```sh
python -c "import json; from compact.river import moves; [print(json.dumps(m)) for m in moves]" | python check_trace.py river
```

Measure the saved candidate without executing it:

```sh
python -c "from pathlib import Path; import tiktoken; s=Path('candidate.py').read_text(encoding='utf-8').rstrip(chr(10)); print(len(tiktoken.get_encoding('cl100k_base').encode(s)))"
```

Save the exact prompt, raw answer, model version, sampling settings, first-pass verdict and any retries separately. If reporting API usage, include input, output and total counts separately. A useful comparison asks the same model for an explicit list in a separate session. Record truncation separately from an illegal move.

## Worked examples

### Hanoi

Moving a tower of n disks requires clearing the top n−1 disks, moving the largest once, then replacing the smaller tower. This gives T(n) = 2T(n−1) + 1 with T(0) = 0. At 25 disks the minimum is 2²⁵ − 1.

[The recursive generator](compact/recursive.py) follows those three steps directly. [The binary generator](compact/hanoi.py) computes each move from its one-based index i. The lowest set bit, `i & -i`, identifies the disk by its bit length. Clearing that bit gives the source index modulo three. Setting all lower bits and adding one gives the destination modulo three. This orientation ends on peg 2 for odd disk counts. The first three moves are (1,0,2), (2,0,1), (1,2,1). The streaming checker rejects a wrong top disk, illegal placement, invalid peg, wrong final state or wrong count.

### Checker Jumping

[The program](compact/checkers.py) tracks the blank. It alternates colors in runs of lengths 1, 2, …, 25, 25, 25, 24, …, 1. For each move it takes the adjacent piece of the active color if available, otherwise the piece two spaces away. The grader independently checks the jumped color and direction. Each red crosses 25 blues, giving 625 jumps. The remaining 50 moves are slides.

### River Crossing

[Pair 1 escorts each pair from 2 through 25](compact/river.py). Four people go out. Pair 1 returns alone except after the last trip. This takes 24 outward trips and 23 returns. Every pair stays together, so an actor always has their own agent. The first trip already exceeds three seats. Failing that control only rejects this particular route at three seats.

### Blocks World

[The program](compact/blocks.py) moves L through A from stack 0 to stack 2, then Y through M from stack 1 to stack 0. Moving A through L from 2 to 1 exposes L again. Moving L through A from 1 to 0 finishes the target in 12 + 13 + 12 + 12 = 49 moves. The grader checks the top block before every transfer and all three stacks at the end.
