"""Интерпретатор УВМ с общей памятью команд и данных."""

import argparse
import xml.etree.ElementTree as element_tree
from pathlib import Path

from src.uvm.codec import decode_program


class VirtualMachine:
    """Выполняет инструкции и хранит ячейки памяти."""

    def __init__(self):
        self.memory = {}

    def read(self, address):
        """Возвращает значение ячейки или ноль."""
        if address < 0:
            raise ValueError(
                "Адрес памяти не может быть отрицательным"
            )
        value = self.memory.get(address, 0)
        if not isinstance(value, int):
            raise ValueError("По адресу находится команда, а не число")
        return value

    def write(self, address, value):
        """Записывает целое значение в память."""
        if address < 0:
            raise ValueError(
                "Адрес памяти не может быть отрицательным"
            )
        self.memory[address] = value

    def execute_instruction(self, instruction):
        """Выполняет одну базовую инструкцию УВМ."""
        name = instruction["mnemonic"]
        args = instruction["args"]
        if name == "LOAD_CONST":
            self.write(args[0], args[1])
        elif name == "LOAD":
            offset, pointer_address, destination = args
            source = self.read(self.read(pointer_address) + offset)
            self.write(destination, source)
        elif name == "STORE":
            source, destination = args
            self.write(destination, self.read(source))
        elif name == "POPCNT":
            destination, source = args
            value = self.read(source)
            if value < 0:
                raise ValueError(
                    "POPCNT принимает неотрицательное значение"
                )
            self.write(destination, value.bit_count())
        else:
            raise ValueError(
                f"Команда {name} ещё не реализована"
            )

    def run(self, program):
        """Последовательно исполняет инструкции."""
        for address, instruction in enumerate(program):
            self.memory[address] = instruction
        program_size = len(program)
        for program_counter in range(program_size):
            instruction = self.memory.get(program_counter)
            if not isinstance(instruction, dict):
                raise ValueError(
                    f"Команда по адресу {program_counter} "
                    "повреждена"
                )
            self.execute_instruction(instruction)

    def write_xml(self, path, start, end):
        """Сохраняет ненулевые ячейки диапазона в XML."""
        if start < 0 or end < start:
            raise ValueError("Некорректный диапазон памяти")
        root = element_tree.Element(
            "memory", start=str(start), end=str(end)
        )
        for address in sorted(self.memory):
            value = self.memory[address]
            if start <= address <= end and isinstance(value, int):
                element_tree.SubElement(
                    root, "cell", address=str(address),
                    value=str(value)
                )
        element_tree.indent(root, space="  ")
        element_tree.ElementTree(root).write(
            path, encoding="utf-8", xml_declaration=True
        )


def parse_range(value):
    """Разбирает диапазон адресов START:END."""
    try:
        start, end = (int(part, 0) for part in value.split(":", 1))
    except (ValueError, TypeError) as error:
        raise argparse.ArgumentTypeError(
            "Ожидается диапазон START:END"
        ) from error
    if start < 0 or end < start:
        raise argparse.ArgumentTypeError(
            "Некорректный диапазон адресов"
        )
    return start, end


def main():
    """Точка входа CLI интерпретатора."""
    parser = argparse.ArgumentParser(
        description="Интерпретатор УВМ, вариант 23"
    )
    parser.add_argument(
        "binary", help="Путь к бинарной программе"
    )
    parser.add_argument(
        "--dump", required=True, help="Путь к XML-дампу"
    )
    parser.add_argument(
        "--range", dest="address_range", type=parse_range,
        required=True, help="Диапазон адресов START:END"
    )
    args = parser.parse_args()
    program = decode_program(Path(args.binary).read_bytes())
    machine = VirtualMachine()
    machine.run(program)
    machine.write_xml(args.dump, *args.address_range)
    print(f"Выполнено команд: {len(program)}")
    print(f"XML-дамп сохранён: {args.dump}")


if __name__ == "__main__":
    main()
