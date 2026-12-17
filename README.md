# No Collapse | GPT-4, Python and symbolic planning at N = 25

**Michael Zot · December 2026 reproducibility update**

In June 2025 I used GPT-4 and Python to investigate how the requested answer format affects performance on planning puzzles. A recurring question about that work is how anyone could fit 33,554,431 Tower of Hanoi moves into 89 tokens.

I'm publishing the complete programs and checks now so anyone can test the premise directly. Here's a 41-token Python expression for 25 disks.

```python
moves = (((i&-i).bit_length(),(i&i-1)%3,((i|i-1)+1)%3) for i in range(1,1<<25))
```

Python produces one move at a time. The verifier tracks all three pegs, checks every move, and requires the complete tower on peg 2 in exactly 33,554,431 moves. The program is short. Executing it still takes all 33,554,431 steps.

## Run it yourself

From the repository root with Python 3.10 or newer, run both commands. No API key or model calls are involved.

```sh
python verify_n25.py
python -m unittest test_n25
```

The first command checks every solution, including two full passes through Hanoi. The second runs fast tests that include deliberately invalid answers. To measure the source text too, install the optional tokenizer and run:

```sh
python -m pip install tiktoken
python verify_n25.py --tokens
```

The tokenizer may download its vocabulary on first use.

| Fixed Python program | Program tokens | Moves checked | Result |
|---|---:|---:|---|
| [Hanoi, binary](compact/hanoi.py) | 41 | 33,554,431 | Pass |
| [Hanoi, recursive](compact/recursive.py) | 49 | 33,554,431 | Pass |
| [Checker Jumping](compact/checkers.py) | 99 | 675 | Pass |
| [River Crossing, four seats](compact/river.py) | 41 | 47 | Pass |
| [Blocks World](compact/blocks.py) | 69 | 49 | Pass |

Each count covers the entire corresponding file using `cl100k_base`, with line endings normalized to LF and trailing newlines removed. Prompts, verification code and expanded moves are excluded. These counts measure program length. We ran fixed programs, so the table gives no estimate of how often a model would produce them unaided.

**[Try the prompts and follow the math](REPRODUCE.md)** · [Verifier](verify_n25.py) · [Check an independent move trace](check_trace.py)

## What changed since June 2025?

The [original paper](No_Collapse_GPT-4_Solves_Symbolic_Planning_at_N25.pdf) and [LaTeX source](no-collapse-n25.tex) remain available. The paper reported 89 tokens for Hanoi, 125 for Checkers, 61 for River Crossing and 82 for Blocks. The [historical README](https://github.com/mikecreation/no-collapse-n25/blob/619212611837f1ae291046fce1881b45d491aa1e/README.md) rounded Blocks to about 85.

- **Measurement.** The GPT-4 client in [mirror_bore.py](mirror_bore.py) records API total tokens, including input. The historical graders expect literal move lists. This update explicitly runs compact Python first. It demonstrates feasibility and does not reproduce the historical API averages or 100% trial accuracy.
- **Puzzle size and trials.** In [run_all.py](run_all.py), `sample(25)` sets the puzzle size and `rounds=25` controls repetition. The paper describes three trials per task. The historical runner makes paid API calls and is separate from the offline checks.
- **River Crossing correction.** The paper reports N=25 with three seats. Under the benchmark rules, N counts actor-agent pairs. No legal crossing exists under those constraints. The 61-token result should not be used as evidence of a valid crossing at that capacity. The example here uses **four seats** and checks safety in the boat and on both banks. The original grader remains unchanged.

[Apple's published paper](https://papers.nips.cc/paper_files/paper/2025/file/9b26ad15462c81548c0689188d2e8018-Paper-Conference.pdf) discusses the change in boat capacity for six or more pairs on page 23. Its expanded-answer task measures a model's ability to produce the whole sequence. The test here asks whether a short program can specify a sequence that passes every check. Those questions can have different answers.
