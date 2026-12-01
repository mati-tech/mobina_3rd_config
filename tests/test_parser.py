import unittest
from src.uvm.assembler import format_instruction, parse_source


class ParserTests(unittest.TestCase):
    def test_parses_all_mnemonics(self):
        source = ("LOAD_CONST 520, 85\nLOAD 395, 313, 139\n"
                  "STORE 52, 848\nPOPCNT 664, 319")
        program = parse_source(source)
        opcodes = [item["opcode"] for item in program]
        self.assertEqual(opcodes, [14, 10, 4, 3])

    def test_formats_fields_like_specification(self):
        source = ("LOAD_CONST 520, 85\nLOAD 395, 313, 139\n"
                  "STORE 52, 848\nPOPCNT 664, 319")
        lines = [format_instruction(item) for item in parse_source(source)]
        self.assertEqual(lines, [
            "A=14, B=520, C=85",
            "A=10, B=395, C=313, D=139",
            "A=4, B=52, C=848",
            "A=3, B=664, C=319",
        ])

    def test_rejects_wrong_argument_count(self):
        with self.assertRaises(ValueError):
            parse_source("LOAD_CONST 1")

    def test_rejects_unknown_command(self):
        with self.assertRaises(ValueError):
            parse_source("JMP 1")


if __name__ == "__main__":
    unittest.main()
