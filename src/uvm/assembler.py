"""Разбор языка ассемблера и создание машинного кода."""

import argparse
from pathlib import Path


SPECS = {
    "LOAD_CONST": (14, (28, 21)),
    "LOAD": (10, (12, 28, 28)),
    "STORE": (4, (28, 28)),
    "POPCNT": (3, (28, 28)),
}


def parse_number(value):
    """Преобразует десятичное, шестнадцатеричное или двоичное число."""
    return int(value.strip(), 0)


def parse_source(source):
    """Преобразует текст в список словарей инструкций."""
    program = []
    for line_number, raw_line in enumerate(source.splitlines(), 1):
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.replace(",", " ").split()
        mnemonic, *raw_args = parts
        mnemonic = mnemonic.upper()
        if mnemonic not in SPECS:
            raise ValueError(
                f"Строка {line_number}: неизвестная команда "
                f"{mnemonic}"
            )
        opcode, widths = SPECS[mnemonic]
        if len(raw_args) != len(widths):
            raise ValueError(
                f"Строка {line_number}: {mnemonic} ожидает "
                f"{len(widths)} арг."
            )
        args = [parse_number(item) for item in raw_args]
        for value, width in zip(args, widths):
            if value < 0 or value >= (1 << width):
                raise ValueError(
                    f"Строка {line_number}: значение {value} "
                    f"вне {width} бит"
                )
        program.append({"mnemonic": mnemonic, "opcode": opcode, "args": args})
    return program


FIELD_NAMES = "ABCD"


def format_instruction(instruction):
    """Возвращает поля команды в виде A=..., B=..., как в спецификации."""
    values = [instruction["opcode"], *instruction["args"]]
    return ", ".join(
        f"{name}={value}" for name, value in zip(FIELD_NAMES, values)
    )


def print_intermediate(program):
    """Печатает промежуточное представление в формате полей и значений."""
    for instruction in program:
        print(format_instruction(instruction))


def main():
    """Точка входа CLI ассемблера."""
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ, вариант 23"
    )
    parser.add_argument("source", help="Исходный .asm файл")
    parser.add_argument("-o", "--output", default="program.bin")
    parser.add_argument(
        "--test", action="store_true",
        help="Показать промежуточное "
        "представление"
    )
    args = parser.parse_args()
    program = parse_source(Path(args.source).read_text(encoding="utf-8"))
    if args.test:
        print_intermediate(program)
    from src.uvm.codec import encode_program
    machine_code = encode_program(program)
    Path(args.output).write_bytes(machine_code)
    print(
        f"Размер двоичного файла: {len(machine_code)} байт"
    )
    if args.test:
        formatted_bytes = ", ".join(
            f"0x{byte:02X}" for byte in machine_code
        )
        print("Байты:", formatted_bytes)


if __name__ == "__main__":
    main()
