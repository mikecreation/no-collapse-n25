import json
import unittest

from check_trace import grade
from verify_n25 import blocks, checkers, river, check_hanoi, check_river, river_rules


class VerificationTests(unittest.TestCase):
    def test_examples(self):
        for program in (blocks, checkers, river):
            name = program.__name__.split(".")[-1]
            self.assertEqual(grade(name, map(json.dumps, program.moves)), len(program.moves))
            with self.assertRaises(ValueError):
                grade(name, map(json.dumps, program.moves[:-1]))

    def test_bad_moves(self):
        for name, line in [("river", "[]"), ("blocks", '["L",-1,1]'),
                           ("hanoi", "[2,0,1]"), ("checkers", '["R",24,24]')]:
            with self.assertRaises(ValueError):
                grade(name, [line])

    def test_river(self):
        self.assertFalse(check_river(river.moves, 3))
        self.assertFalse(river_rules._safe({"a1", "A2"}))

    def test_hanoi(self):
        self.assertEqual(check_hanoi([(1, 0, 1), (2, 0, 2), (1, 1, 2)], 2), 3)
        with self.assertRaises(ValueError):
            check_hanoi([(1, 0, 1), (2, 0, 1)], 2)


if __name__ == "__main__":
    unittest.main()
