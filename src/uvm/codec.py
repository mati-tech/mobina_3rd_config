"""Упаковка и распаковка инструкций УВМ."""

from src.uvm.assembler import SPECS

INSTRUCTION_SIZE = 11


def encode_instruction(instruction):
    """Кодирует инструкцию в 11 байт little-endian."""
    mnemonic = instruction["mnemonic"]
    opcode, widths = SPECS[mnemonic]
    values = [opcode, *instruction["args"]]
    bit_offset = 0
    packed = 0
    for value, width in zip(values, (4, *widths)):
        packed |= value << bit_offset
        bit_offset += width
    return packed.to_bytes(INSTRUCTION_SIZE, byteorder="little")


def encode_program(program):
    """Кодирует список инструкций в байты."""
    return b"".join(encode_instruction(item) for item in program)


def decode_instruction(data):
    """Декодирует инструкцию, проверяя размер и opcode."""
    if len(data) != INSTRUCTION_SIZE:
        raise ValueError(
            "Инструкция должна занимать ровно 11 байт"
        )
    packed = int.from_bytes(data, byteorder="little")
    opcode = packed & 0xF
    for mnemonic, (candidate, widths) in SPECS.items():
        if candidate != opcode:
            continue
        offset = 4
        values = []
        for width in widths:
            values.append((packed >> offset) & ((1 << width) - 1))
            offset += width
        return {"mnemonic": mnemonic, "opcode": opcode, "args": values}
    raise ValueError(f"Неизвестный opcode: {opcode}")


def decode_program(data):
    """Декодирует бинарную программу в инструкции."""
    if len(data) % INSTRUCTION_SIZE:
        raise ValueError(
            "Размер программы не кратен размеру инструкции"
        )
    return [decode_instruction(data[i:i + INSTRUCTION_SIZE])
            for i in range(0, len(data), INSTRUCTION_SIZE)]
