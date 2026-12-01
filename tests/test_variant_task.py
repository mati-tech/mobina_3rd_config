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
        names = [
            "example_arithmetic.asm", "example_bits.asm", "example_mixed.asm"
        ]
        for name in names:
            with self.subTest(example=name):
                path = ROOT / "examples" / name
                machine = VirtualMachine()
                machine.run(parse_source(path.read_text(encoding="utf-8")))
                self.assertTrue(machine.memory)


if __name__ == "__main__":
    unittest.main()
