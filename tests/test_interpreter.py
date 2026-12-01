import tempfile
import unittest
import xml.etree.ElementTree as element_tree
from pathlib import Path

from src.uvm.assembler import parse_source
from src.uvm.codec import encode_program
from src.uvm.interpreter import VirtualMachine


class InterpreterTests(unittest.TestCase):
    def test_load_const_load_and_store_copy_array(self):
        source = ("LOAD_CONST 100, 17\nLOAD_CONST 101, 23\n"
                  "LOAD_CONST 102, 41\nLOAD_CONST 900, 100\n"
                  "LOAD 0, 900, 200\nLOAD 1, 900, 201\n"
                  "LOAD 2, 900, 202\nSTORE 200, 300")
        machine = VirtualMachine()
        machine.run(parse_source(source))
        copied = [machine.read(i) for i in range(200, 203)]
        self.assertEqual(copied, [17, 23, 41])
        self.assertEqual(machine.read(300), 17)
        self.assertEqual(machine.memory[0]["mnemonic"], "LOAD_CONST")

    def test_writes_xml_dump(self):
        machine = VirtualMachine()
        machine.write(12, 99)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "memory.xml"
            machine.write_xml(path, 0, 20)
            root = element_tree.parse(path).getroot()
            self.assertEqual(root.find("cell").attrib,
                             {"address": "12", "value": "99"})

    def test_binary_round_trip_executes(self):
        source = "LOAD_CONST 5, 123"
        program = parse_source(source)
        decoded = __import__("src.uvm.codec", fromlist=["decode_program"])
        machine = VirtualMachine()
        machine.run(decoded.decode_program(encode_program(program)))
        self.assertEqual(machine.read(5), 123)


if __name__ == "__main__":
    unittest.main()
