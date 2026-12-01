import unittest
from src.uvm.assembler import parse_source
from src.uvm.codec import encode_program, decode_program


EXPECTED = [
    bytes.fromhex("8E 20 00 00 55 00 00 00 00 00 00"),
    bytes.fromhex("BA 18 39 01 00 B0 08 00 00 00 00"),
    bytes.fromhex("44 03 00 00 50 03 00 00 00 00 00"),
    bytes.fromhex("83 29 00 00 3F 01 00 00 00 00 00"),
]


class CodecTests(unittest.TestCase):
    def test_matches_all_specification_bytes(self):
        source = ("LOAD_CONST 520, 85\nLOAD 395, 313, 139\n"
                  "STORE 52, 848\nPOPCNT 664, 319")
        actual = encode_program(parse_source(source))
        chunks = [actual[i:i + 11] for i in range(0, len(actual), 11)]
        self.assertEqual(chunks, EXPECTED)

    def test_round_trip(self):
        source = "LOAD_CONST 520, 85\nLOAD 395, 313, 139"
        program = parse_source(source)
        self.assertEqual(decode_program(encode_program(program)), program)

    def test_rejects_partial_instruction(self):
        with self.assertRaises(ValueError):
            decode_program(b"\x00")


if __name__ == "__main__":
    unittest.main()
