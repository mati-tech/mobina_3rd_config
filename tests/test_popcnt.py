import unittest
from src.uvm.assembler import parse_source
from src.uvm.interpreter import VirtualMachine


class PopcountTests(unittest.TestCase):
    def test_popcnt_counts_set_bits(self):
        machine = VirtualMachine()
        source = "LOAD_CONST 10, 0b101101\nPOPCNT 11, 10"
        machine.run(parse_source(source))
        self.assertEqual(machine.read(11), 4)

    def test_popcnt_can_overwrite_source(self):
        machine = VirtualMachine()
        machine.run(parse_source("LOAD_CONST 10, 255\nPOPCNT 10, 10"))
        self.assertEqual(machine.read(10), 8)

    def test_popcnt_rejects_negative_values(self):
        machine = VirtualMachine()
        machine.write(10, -1)
        with self.assertRaises(ValueError):
            machine.execute_instruction(
                {"mnemonic": "POPCNT", "args": [11, 10]}
            )


if __name__ == "__main__":
    unittest.main()
