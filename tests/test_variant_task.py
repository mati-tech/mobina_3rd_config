import unittest
from pathlib import Path

from src.uvm.assembler import parse_source
from src.uvm.interpreter import VirtualMachine


ROOT = Path(__file__).resolve().parents[1]


class VariantTaskTests(unittest.TestCase):
    def test_vector_of_nine_is_processed_in_place(self):
        path = ROOT / "examples" / "popcnt_vector9.asm"
        machine = VirtualMachine()
        machine.run(parse_source(path.read_text(encoding="utf-8")))
        self.assertEqual([machine.read(i) for i in range(100, 109)],
                         [4, 4, 2, 8, 4, 4, 1, 6, 4])

    def test_three_additional_examples_execute(self):
        cases = {
            "example_arithmetic.asm": ([20, 21, 22, 23], [2, 3, 4, 5]),
            "example_bits.asm": ([40, 41, 42, 43], [1, 11, 10, 21]),
            "example_mixed.asm": ([80, 81], [4, 3]),
        }
        for name, (addresses, expected) in cases.items():
            with self.subTest(example=name):
                path = ROOT / "examples" / name
                machine = VirtualMachine()
                machine.run(parse_source(path.read_text(encoding="utf-8")))
                actual = [machine.read(address) for address in addresses]
                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
